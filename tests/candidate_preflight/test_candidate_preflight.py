import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import npm_review_openai as artifacts
import npm_review_candidate_preflight as preflight
import npm_review_inputs as inputs
import npm_review_readiness as readiness
import npm_review_openai_transport as transport


class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for state, version in [('base', '1.0.0'), ('head', '1.0.1')]:
            path = self.root / state
            path.mkdir()
            (path / 'package.json').write_text(json.dumps(dict(name='example', version=version)))
            (path / 'index.js').write_text('// Inert test data. Never execute.\n')
        self.bundle = self.root / 'bundle'
        row = dict(candidate_id='test:example', package='example', base_version='1.0.0', head_version='1.0.1',
                   selection_key=readiness.selection_key('example','1.0.0','1.0.1'), decision='pending', selected=False,
                   group_id='test-group', stratum='routine_update',
                   checks={g:'pending' if g=='native_input_fit' else 'verified' for g in readiness.GATES})
        paths={name:self.root/(name+'.json') for name in ('queue','bindings','criteria','protocol')}
        artifacts.write_json(paths['queue'],dict(cases=[row]))
        criteria=dict(package='example',label='PRIVATE_CRITERION')
        artifacts.write_json(paths['criteria'],criteria)
        protocol=artifacts.load(Path(__file__).resolve().parents[2]/'policies/npm-review-input-v5-candidate.json')
        protocol['max_output_tokens']=20
        artifacts.write_json(paths['protocol'],protocol)
        h=lambda name: artifacts.digest(paths[name].read_bytes())
        binding=dict(candidate_id=row['candidate_id'],queue_sha256=h('queue'),
                     criteria=dict(file_sha256=h('criteria'),json_pointer='',package='example',record_sha256=artifacts.digest(artifacts.canonical(criteria))),
                     states={state:dict(files={f['path']:dict(sha256=f['sha256'],bytes=f['bytes']) for f in artifacts.inventory(self.root/state)['files']}) for state in ('base','head')})
        artifacts.write_json(paths['bindings'],binding)
        self.bundle_hash=inputs.prepare(self.root/'base',self.root/'head',paths['queue'],h('queue'),row['candidate_id'],
            paths['bindings'],h('bindings'),paths['criteria'],h('criteria'),paths['protocol'],h('protocol'),self.bundle)['bundle_sha256']
        self.limits = self.root / 'limits.json'
        self.policy = dict(schema_version=1, model='gpt-6.1-sol', input_limit=80,
                           context_limit=100, reference='Synthetic test limits; not provider limits')
        self.set_policy()
        self.output = self.root / 'count'
        self.env = mock.patch.dict(os.environ, {'OPENAI_API_KEY': 'synthetic-credential'}, clear=True)
        self.env.start()
        self.addCleanup(self.env.stop)
        self.post = mock.Mock(side_effect=self.reply)

    def set_policy(self):
        self.limits.write_text(json.dumps(self.policy))
        self.limits_hash = artifacts.digest(self.limits.read_bytes())

    def reply(self, endpoint, body, **kwargs):
        self.assertEqual(endpoint, '/v1/responses/input_tokens')
        self.assertEqual(artifacts.load(self.output / 'started.json')['request_id'], kwargs['request_id'])
        return dict(http_status=200, body=b'{"object":"response.input_tokens","input_tokens":80}',
                    provider_request_id='req-test', request_id=kwargs['request_id'], retry_after=None)

    def count(self, **kwargs):
        return preflight.count(self.bundle, self.bundle_hash, self.limits, self.limits_hash,
                               self.output, allow_api=True, _post=self.post, **kwargs)

    def verify(self):
        return preflight.verify_saved(self.bundle, self.bundle_hash, self.limits,
                                      self.limits_hash, self.output)

    def test_exact_prepared_input_one_count_no_generation_or_main_authorization(self):
        result = self.count()
        self.post.assert_called_once()
        self.assertEqual(self.post.call_args.args[1], artifacts.load(self.bundle / 'token-request.json'))
        self.assertEqual(result['status'], 'complete')
        self.assertTrue(result['fits_recorded_limits'])
        self.assertEqual(result['input_tokens'], 80)
        self.assertEqual(result['generation_requests'], 0)
        self.assertFalse(result['main_input_fit_validated'])
        self.assertFalse(result['main_execution_authorized'])
        self.assertFalse((self.output / 'answer.txt').exists())
        self.assertNotIn('PRIVATE_CRITERION', json.dumps(self.post.call_args.args[1]))
        self.assertFalse(result['generation_access_validated'])
        self.assertFalse(result['eligibility_gate_cleared'])
        for path in self.output.iterdir():
            self.assertNotIn(b'synthetic-credential', path.read_bytes())

    def test_development_bundle_rejected(self):
        self.bundle = self.root/'development'
        self.bundle_hash = artifacts.prepare(self.root/'base',self.root/'head',self.bundle,max_output_tokens=20)['bundle_sha256']
        with self.assertRaises(ValueError): self.count()
        self.post.assert_not_called()

    def test_explicit_opt_in_and_credentials_before_attempt(self):
        with self.assertRaises(ValueError):
            preflight.count(self.bundle, self.bundle_hash, self.limits, self.limits_hash,
                            self.output, _post=self.post)
        with mock.patch.dict(os.environ, {}, clear=True), self.assertRaises(ValueError):
            self.count()
        self.post.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_offline_verification_uses_saved_response_without_credentials(self):
        self.count()
        with mock.patch.dict(os.environ, {}, clear=True), mock.patch.object(transport, 'post') as post:
            result = self.verify()
        post.assert_not_called()
        self.assertEqual(result['api_calls_this_operation'], 0)
        self.assertTrue(result['fits_recorded_limits'])
        self.assertIn('result_receipt_sha256', result)

    def test_cli_verifies_offline_and_rejects_api_flag(self):
        self.count()
        command = [sys.executable, str(Path(preflight.__file__)), 'verify',
                   '--bundle', str(self.bundle), '--bundle-sha256', self.bundle_hash,
                   '--limits', str(self.limits), '--limits-sha256', self.limits_hash,
                   '--output', str(self.output)]
        with mock.patch.dict(os.environ, {}, clear=True):
            completed = subprocess.run(command, capture_output=True, text=True, check=True)
            rejected = subprocess.run(command + ['--allow-api'], capture_output=True, text=True)
        self.assertEqual(json.loads(completed.stdout)['api_calls_this_operation'], 0)
        self.assertNotEqual(rejected.returncode, 0)
        self.assertEqual(rejected.stdout, '')

    def test_completed_output_never_resubmitted_or_overwritten(self):
        self.count()
        original = (self.output / 'result.json').read_bytes()
        with self.assertRaises(FileExistsError):
            self.count()
        self.assertEqual((self.output / 'result.json').read_bytes(), original)
        self.post.assert_called_once()

    def test_concurrent_attempt_rejected_before_second_post(self):
        def reply(*args, **kwargs):
            with self.assertRaises(FileExistsError):
                self.count()
            return self.reply(*args, **kwargs)
        self.post.side_effect = reply
        self.count()
        self.post.assert_called_once()

    def test_input_and_context_limits_checked_independently_without_trimming(self):
        for input_limit, context_limit in [(79, 200), (90, 99)]:
            with self.subTest(input_limit=input_limit, context_limit=context_limit):
                self.output = self.root / ('limit-' + str(input_limit))
                self.policy.update(input_limit=input_limit, context_limit=context_limit)
                self.set_policy()
                result = self.count()
                self.assertEqual(result['status'], 'complete')
                self.assertFalse(result['fits_recorded_limits'])
                self.assertEqual(self.post.call_args.args[1], artifacts.load(self.bundle / 'token-request.json'))
                self.assertFalse(self.verify()['fits_recorded_limits'])

    def test_bad_limits_or_wrong_model_rejected_before_transport(self):
        for field, value in [('model', 'different-model'), ('reference', ''),
                             ('input_limit', True), ('context_limit', 19),
                             ('input_limit', 101), ('context_limit', -1),
                             ('schema_version', True)]:
            original = dict(self.policy)
            self.policy[field] = value
            self.set_policy()
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                self.count()
            self.policy = original
        self.post.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_changed_limits_hash_or_bundle_rejected_before_transport(self):
        self.limits.write_bytes(self.limits.read_bytes() + b' ')
        with self.assertRaises(ValueError):
            self.count()
        self.set_policy()
        (self.bundle / 'input.txt').write_text('shortened input')
        with self.assertRaises(ValueError):
            self.count()
        self.post.assert_not_called()

    def test_saved_measurement_not_transferable_to_new_limits(self):
        self.count()
        self.policy['input_limit'] = 79
        self.set_policy()
        with self.assertRaises(ValueError):
            self.verify()

    def test_native_count_malformed_or_noninteger_unavailable(self):
        for index, raw in enumerate((b'{}', b'[]', b'not json',
                                    b'{"object":"response.input_tokens","input_tokens":true}')):
            self.output = self.root / str(index)
            self.post.side_effect = None
            self.post.return_value = dict(http_status=200, body=raw, provider_request_id=None,
                                          retry_after=None)
            result = self.count()
            self.assertEqual(result['reason'], 'invalid_count_response')
            self.assertIsNone(result['input_tokens'])
            self.assertFalse((self.output / 'count-response.json').exists())
            self.assertEqual(self.verify()['status'], 'unavailable')

    def test_http_failure_not_retried_or_saved_as_count(self):
        for status in (401, 413, 429, 503):
            self.output = self.root / str(status)
            self.post.reset_mock()
            self.post.side_effect = None
            self.post.return_value = dict(http_status=status, body=b'', provider_request_id=None,
                                          retry_after='60')
            result = self.count()
            self.assertEqual(result['reason'], 'http_' + str(status))
            self.assertIsNone(result['fits_recorded_limits'])
            self.post.assert_called_once()
            with self.assertRaises(FileExistsError):
                self.count()
            self.post.assert_called_once()
            self.assertEqual(self.verify()['status'], 'unavailable')

    def test_transport_and_configuration_failures_are_redacted(self):
        for index, error in enumerate((transport.TransportFailure('synthetic-credential'),
                                        ValueError('synthetic-credential'))):
            self.output = self.root / ('error-' + str(index))
            self.post.side_effect = error
            self.count()
            self.assertEqual(self.verify()['status'], 'unknown' if index == 0 else 'unavailable')
            for path in self.output.iterdir():
                self.assertNotIn(b'synthetic-credential', path.read_bytes())

    def test_interruption_preserves_unknown_attempt_never_resends(self):
        self.post.side_effect = KeyboardInterrupt()
        with self.assertRaises(KeyboardInterrupt):
            self.count()
        self.assertEqual(self.verify()['status'], 'unknown')
        with self.assertRaises(FileExistsError):
            self.count()
        self.post.assert_called_once()

    def test_interruption_after_response_save_is_not_a_completed_measurement(self):
        original_write = artifacts.write_json
        def write(path, value):
            if path.name == 'result.json':
                raise OSError('Interrupted write')
            original_write(path, value)
        with mock.patch.object(artifacts, 'write_json', side_effect=write), self.assertRaises(OSError):
            self.count()
        self.assertTrue((self.output / 'count-response.json').exists())
        self.assertEqual(self.verify()['status'], 'unknown')
        self.assertIsNone(self.verify()['input_tokens'])

    def test_saved_response_or_calculated_fit_tampering_rejected(self):
        self.count()
        raw = (self.output / 'count-response.json').read_bytes()
        (self.output / 'count-response.json').write_bytes(raw.replace(b'80', b'70'))
        with self.assertRaises(ValueError):
            self.verify()
        (self.output / 'count-response.json').write_bytes(raw)
        record = artifacts.load(self.output / 'result.json')
        record['fits_recorded_limits'] = False
        (self.output / 'result.json').write_text(json.dumps(record))
        with self.assertRaises(ValueError):
            self.verify()

    def test_started_identity_and_unexpected_files_rejected(self):
        self.count()
        unexpected = self.output / 'answer.txt'
        unexpected.write_text('not a review')
        with self.assertRaises(ValueError):
            self.verify()
        unexpected.unlink()
        started = artifacts.load(self.output / 'started.json')
        started['request_id'] = 'different-request'
        (self.output / 'started.json').write_text(json.dumps(started))
        with self.assertRaises(ValueError):
            self.verify()

    def test_symlink_limits_and_receipt_rejected(self):
        real = self.limits
        self.limits = self.root / 'linked-limits'
        self.limits.symlink_to(real)
        with self.assertRaises(ValueError):
            self.count()
        self.limits = real
        self.count()
        response = self.output / 'count-response.json'
        saved = self.root / 'saved-response'
        response.rename(saved)
        response.symlink_to(saved)
        with self.assertRaises(ValueError):
            self.verify()


if __name__ == '__main__':
    unittest.main()
