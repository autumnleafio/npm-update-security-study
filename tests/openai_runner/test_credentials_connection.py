import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import npm_review_openai as artifacts
import npm_review_openai_transport as transport
import check_openai_connection as connection


class CredentialsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.key = self.root / 'key'
        self.key.write_bytes(b'synthetic-credential\n')
        self.key.chmod(0o600)
        self.env = mock.patch.dict(os.environ, {'OPENAI_API_KEY_FILE': str(self.key)}, clear=True)
        self.env.start()
        self.addCleanup(self.env.stop)

    def test_private_file_with_terminal_newline(self):
        self.assertEqual(transport.load_key(), 'synthetic-credential')
        self.key.write_bytes(b'synthetic-credential\r\n')
        self.assertEqual(transport.load_key(), 'synthetic-credential')

    def test_group_readable_rejected(self):
        self.key.chmod(0o640)
        with self.assertRaises(ValueError):
            transport.load_key()

    def test_wrong_owner_rejected(self):
        with mock.patch.object(transport.os, 'geteuid', return_value=os.geteuid() + 1):
            with self.assertRaises(ValueError):
                transport.load_key()

    def test_symlink_and_fifo_rejected(self):
        link = self.root / 'link'
        link.symlink_to(self.key)
        fifo = self.root / 'fifo'
        os.mkfifo(fifo, 0o600)
        for path in (link, fifo, self.root):
            with mock.patch.dict(os.environ, {'OPENAI_API_KEY_FILE': str(path)}):
                with self.assertRaises(ValueError):
                    transport.load_key()

    def test_ambiguous_sources_rejected(self):
        with mock.patch.dict(os.environ, {'OPENAI_API_KEY': 'other-credential'}):
            with self.assertRaises(ValueError):
                transport.load_key()

    def test_malformed_files_never_echo_contents(self):
        for raw in (b'', b'key\nextra', b'key\n\n', b'key value', b'\xff', b'x' * 4097):
            self.key.write_bytes(raw)
            with self.assertRaises(ValueError) as caught:
                transport.load_key()
            self.assertNotIn('extra', str(caught.exception))
            self.assertNotIn('key value', str(caught.exception))

    def test_missing_file_does_not_fall_back(self):
        self.key.unlink()
        with self.assertRaises(ValueError):
            transport.load_key()


class ConnectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.output = Path(self.temp.name) / 'diagnostic'
        self.env = mock.patch.dict(os.environ, {'OPENAI_API_KEY': 'synthetic-credential'}, clear=True)
        self.env.start()
        self.addCleanup(self.env.stop)
        self.post = mock.Mock(side_effect=[self.count_reply(), self.generation_reply()])

    def reply(self, raw, status=200):
        return dict(http_status=status, body=raw, request_id='client-test',
                    provider_request_id='provider-test', retry_after=None)

    def count_reply(self, count=20):
        return self.reply(json.dumps({'object': 'response.input_tokens', 'input_tokens': count}).encode())

    def generation_reply(self, scenario='complete'):
        status, raw = artifacts.mock_response(scenario, 'gpt-6.1-sol')
        return self.reply(raw, status)

    def run_check(self):
        return connection.check(self.output, allow_api=True, _post=self.post)

    def test_explicit_api_opt_in_required(self):
        with self.assertRaises(ValueError):
            connection.check(self.output, _post=self.post)
        self.post.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_two_calls_exact_body_no_secret_in_artifacts(self):
        result = self.run_check()
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['requests_attempted'], 2)
        self.assertTrue(result['generation_access_validated'])
        self.assertFalse(result['main_input_fit_validated'])
        self.assertEqual(self.post.call_count, 2)
        first, second = self.post.call_args_list
        self.assertEqual(first.args[0], '/v1/responses/input_tokens')
        self.assertEqual(second.args[0], '/v1/responses')
        for key in first.args[1]:
            self.assertEqual(first.args[1][key], second.args[1][key])
        for path in self.output.rglob('*'):
            if path.is_file():
                self.assertNotIn(b'synthetic-credential', path.read_bytes())

    def test_completed_directory_never_resubmitted(self):
        self.run_check()
        self.post.reset_mock()
        with self.assertRaises(FileExistsError):
            self.run_check()
        self.post.assert_not_called()

    def test_failed_count_prevents_generation(self):
        self.post.side_effect = [self.reply(b'', 401)]
        result = self.run_check()
        self.assertEqual(result['status'], 'unavailable')
        self.assertEqual(result['requests_attempted'], 1)
        self.assertFalse((self.output / 'generation-started.json').exists())

    def test_count_guard_prevents_generation(self):
        self.post.side_effect = [self.count_reply(1025)]
        self.assertEqual(self.run_check()['status'], 'unavailable')
        self.post.assert_called_once()

    def test_invalid_count_prevents_generation(self):
        self.post.side_effect = [self.reply(b'{"input_tokens":20}')]
        self.assertEqual(self.run_check()['status'], 'unavailable')
        self.post.assert_called_once()

    def test_uncertain_count_not_retried(self):
        self.post.side_effect = transport.TransportFailure('transport_outcome_unknown')
        self.assertEqual(self.run_check()['status'], 'unknown')
        self.assertTrue((self.output / 'count-started.json').exists())
        self.post.assert_called_once()

    def test_incomplete_generation_is_not_saved(self):
        self.post.side_effect = [self.count_reply(), self.generation_reply('incomplete')]
        self.assertEqual(self.run_check()['status'], 'unavailable')
        self.assertFalse((self.output / 'answer.txt').exists())
        self.assertFalse((self.output / 'response.json').exists())
        for path in self.output.iterdir():
            self.assertNotIn(b'PARTIAL RESPONSE MUST NOT', path.read_bytes())

    def test_credential_failure_before_any_journal_or_call(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ValueError):
                self.run_check()
        self.post.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_configuration_failure_during_attempt_is_recorded(self):
        self.post.side_effect = ValueError('synthetic-credential')
        self.assertEqual(self.run_check()['status'], 'unavailable')
        self.assertNotIn('synthetic-credential', (self.output / 'count-result.json').read_text())


if __name__ == '__main__':
    unittest.main()
