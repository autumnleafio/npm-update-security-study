import json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'));sys.path.insert(0,str(ROOT/'tests/study_binding'))
import test_study_binding as fixtures
import npm_review_single_pass as schedule
import npm_review_openai as artifacts


class SinglePassTests(unittest.TestCase):
    def setUp(self):
        self.f=fixtures.BindingTests();self.f.setUp();self.addCleanup(self.f.doCleanups)
        self.root=self.f.root;self.old=self.f.prepare()['binding_sha256'];self.prepared=self.root/'prepared'
        self.out=self.root/'single-pass.json'

    def prepare(self):return schedule.prepare(self.root,self.prepared,self.old,self.out)

    def test_one_per_case_preserves_sources_and_history(self):
        previous=(self.prepared/'binding.json').read_bytes();r=self.prepare()
        s=artifacts.load(self.out);old=json.loads(previous)
        self.assertEqual(len(old['conditions']),9);self.assertEqual(len(s['conditions']),3)
        self.assertEqual(s['cases'],old['cases']);self.assertEqual(s['settings'],old['settings'])
        self.assertEqual(previous,(self.prepared/'binding.json').read_bytes())
        self.assertTrue(all(c['repetition']==0 for c in s['conditions']))
        self.assertEqual(schedule.verify(self.root,self.out,r['schedule_sha256'])['planned_llm_conditions'],3)

    def test_tampered_schedule_rejected_even_with_new_hash(self):
        self.prepare();s=artifacts.load(self.out);s['conditions'].append(dict(s['conditions'][0],repetition=1))
        self.out.write_bytes(artifacts.canonical(s)+b'\n')
        with self.assertRaises(ValueError):schedule.verify(self.root,self.out,schedule.binding.sha(self.out))

    def test_changed_source_blocks_preparation(self):
        (self.root/'sources/synthetic-0/head/index.js').write_text('changed')
        with self.assertRaises(ValueError):self.prepare()

    def test_changed_request_blocks_preparation(self):
        next((self.prepared/'requests').iterdir()).write_text('{}')
        with self.assertRaises(ValueError):self.prepare()

    def test_existing_schedule_not_overwritten(self):
        self.prepare()
        with self.assertRaises(FileExistsError):self.prepare()


if __name__=='__main__':unittest.main()
