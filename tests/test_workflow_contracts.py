"""Exercise the actual preflight shell, without starting Actions or APIs."""
import os
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).parents[1]


def step_script(path, title):
    text = path.read_text().split('      - name: ' + title + '\n', 1)[1]
    text = text.split('\n      - name:', 1)[0]
    script = text.split('        run: |\n', 1)[1]
    return '\n'.join(line[10:] for line in script.splitlines() if line.startswith('          '))


class WorkflowContractsTest(unittest.TestCase):
    def run_preflight(self, **changes):
        env = dict(os.environ, SCANNER_REF='a'*40, FIXTURES_REF='b'*40,
                   STUDY_PHASE='prepare', MAX_ASSESSMENTS='1', GEMINI_PROJECT_TIER='unconfirmed',
                   GROQ_ACCOUNT_TIER='unconfirmed', NPM_STUDY_PROVIDERS='both')
        env.update(changes)
        script = step_script(ROOT/'.github/workflows/npm-input-study.yml', 'Validate requested condition')
        return subprocess.run(['bash', '-e', '-c', script], env=env, capture_output=True, text=True)

    def test_offline_preparation_accepts_no_account_confirmation(self):
        self.assertEqual(self.run_preflight().returncode, 0)

    def test_evaluation_rejects_unconfirmed_account(self):
        self.assertNotEqual(self.run_preflight(STUDY_PHASE='evaluate').returncode, 0)
        self.assertEqual(self.run_preflight(STUDY_PHASE='evaluate', GEMINI_PROJECT_TIER='free', GROQ_ACCOUNT_TIER='free').returncode, 0)

    def test_mutable_and_invalid_refs_are_rejected(self):
        for ref in ('main', '', 'a'*39, '$(exit 0)', 'z'*40):
            with self.subTest(ref=ref):
                self.assertNotEqual(self.run_preflight(SCANNER_REF=ref).returncode, 0)

    def test_request_count_is_bounded_by_defined_conditions(self):
        for count in ('0', '-1', '11', '21', '30', '1; exit 0'):
            self.assertNotEqual(self.run_preflight(MAX_ASSESSMENTS=count).returncode, 0)
        self.assertEqual(self.run_preflight(MAX_ASSESSMENTS='10').returncode, 0)

    def test_each_selected_provider_requires_its_own_confirmation(self):
        self.assertEqual(self.run_preflight(STUDY_PHASE='evaluate', NPM_STUDY_PROVIDERS='gemini', GEMINI_PROJECT_TIER='free').returncode, 0)
        self.assertEqual(self.run_preflight(STUDY_PHASE='evaluate', NPM_STUDY_PROVIDERS='groq', GROQ_ACCOUNT_TIER='free').returncode, 0)
        self.assertNotEqual(self.run_preflight(STUDY_PHASE='evaluate', GEMINI_PROJECT_TIER='free').returncode, 0)
        self.assertNotEqual(self.run_preflight(STUDY_PHASE='evaluate', GROQ_ACCOUNT_TIER='free').returncode, 0)
        self.assertEqual(self.run_preflight(MAX_ASSESSMENTS='20').returncode, 0)
        self.assertNotEqual(self.run_preflight(MAX_ASSESSMENTS='20', NPM_STUDY_PROVIDERS='gemini').returncode, 0)
        self.assertNotEqual(self.run_preflight(NPM_STUDY_PROVIDERS='all-api').returncode, 0)

    def test_legacy_workflow_also_rejects_mutable_refs(self):
        script = step_script(ROOT/'.github/workflows/ai-advisory-scan.yml', 'Validate immutable research refs')
        result = subprocess.run(['bash', '-e', '-c', script], env=dict(os.environ, SCANNER_REF='main', FIXTURES_REF='b'*40),
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)


if __name__ == '__main__':
    unittest.main()
