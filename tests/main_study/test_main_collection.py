import copy,json
from pathlib import Path
import sys,tempfile,unittest
from unittest import mock
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import npm_review_openai as a
import npm_review_main_collection as c


class MainCollectionTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.root=Path(t.name).resolve()
        self.requests=self.root/'requests';self.requests.mkdir()
        self.body=dict(model='synthetic',reasoning={'effort':'medium'},instructions='Review source only',
                       input='module.exports = 0;',max_output_tokens=128,store=False,stream=False,
                       background=False,truncation='disabled',tools=[])
        self.request=self.requests/'case-a.json';a.write_json(self.request,self.body)
        self.contract=dict(schema_version=1,purpose='collection_development_contract',protocol_frozen=True,
            validation_complete=True,implementations=c.implementations(),binding_sha256='1'*64,
            criteria_set_sha256='2'*64,scoring_policy_sha256='3'*64,protocol_sha256='4'*64,validation_sha256='5'*64,
            max_attempts=2,timeout=60,automatic_retry=False,uncertain_retry_allowed=False,
            retryable_reasons=list(c.RETRYABLE),settings={k:v for k,v in self.body.items() if k!='input'},
            conditions=[dict(condition_id='case-a-r'+str(i),case_id='case-a',repetition=i,
                             request_file='case-a.json',request_sha256=c.digest_file(self.request)) for i in (0,1,2)])
        self.cp=self.root/'contract.json';self.save_contract();self.out=self.root/'run';self.calls=[]

    def save_contract(self):
        self.cp.write_bytes(a.canonical(self.contract)+b'\n');self.hash=c.digest_file(self.cp)

    def response(self,scenario='complete'):
        def post(endpoint,body,**kwargs):
            self.calls.append((endpoint,copy.deepcopy(body)))
            if scenario=='timeout':raise c.transport.TransportFailure('synthetic')
            code,raw=a.mock_response(scenario,'synthetic')
            return dict(http_status=code,body=raw,provider_request_id='synthetic',retry_after=None)
        return post

    def collect(self,scenario='complete',**kwargs):
        return c.collect(self.cp,self.hash,self.requests,'case-a-r0',self.out,_post=self.response(scenario),**kwargs)

    def verify(self):return c.verify(self.cp,self.hash,self.requests,'case-a-r0',self.out)

    def test_complete_resume_does_not_resend(self):
        self.assertEqual(self.collect()['status'],'complete');self.assertTrue(self.collect()['resumed'])
        self.assertEqual(len(self.calls),1);self.assertFalse(self.verify()['main_results'])
        self.assertEqual(self.calls[0][1],self.body)

    def test_partial_answer_not_saved_and_explicit_retry(self):
        self.assertEqual(self.collect('incomplete')['status'],'unavailable')
        self.assertFalse((self.out/'attempt-0001/answer.txt').exists())
        self.assertFalse((self.out/'attempt-0001/response.json').exists())
        with self.assertRaises(ValueError):self.collect()
        self.assertEqual(self.collect(retry_reason='Retry incomplete output under unchanged settings')['status'],'complete')
        self.assertEqual(len(self.verify()['attempts']),2)

    def test_timeout_stays_unknown_no_retry(self):
        self.assertEqual(self.collect('timeout')['status'],'unknown')
        with self.assertRaises(ValueError):self.collect(retry_reason='Retry')
        self.assertEqual(len(self.calls),1)

    def test_auth_error_not_retried(self):
        self.collect('auth_error')
        with self.assertRaises(ValueError):self.collect(retry_reason='Retry')

    def test_rate_limit_can_retry_once(self):
        self.collect('rate_limit');self.collect('rate_limit',retry_reason='Retry after cooldown')
        with self.assertRaises(ValueError):self.collect(retry_reason='Third attempt')
        self.assertEqual(len(self.calls),2)

    def test_refusal_not_saved_or_retried(self):
        self.collect('refusal')
        self.assertFalse((self.out/'attempt-0001/answer.txt').exists())
        with self.assertRaises(ValueError):self.collect(retry_reason='Retry')

    def test_changed_request_blocks_before_transport(self):
        self.request.write_text('{}')
        with self.assertRaises(ValueError):self.collect()
        self.assertEqual(self.calls,[])

    def test_extra_private_field_rejected(self):
        self.body['expected_answer']='PRIVATE';self.request.write_bytes(a.canonical(self.body)+b'\n')
        for x in self.contract['conditions']:x['request_sha256']=c.digest_file(self.request)
        self.save_contract()
        with self.assertRaises(ValueError):self.collect()

    def test_unfrozen_contract_rejected(self):
        self.contract['protocol_frozen']=False;self.save_contract()
        with self.assertRaises(ValueError):self.collect()

    def test_development_contract_cannot_make_real_call(self):
        with mock.patch.object(c.transport,'post') as post, mock.patch.object(c.transport,'load_key') as key:
            with self.assertRaises(ValueError):c.collect(self.cp,self.hash,self.requests,'case-a-r0',self.out,allow_api=True)
        post.assert_not_called();key.assert_not_called()

    def test_main_requires_explicit_api_and_cannot_mock(self):
        self.contract['purpose']='main_generation_contract';self.save_contract()
        with self.assertRaises(ValueError):self.collect()
        with mock.patch.object(c.transport,'load_key') as key:
            with self.assertRaises(ValueError):c.collect(self.cp,self.hash,self.requests,'case-a-r0',self.out)
        key.assert_not_called()

    def test_live_adapter_contract_without_network(self):
        self.contract.update(purpose='main_generation_contract',generation_design='single_pass_per_case')
        self.contract['conditions']=self.contract['conditions'][:1];self.save_contract()
        with mock.patch.object(c.transport,'load_key',return_value='synthetic-not-a-key') as key, \
             mock.patch.object(c.transport,'post',side_effect=self.response()) as post:
            result=c.collect(self.cp,self.hash,self.requests,'case-a-r0',self.out,allow_api=True)
        self.assertEqual(result['status'],'complete');self.assertFalse(result['simulated'])
        key.assert_called_once();post.assert_called_once()
        self.assertEqual(post.call_args.args[0],'/v1/responses')
        self.assertEqual(post.call_args.args[1],self.body)
        # Temporary synthetic artifacts only: no network or real credential read.

    def test_main_repeated_generation_is_blocked(self):
        self.contract.update(purpose='main_generation_contract',generation_design='single_pass_per_case');self.save_contract()
        with mock.patch.object(c.transport,'load_key') as key:
            with self.assertRaisesRegex(ValueError,'only one initial condition'):
                c.collect(self.cp,self.hash,self.requests,'case-a-r1',self.out,allow_api=True)
        key.assert_not_called()

    def test_saved_answer_tamper_rejected(self):
        self.collect();(self.out/'attempt-0001/answer.txt').write_text('changed')
        with self.assertRaises(ValueError):self.verify()

    def test_interrupted_attempt_remains_unknown(self):
        self.collect('rate_limit');(self.out/'attempt-0001/result.json').unlink()
        self.assertEqual(self.verify()['status'],'unknown')
        with self.assertRaises(ValueError):self.collect(retry_reason='Retry')

    def test_repeat_input_identity_enforced(self):
        self.contract['conditions'][1]['request_sha256']='f'*64;self.save_contract()
        with self.assertRaises(ValueError):self.collect()

    def test_wrong_case_identity_rejected(self):
        self.contract['conditions'][0]['case_id']='case-b';self.save_contract()
        with self.assertRaises(ValueError):self.collect()

    def test_repeat_without_initial_rejected(self):
        self.contract['conditions']=self.contract['conditions'][1:];self.save_contract()
        with self.assertRaises(ValueError):c.load_contract(self.cp,self.hash)

    def test_active_lock_rejected(self):
        self.collect();(self.out/'.lock').write_text('')
        with self.assertRaises(ValueError):self.verify()

    def test_unknown_condition_no_call(self):
        with self.assertRaises(ValueError):c.collect(self.cp,self.hash,self.requests,'case-other-r0',self.out,_post=self.response())
        self.assertEqual(self.calls,[])


if __name__=='__main__':unittest.main()
