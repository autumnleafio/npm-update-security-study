import json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'scripts'))
import check_npm_review_output as check
import npm_review_openai as a

class OutputValidationTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.root=Path(t.name).resolve()
        settings=dict(model='synthetic',instructions='Review',reasoning={'effort':'medium'},max_output_tokens=16384,
                      store=False,stream=False,background=False,truncation='disabled',tools=[])
        a.write_json(self.root/'schedule.json',dict(settings=settings))
        self.prepared=self.root/'prepared'
        self.hash=check.prepare(ROOT,self.root/'schedule.json',check.collection.digest_file(self.root/'schedule.json'),self.prepared)['plan_sha256']
        self.out=self.root/'run';self.calls=0
    def run_case(self,scenario='complete',allow=True):
        def post(*args,**kwargs):
            self.calls+=1
            if scenario=='timeout':raise check.transport.TransportFailure('synthetic')
            status,raw=a.mock_response(scenario,'synthetic')
            return dict(http_status=status,body=raw,provider_request_id='synthetic',retry_after=None)
        return check.run(self.prepared,self.hash,self.out,allow_api=allow,_post=post)
    def test_complete_keeps_development_classification(self):
        r=self.run_case();self.assertTrue(r['complete_development_answer']);self.assertFalse(r['main_results'])
        self.assertFalse(r['sufficient_output_for_every_main_case_proven'])
    def test_partial_not_saved(self):
        self.run_case('incomplete');self.assertFalse((self.out/'answer.txt').exists());self.assertFalse((self.out/'response.json').exists())
    def test_no_retry_or_overwrite(self):
        self.run_case('rate_limit')
        with self.assertRaises(FileExistsError):self.run_case()
        self.assertEqual(self.calls,1)
    def test_unknown_stays_unknown(self):self.assertEqual(self.run_case('timeout')['status'],'unknown')
    def test_changed_request_rejected(self):
        (self.prepared/'request.json').write_text('{}')
        with self.assertRaises(ValueError):self.run_case()
        self.assertEqual(self.calls,0)
    def test_explicit_opt_in_required(self):
        with self.assertRaises(ValueError):self.run_case(allow=False)
        self.assertEqual(self.calls,0)

if __name__=='__main__':unittest.main()
