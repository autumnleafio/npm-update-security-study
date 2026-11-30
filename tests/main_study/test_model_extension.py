import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
import npm_review_model_extension as e

class ExtensionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name).resolve();self.out=self.root/'extension'
        self.out.mkdir();(self.out/'requests').mkdir()
        self.item={'case_id':'case-test','request_file':'case-test.json'}
        self.plan={'conditions':[self.item]}
        e.a.write_json(self.out/'plan.json',self.plan)
        self.request={'model':e.MODEL,'instructions':'Use source only.','input':'Untrusted source text.','reasoning':{'effort':'medium'}}
        e.a.write_json(self.out/'requests/case-test.json',self.request)
    def tearDown(self):self.tmp.cleanup()
    def count(self,post):
        with patch.object(e,'validate',return_value=self.plan),patch.object(e.transport,'load_key',return_value='test-only'),patch.object(e.transport,'post',side_effect=post) as transport:
            result=e.count_one(self.root,self.out,'case-test',True)
        return result,transport.call_count
    def reply(self,*args,**kwargs):
        self.assertEqual(args[0],'/v1/responses/input_tokens')
        self.assertEqual(args[1],self.request)
        return {'http_status':200,'body':json.dumps({'object':'response.input_tokens','input_tokens':200}).encode(),'provider_request_id':'test'}
    def test_only_model_changes(self):
        parent={**self.request,'model':'gpt-6.1-sol','max_output_tokens':16384,'tools':[]}
        before=json.dumps(parent,sort_keys=True)
        new=e.model_only(parent)
        self.assertEqual({k:v for k,v in new.items() if k!='model'},{k:v for k,v in parent.items() if k!='model'})
        self.assertEqual(before,json.dumps(parent,sort_keys=True))
    def test_complete_count_never_resent(self):
        result,calls=self.count(self.reply);self.assertEqual(calls,1);self.assertTrue(result['fits'])
        result,calls=self.count(lambda *a,**k:self.fail('Resent count'));self.assertEqual(calls,0)
    def test_interrupted_count_never_resent(self):
        (self.out/'counts/case-test').mkdir(parents=True)
        result,calls=self.count(lambda *a,**k:self.fail('Resent uncertain count'))
        self.assertEqual(result['status'],'unknown');self.assertEqual(calls,0)
    def test_http_failure_retained_without_retry(self):
        result,_=self.count(lambda *a,**k:{'http_status':429,'body':b'','provider_request_id':'test'})
        self.assertEqual(result['reason'],'http_429')
        _,calls=self.count(lambda *a,**k:self.fail('Automatic retry'));self.assertEqual(calls,0)
    def test_count_tampering_rejected(self):
        self.count(self.reply)
        (self.out/'counts/case-test/response.json').write_text('{"object":"response.input_tokens","input_tokens":1}')
        with self.assertRaises(ValueError):e.verify_count(self.out,self.item)
    def test_input_changed_after_count_rejected(self):
        self.count(self.reply)
        (self.out/'requests/case-test.json').write_text(json.dumps({**self.request,'input':'changed'}))
        with self.assertRaises(ValueError):e.verify_count(self.out,self.item)
    def test_long_context_budget_reserves_full_request(self):
        self.assertAlmostEqual(e.upper_cost(272000),.68+.16384)
        self.assertAlmostEqual(e.upper_cost(272001),1.360005+.24576)
    def test_no_freeze_with_missing_count(self):
        with patch.object(e,'validate',return_value=self.plan):
            with self.assertRaises(ValueError):e.freeze(self.root,self.out)
        self.assertFalse((self.out/'collection-contract.json').exists())

if __name__=='__main__':unittest.main()
