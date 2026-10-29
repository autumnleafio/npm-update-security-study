"""Execute the actual main-study preflight shell with no model credentials."""
import os
from pathlib import Path
import subprocess
import unittest
ROOT=Path(__file__).parents[2]


class MainWorkflowTest(unittest.TestCase):
    def preflight(self,**changes):
        text=(ROOT/'.github/workflows/npm-main-study.yml').read_text().split('      - name: Validate main-study condition\n',1)[1].split('\n      - name:',1)[0]
        body=text.split('        run: |\n',1)[1]
        script='\n'.join(line[10:] for line in body.splitlines() if line.startswith('          '))
        env=dict(os.environ,SCANNER_REF='a'*40,FIXTURES_REF='b'*40,STUDY_PHASE='prepare',MAX_ASSESSMENTS='1',
            PREPARED_RUN_ID='',PREPARED_RUN_ATTEMPT='1',REVIEW_FILE='studies/npm-main-v1.json',GEMINI_PROJECT_TIER='unconfirmed',GROQ_ACCOUNT_TIER='unconfirmed')
        env.update(changes)
        return subprocess.run(['bash','-e','-c',script],cwd=ROOT,env=env,text=True,capture_output=True)
    def test_prepare_needs_no_provider_account(self):self.assertEqual(self.preflight().returncode,0)
    def test_evaluation_requires_both_free_accounts_and_prepared_run(self):
        self.assertNotEqual(self.preflight(STUDY_PHASE='evaluate').returncode,0)
        self.assertNotEqual(self.preflight(STUDY_PHASE='evaluate',GEMINI_PROJECT_TIER='free',GROQ_ACCOUNT_TIER='free').returncode,0)
        self.assertEqual(self.preflight(STUDY_PHASE='evaluate',GEMINI_PROJECT_TIER='free',GROQ_ACCOUNT_TIER='free',PREPARED_RUN_ID='123').returncode,0)
    def test_budget_and_refs_are_bounded(self):
        for value in ('0','145','-1','1; exit 0','99999999999999999999999'):
            self.assertNotEqual(self.preflight(MAX_ASSESSMENTS=value).returncode,0)
        self.assertEqual(self.preflight(MAX_ASSESSMENTS='144').returncode,0)
        self.assertNotEqual(self.preflight(SCANNER_REF='main').returncode,0)
    def test_review_record_must_stay_in_checkout(self):
        for path in ('../outside.json','/tmp/review.json','does-not-exist.json'):
            self.assertNotEqual(self.preflight(STUDY_PHASE='evaluate',GEMINI_PROJECT_TIER='free',GROQ_ACCOUNT_TIER='free',PREPARED_RUN_ID='123',REVIEW_FILE=path).returncode,0)


if __name__=='__main__':unittest.main()
