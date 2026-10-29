import argparse
import copy
import importlib.util
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('study', Path(__file__).parents[1]/'scripts/run-npm-input-study.py')
study = importlib.util.module_from_spec(spec)
spec.loader.exec_module(study)


class FakeClient(study.GeminiClient):
    calls = []

    def _assess_group(self, *args, **kwargs):
        self.calls.append(self.job['id'])
        self._transport_attempts += 1
        self._last_provider_text = '## Overall Assessment\nStatic evidence only; runtime remains unknown.'
        return self._last_provider_text


class StudyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workspace = tempfile.TemporaryDirectory()
        cls.prepared = Path(cls.workspace.name)/'prepared'
        attestation = Path(cls.workspace.name)/'account.json'
        attestation.write_text(json.dumps({'account_tier_attestation': {'tier': 'Free (billing not configured)', 'source': 'unit test'}}))
        study.prepare(argparse.Namespace(evidence_root=Path('/evidence'), output_root=cls.prepared,
                                         attestation=attestation, providers="gemini"))

    @classmethod
    def tearDownClass(cls):
        cls.workspace.cleanup()

    def setUp(self):
        self.workspace = tempfile.TemporaryDirectory()
        self.addCleanup(self.workspace.cleanup)
        self.root = Path(self.workspace.name)/'run'
        shutil.copytree(self.prepared, self.root)
        self.args = argparse.Namespace(output_root=self.root, max_assessments=1)
        self.env = patch.dict(os.environ, {'GEMINI_API_KEY': 'test-secret'})
        self.env.start()
        self.addCleanup(self.env.stop)
        self.network = patch('urllib.request.urlopen', side_effect=AssertionError('Unexpected network request'))
        self.network.start()
        self.addCleanup(self.network.stop)
        FakeClient.calls = []

    def test_preparation_does_not_need_an_account_or_old_ignored_results(self):
        path = Path(self.workspace.name)/'unconfirmed'
        with patch.dict(os.environ, {'GEMINI_PROJECT_TIER': 'unconfirmed'}):
            study.prepare(argparse.Namespace(evidence_root=Path('/evidence'), output_root=path, attestation=None, providers="gemini"))
        args = argparse.Namespace(output_root=path, max_assessments=1)
        with self.assertRaisesRegex(ValueError, 'confirmed Free project'):
            study.run(args, FakeClient)
        self.assertEqual(FakeClient.calls, [])

    def test_offline_comparator_uses_identical_R1_input_and_leaves_grading_blank(self):
        protocol=json.loads((self.root/'protocol.json').read_text())
        for group in protocol['cases']:
            report=json.loads((self.root/'offline-assessment'/group/'R0.json').read_text())
            expected=next(j['messages_sha256'] for j in protocol['jobs'] if j['case']==group and j['mode']=='observations')
            self.assertEqual(report['input_messages_sha256'],expected)
            for mode in ('source','observations'):
                model_input=(self.root/'prepared'/group/'inputs'/f'{mode}.messages.json').read_text()
                self.assertNotIn('expected_statement',model_input)
                self.assertNotIn('npm-chain-dev-v1',model_input)
                self.assertNotIn('R0-PROCESS-CALL',model_input)
            sheet=json.loads((self.root/'offline-assessment'/group/'scoring-sheet.json').read_text())
            self.assertTrue(all(row['verdict'] is None for row in sheet['items']))
        sheet=json.loads((self.root/'offline-assessment/cases/control/npm-chain-03/scoring-sheet.json').read_text())
        item=next(x for x in sheet['items'] if x['item_id']=='fixed-command-context')
        self.assertEqual(item['exposure']['source']['status'],'exposed')
        self.assertEqual(item['exposure']['observations']['status'],'not_exposed')

    def test_resume_does_not_repeat_a_completed_sample(self):
        study.run(self.args, FakeClient)
        study.run(self.args, FakeClient)
        self.assertEqual(FakeClient.calls, ['sample-01', 'sample-02'])
        results = json.loads((self.root/'progress.json').read_text())['jobs']
        self.assertEqual(len(results), 2)
        for result in results:
            self.assertFalse(result['fallback_used'])

    def test_R0_output_drift_blocks_before_any_completion(self):
        path=self.root/'offline-assessment/cases/control/npm-chain-01/R0.json'
        report=json.loads(path.read_text())
        report['findings'].append({'statement':'invented comparison result'})
        path.write_text(json.dumps(report))
        with self.assertRaisesRegex(ValueError,'R0 comparison changed'):
            study.run(self.args,FakeClient)
        self.assertEqual(FakeClient.calls,[])

    def test_evidence_drift_blocks_before_any_completion(self):
        path = self.root/'corpus/cases/control/npm-chain-01/evidence/evidence.json'
        path.write_bytes(path.read_bytes()+b'\n')
        with self.assertRaisesRegex(ValueError, 'hash changed'):
            study.run(self.args, FakeClient)
        self.assertEqual(FakeClient.calls, [])

    def test_preview_drift_blocks_before_any_completion(self):
        path = self.root/'prepared/cases/control/npm-chain-01/inputs/source.messages.json'
        messages = json.loads(path.read_text())
        messages[0]['content'] += ' changed'
        path.write_text(json.dumps(messages))
        with self.assertRaisesRegex(ValueError, 'prompt hash changed'):
            study.run(self.args, FakeClient)
        self.assertEqual(FakeClient.calls, [])

    def test_implementation_drift_blocks_before_any_completion(self):
        with patch.object(study, 'implementation_hashes', return_value={'changed': 'yes'}):
            with self.assertRaisesRegex(ValueError, 'implementation changed'):
                study.run(self.args, FakeClient)
        self.assertEqual(FakeClient.calls, [])

    def test_inflight_sample_requires_inspection_before_resuming(self):
        path = self.root/'samples/sample-01/cases/control/npm-chain-01/in-progress.json'
        path.parent.mkdir(parents=True)
        path.write_text('{}')
        with self.assertRaisesRegex(ValueError, 'Interrupted request'):
            study.run(self.args, FakeClient)
        self.assertEqual(FakeClient.calls, [])

    def test_request_failure_is_redacted_and_not_silently_retried(self):
        class FailingClient(FakeClient):
            def _assess_group(self, *args, **kwargs):
                self.calls.append(self.job['id'])
                raise RuntimeError('request test-secret failed')
        study.run(self.args, FailingClient)
        result_path = next((self.root/'samples').rglob('result.json'))
        result = json.loads(result_path.read_text())
        self.assertEqual(result['status'], 'unavailable')
        self.assertNotIn('test-secret', result_path.read_text())
        study.run(self.args, FakeClient)
        self.assertEqual(FakeClient.calls, ['sample-01', 'sample-02'])

    def test_success_metadata_is_durable_without_hidden_thoughts(self):
        client = study.RecordedGeminiClient('test-secret')
        wire = [{'role': 'system', 'content': 'system'}, {'role': 'user', 'content': 'user'}]
        client.job = {'id': 'sample-x', 'mode': 'source', 'provider': 'gemini', 'model': 'gemini-3.8-flash',
                      'transport_messages_sha256': study.messages_hash(wire)}
        client.generation_settings = dict(study.MODELS['gemini']['generation'])
        client.job_output = self.root/'metadata'
        client.response_metadata = []
        body = {'modelVersion': 'server-version', 'usageMetadata': {'totalTokenCount': 7},
                'candidates': [{'content': {'parts': [{'text': 'visible'}, {'text': 'private reasoning', 'thought': True}]},
                                'finishReason': 'STOP'}]}
        with patch.object(study.GeminiClient, '_post_generate_content', return_value=copy.deepcopy(body)):
            filtered = client._post_generate_content('https://unused.invalid', {
                'systemInstruction': {'parts': [{'text': 'system'}]},
                'contents': [{'parts': [{'text': 'user'}]}]})
        self.assertNotIn('private reasoning', json.dumps(filtered))
        received = json.loads((client.job_output/'received/completion-01.json').read_text())
        self.assertEqual(received['visible_provider_text'], 'visible')
        self.assertEqual(received['metadata']['usageMetadata']['totalTokenCount'], 7)
        self.assertNotIn('private reasoning', json.dumps(received))


if __name__ == '__main__':
    unittest.main()
