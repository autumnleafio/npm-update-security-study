"""Recovery integration against an immutable downloaded parent; no provider calls."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch, MagicMock
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import npm_pr_study as study
from npm_pr_output_recovery import amend_output
PARENT=Path(os.environ.get('NPM_PR_RECOVERY_PARENT','/parent'))

@unittest.skipUnless((PARENT/'npm-pr-study/protocol.json').is_file(),'Requires preserved pre-amendment artifact')
class OutputRecoveryTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix='output-recovery-test-')
        self.addCleanup(self.tmp.cleanup)
        self.artifact=Path(self.tmp.name)/'artifact'
        shutil.copytree(PARENT,self.artifact)
        self.root=self.artifact/'npm-pr-study'
        self.args=SimpleNamespace(output_root=self.root,parent_run_id='42937565744',discarded_run_id='42963100464')

    def test_carries_complete_pairs_and_rescreens_remaining_jobs_without_http(self):
        old=json.loads((self.root/'protocol.json').read_text())
        files={str(p.relative_to(self.root)):p.read_bytes() for prefix in ('samples','blind-candidates','prs','scoring') for p in (self.root/prefix).rglob('*') if p.is_file()}
        with patch('urllib.request.urlopen') as http:amend_output(self.args)
        http.assert_not_called()
        revised=study.verify_frozen(self.root)
        self.assertEqual(revised['output_budget_amendment']['remaining_generation'],{'maxOutputTokens':16384})
        self.assertEqual(len(revised['output_budget_amendment']['retained_result_sha256']),2)
        for rel,raw in files.items():self.assertEqual((self.root/rel).read_bytes(),raw,rel)
        for i,job in enumerate(revised['jobs']):
            self.assertEqual(job['input_screening']['reserved_output_tokens'],4096 if i<2 else 16384)
            self.assertEqual(job['transport_messages_sha256'],old['jobs'][i]['transport_messages_sha256'])
            self.assertTrue(job['input_screening']['fits'])
        self.assertEqual(revised['expectations'],old['expectations'])
        self.assertEqual(revised['rubric'],old['rubric'])
        response=MagicMock()
        response.__enter__.return_value.read.return_value=json.dumps({'candidates':[{'finishReason':'STOP','content':{'parts':[{'text':'## PR Review\nComplete response.'}]}}]}).encode()
        with patch.dict(os.environ,{'GEMINI_API_KEY':'unit-key','GEMINI_PROJECT_TIER':'free'}),patch('urllib.request.urlopen',return_value=response) as http,patch('time.sleep'):
            study.run(SimpleNamespace(output_root=self.root,max_assessments=1))
        self.assertEqual(http.call_count,1)
        self.assertEqual(json.loads(http.call_args.args[0].data)['generationConfig'],{'maxOutputTokens':16384})
        result=json.loads((self.root/'samples/job-0003/result.json').read_text())
        self.assertEqual(result['status'],'recorded')
        self.assertEqual(result['job']['transport_messages_sha256'],old['jobs'][2]['transport_messages_sha256'])
        study.verify_frozen(self.root)
        for rel,raw in files.items():
            if rel.startswith(('samples/','blind-candidates/','prs/')):
                self.assertEqual((self.root/rel).read_bytes(),raw,rel)

    def test_modified_input_is_rejected_before_mutation(self):
        before=(self.root/'protocol.json').read_bytes()
        target=self.root/'prs/pr-expression-02/inputs/source.messages.json'
        target.write_text('[]')
        with self.assertRaisesRegex(ValueError,'Frozen PR input'):
            amend_output(self.args)
        self.assertEqual((self.root/'protocol.json').read_bytes(),before)
        self.assertFalse((self.root/'history/output-budget-parent.json').exists())

    def test_collector_change_is_not_accepted_as_budget_recovery(self):
        current=study.implementation_hashes()
        key=next(k for k in current if k.startswith('scanner/collectors/'))
        current[key]='0'*64
        with patch.object(study,'implementation_hashes',return_value=current):
            with self.assertRaisesRegex(ValueError,'may not alter collectors'):
                amend_output(self.args)
        self.assertFalse((self.root/'history/output-budget-parent.json').exists())
