"""Exercise single-condition recovery with preserved artifacts and mocked transport."""
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import MagicMock, patch
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import npm_pr_acquisition_recovery as recovery
import npm_pr_study as study
PARENT=Path(os.environ.get('NPM_PR_ACQUISITION_PARENT','/parent'))/'npm-pr-study'


@unittest.skipUnless((PARENT/'samples/job-0012/result.json').is_file(),'Requires preserved failed acquisition artifact')
class AcquisitionRecoveryTest(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/'study'
        shutil.copytree(PARENT,self.root)
        self.original=recovery.inventory(PARENT)
        prior_ids=[int(p.name) for p in (self.root/'history/acquisition-recovery').glob('*') if p.is_dir()]
        self.parent_run=str(max(prior_ids,default=0)+1)
        self.prior_archived_attempts=sum(json.loads(p.read_text())['transport_attempts'] for p in (self.root/'history/acquisition-recovery').glob('*/*/failed-sample/result.json'))
        self.failed_attempts=json.loads((self.root/'samples/job-0012/result.json').read_text())['transport_attempts']
        self.retained_attempts=sum(json.loads(p.read_text())['transport_attempts'] for p in (self.root/'samples').glob('*/result.json') if p.parent.name!='job-0012')

    def tearDown(self):
        self.assertEqual(recovery.inventory(PARENT),self.original)

    def prepare(self):
        return recovery.prepare(self.root,self.parent_run,'job-0012')

    def run_mock(self):
        response=MagicMock()
        response.__enter__.return_value.read.return_value=json.dumps({'candidates':[{'finishReason':'STOP','content':{'parts':[{'text':'## PR Review\nComplete mock answer.'}]}}]}).encode()
        with patch.dict(os.environ,{'GEMINI_API_KEY':'unit-key','GEMINI_PROJECT_TIER':'free'}),patch('urllib.request.urlopen',return_value=response) as http,patch('time.sleep'):
            study.run(SimpleNamespace(output_root=self.root,max_assessments=1))
        self.assertEqual(http.call_count,1)
        return json.loads(http.call_args.args[0].data)

    def test_only_failed_job_is_retried_with_unchanged_transport(self):
        protocol=(self.root/'protocol.json').read_bytes()
        with patch('urllib.request.urlopen') as http:self.prepare()
        http.assert_not_called()
        request=self.run_mock()
        self.assertEqual(request['generationConfig'],{'maxOutputTokens':16384})
        audit=recovery.verify(self.root,self.parent_run,'job-0012')
        self.assertEqual((audit['recorded'],audit['unavailable'],audit['unstarted']),(12,0,12))
        self.assertEqual(audit['archived_failed_transport_attempts'],self.prior_archived_attempts+self.failed_attempts)
        self.assertEqual(audit['current_result_transport_attempts'],self.retained_attempts+1)
        self.assertEqual((self.root/'protocol.json').read_bytes(),protocol)
        self.assertFalse((self.root/'samples/job-0013').exists())
        old=json.loads((PARENT/'samples/job-0012/requests/completion-01.json').read_text())
        new=json.loads((self.root/'samples/job-0012/requests/completion-01.json').read_text())
        self.assertEqual(old['transport_messages_sha256'],new['transport_messages_sha256'])
        self.assertEqual(old['generation'],new['generation'])

    def test_completed_answer_cannot_be_resubmitted(self):
        before=recovery.inventory(self.root)
        with self.assertRaisesRegex(ValueError,'Only unavailable'):
            recovery.prepare(self.root,self.parent_run,'job-0011')
        self.assertEqual(recovery.inventory(self.root),before)

    def test_modified_input_rejected_before_mutation(self):
        (self.root/'prs/pr-platform-02/inputs/source.messages.json').write_text('[]')
        with self.assertRaisesRegex(ValueError,'Frozen PR input'):
            self.prepare()
        self.assertTrue((self.root/'samples/job-0012/result.json').is_file())

    def test_interrupted_submission_not_automatically_retried(self):
        (self.root/'samples/job-0012/in-progress.json').write_text('{}')
        with self.assertRaisesRegex(ValueError,'Interrupted or received'):
            self.prepare()

    def test_repeat_preparation_rejected(self):
        self.prepare()
        with self.assertRaisesRegex(ValueError,'already prepared'):
            self.prepare()

    def test_failed_history_tampering_detected(self):
        self.prepare();self.run_mock()
        p=recovery.history_path(self.root,self.parent_run,'job-0012')/'failed-sample/result.json'
        p.write_text('{}')
        with self.assertRaisesRegex(ValueError,'history changed'):
            recovery.verify(self.root,self.parent_run,'job-0012')

    def test_previous_answer_tampering_detected(self):
        self.prepare();self.run_mock()
        (self.root/'samples/job-0011/result.json').write_text('{}')
        with self.assertRaisesRegex(ValueError,'Retained file changed'):
            recovery.verify(self.root,self.parent_run,'job-0012')
