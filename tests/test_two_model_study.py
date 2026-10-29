"""Run the real adapters with recorded synthetic HTTP responses, never an API."""
import argparse
import copy
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch
import urllib.error

spec = importlib.util.spec_from_file_location('two_model_study', Path(__file__).parents[1]/'scripts/run-npm-input-study.py')
study = importlib.util.module_from_spec(spec)
spec.loader.exec_module(study)

TEXT = '## Overall Assessment\nStatic evidence only; runtime remains unknown.'


class Response:
    def __init__(self, body):
        self.body = body
    def __enter__(self): return self
    def __exit__(self, *args): pass
    def read(self): return json.dumps(self.body).encode()


def success(provider):
    if provider == 'gemini':
        return {'modelVersion':'gemini-server', 'usageMetadata':{'totalTokenCount':17},
                'candidates':[{'content':{'parts':[{'text':'hidden-gemini-reasoning','thought':True}, {'text':TEXT}]},
                               'finishReason':'STOP'}]}
    return {'model':'openai/gpt-oss-120b','id':'response-groq','system_fingerprint':'fp',
            'usage':{'prompt_tokens':11,'completion_tokens':7,'total_tokens':18},
            'choices':[{'message':{'content':TEXT,'reasoning':'hidden-groq-reasoning'},'finish_reason':'stop','index':0}]}


class FakeClient(study.GeminiClient):
    calls = []
    def _assess_group(self, *args, **kwargs):
        self.calls.append((self.job['id'],self.job['provider']))
        self._transport_attempts += 1
        self._last_provider_text = TEXT
        return TEXT


class TwoModelStudyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workspace=tempfile.TemporaryDirectory()
        cls.prepared=Path(cls.workspace.name)/'prepared'
        cls.account=Path(cls.workspace.name)/'account.json'
        cls.account.write_text(json.dumps({'account_tier_attestations':{
            p:{'tier':'Free (billing not configured)','source':'test only'} for p in study.MODELS}}))
        study.prepare(argparse.Namespace(evidence_root=Path('/evidence'),output_root=cls.prepared,
            attestation=cls.account,providers='both'))

    @classmethod
    def tearDownClass(cls):cls.workspace.cleanup()

    def setUp(self):
        self.workspace=tempfile.TemporaryDirectory();self.addCleanup(self.workspace.cleanup)
        self.root=Path(self.workspace.name)/'run';shutil.copytree(self.prepared,self.root)
        self.args=argparse.Namespace(output_root=self.root,max_assessments=2)
        self.env=patch.dict(os.environ,{'GEMINI_API_KEY':'test-gemini-secret','GROQ_API_KEY':'test-groq-secret'})
        self.env.start();self.addCleanup(self.env.stop)
        self.network=patch('urllib.request.urlopen',side_effect=AssertionError('Network forbidden'))
        self.urlopen=self.network.start();self.addCleanup(self.network.stop)
        self.sleep=patch('time.sleep');self.sleep.start();self.addCleanup(self.sleep.stop)
        FakeClient.calls=[]

    def protocol(self):return json.loads((self.root/'protocol.json').read_text())

    def freeze(self, protocol):
        study.dump(self.root/'protocol.json',protocol)
        (self.root/'protocol.sha256').write_text(study.digest((self.root/'protocol.json').read_bytes())+'\n')

    def test_both_providers_share_all_ten_inputs_and_one_R0_per_state(self):
        protocol=self.protocol();self.assertEqual(len(protocol['jobs']),20)
        self.assertEqual(set(protocol['providers']),{'gemini','groq'})
        for case in protocol['cases']:
            for mode in ('source','observations'):
                jobs=[j for j in protocol['jobs'] if j['case']==case and j['mode']==mode]
                self.assertEqual({j['provider'] for j in jobs},{'gemini','groq'})
                for field in ('evidence_sha256','messages_sha256','transport_messages_sha256','input_utf8_bytes'):
                    self.assertEqual(jobs[0][field],jobs[1][field])
                self.assertTrue(all(j['input_token_count'] is None for j in jobs))
            report=json.loads((self.root/'offline-assessment'/case/'R0.json').read_text())
            self.assertEqual(report['input_messages_sha256'],next(j['messages_sha256'] for j in protocol['jobs'] if j['case']==case and j['mode']=='observations'))
        self.assertEqual(json.loads((self.root/'progress.json').read_text())['generation_requests'],0)
        self.urlopen.assert_not_called()

    def test_real_adapters_send_matching_evidence_and_record_usage_without_secrets_or_reasoning(self):
        requests=[]
        def respond(request, **kwargs):
            provider='groq' if 'api.groq.com' in request.full_url else 'gemini'
            requests.append((provider,json.loads(request.data)))
            return Response(success(provider))
        self.urlopen.side_effect=respond
        study.run(self.args)
        self.assertEqual([p for p,_ in requests],['gemini','groq'])
        gemini,groq=(body for _,body in requests)
        self.assertEqual(gemini['contents'][0]['parts'][0]['text'],groq['messages'][1]['content'])
        self.assertEqual(gemini['systemInstruction']['parts'][0]['text'],groq['messages'][0]['content'])
        self.assertEqual(groq['model'],'openai/gpt-oss-120b')
        self.assertFalse(groq['include_reasoning'])
        self.assertEqual(groq['reasoning_effort'],'medium')
        self.assertEqual(groq['max_completion_tokens'],gemini['generationConfig']['maxOutputTokens'])
        metadata=[json.loads(p.read_text()) for p in sorted((self.root/'samples').rglob('response-metadata.json'))]
        self.assertEqual(metadata[0][0]['usageMetadata']['totalTokenCount'],17)
        self.assertEqual(metadata[1][0]['usage']['total_tokens'],18)
        progress=json.loads((self.root/'progress.json').read_text())
        self.assertEqual(progress['generation_requests'],2)
        self.assertTrue(all(r['status']=='recorded' for r in progress['jobs']))
        for path in (self.root/'samples').rglob('*'):
            if path.is_file():
                for forbidden in ('test-gemini-secret','test-groq-secret','hidden-gemini-reasoning','hidden-groq-reasoning'):
                    self.assertNotIn(forbidden,path.read_text())
        self.assertTrue(list((self.root/'samples').rglob('openai-gpt-oss-120b.assessment.json')))

    def test_Groq_413_is_terminal_not_retried_and_counts_against_the_global_cap(self):
        def respond(request,**kwargs):
            if 'api.groq.com' in request.full_url:
                raise urllib.error.HTTPError('https://unused.invalid',413,'Payload Too Large',{},io.BytesIO(b'{"error":"TPM requested-token limit"}'))
            return Response(success('gemini'))
        self.urlopen.side_effect=respond
        study.run(self.args)
        self.assertEqual(self.urlopen.call_count,2)
        results=json.loads((self.root/'progress.json').read_text())['jobs']
        self.assertEqual([r['status'] for r in results],['recorded','unavailable'])
        self.assertIn('413',results[1]['error'])
        self.assertEqual(results[1]['transport_attempts'],1)
        self.args.max_assessments=1
        study.run(self.args,FakeClient)
        self.assertEqual(FakeClient.calls,[('sample-03','groq')])

    def test_selected_account_and_keys_are_checked_before_any_provider_call(self):
        with patch.dict(os.environ,{'GROQ_API_KEY':''}):
            with self.assertRaisesRegex(ValueError,'GROQ_API_KEY is missing'):study.run(self.args,FakeClient)
        protocol=self.protocol();protocol['providers']['groq']['account_tier_attestation']['tier']='unconfirmed'
        self.freeze(protocol)
        with self.assertRaisesRegex(ValueError,'groq requires a confirmed Free'):study.run(self.args,FakeClient)
        self.assertEqual(FakeClient.calls,[]);self.urlopen.assert_not_called()

    def test_failure_of_one_provider_does_not_erase_or_prevent_the_other(self):
        class Failing(FakeClient):
            def _assess_group(self,*args,**kwargs):
                self.calls.append((self.job['id'],self.job['provider']))
                raise RuntimeError('failure test-gemini-secret test-groq-secret')
        study.run(self.args,{'gemini':Failing,'groq':FakeClient})
        self.assertEqual(FakeClient.calls,[('sample-01','gemini'),('sample-02','groq')])
        result=next((self.root/'samples/sample-01').rglob('result.json')).read_text()
        self.assertNotIn('test-gemini-secret',result);self.assertNotIn('test-groq-secret',result)
        for path in (self.root/'samples').rglob('*.assessment.json'):
            self.assertNotIn('test-gemini-secret',path.read_text())
            self.assertNotIn('test-groq-secret',path.read_text())

    def test_frozen_v3_is_rejected_without_rewriting_or_running_it(self):
        protocol=self.protocol();protocol['schema']='npm-five-state-exploratory-v3';self.freeze(protocol)
        before=(self.root/'protocol.json').read_bytes()
        with self.assertRaisesRegex(ValueError,'Unsupported study protocol'):study.run(self.args,FakeClient)
        self.assertEqual(before,(self.root/'protocol.json').read_bytes());self.assertEqual(FakeClient.calls,[])

    def test_later_input_drift_is_rejected_before_the_first_request(self):
        path=self.root/'prepared/cases/realistic/npm-chain-05/inputs/observations.messages.json'
        payload=json.loads(path.read_text());payload[0]['content']+='changed';path.write_text(json.dumps(payload))
        with self.assertRaisesRegex(ValueError,'prompt hash changed'):study.run(self.args,FakeClient)
        self.assertEqual(FakeClient.calls,[])

    def test_empty_or_truncated_responses_are_saved_as_unavailable(self):
        for kind in ('empty','truncated'):
            with self.subTest(kind=kind):
                self.root=Path(self.workspace.name)/kind;shutil.copytree(self.prepared,self.root)
                def respond(request,**kwargs):
                    provider='groq' if 'api.groq.com' in request.full_url else 'gemini'
                    body=success(provider)
                    if provider=='groq':
                        if kind=='empty':body['choices'][0]['message']['content']=''
                        else:body['choices'][0]['finish_reason']='length'
                    return Response(body)
                self.urlopen.side_effect=respond
                study.run(argparse.Namespace(output_root=self.root,max_assessments=2))
                result=json.loads(next((self.root/'samples/sample-02').rglob('result.json')).read_text())
                self.assertEqual(result['status'],'unavailable')
                self.assertTrue(list((self.root/'samples/sample-02').rglob('response-metadata.json')))

    def test_Groq_transient_failure_retries_without_a_new_logical_sample(self):
        self.urlopen.side_effect=[Response(success('gemini')),
            urllib.error.HTTPError('https://unused.invalid',429,'Rate Limit',{},io.BytesIO(b'{}')),
            Response(success('groq'))]
        study.run(self.args)
        self.assertEqual(self.urlopen.call_count,3)
        result=json.loads(next((self.root/'samples/sample-02').rglob('result.json')).read_text())
        self.assertEqual(result['completion_attempts'],1);self.assertEqual(result['transport_attempts'],2)

    def test_provider_reliability_controls_remain_separate(self):
        protocol=self.protocol();protocol['providers']['groq']['reliability']['request_delay']=3
        self.assertEqual(protocol['providers']['gemini']['reliability']['request_delay'],60)
        self.freeze(protocol)
        settings={}
        class Recording(FakeClient):
            def _assess_group(self,*args,**kwargs):
                settings[self.job['provider']]=self.request_delay
                return super()._assess_group(*args,**kwargs)
        study.run(self.args,Recording)
        self.assertEqual(settings,{'gemini':60,'groq':3})

    def test_inflight_second_provider_blocks_before_any_new_request(self):
        path=self.root/'samples/sample-02/cases/control/npm-chain-01/in-progress.json'
        path.parent.mkdir(parents=True);path.write_text('{}')
        with self.assertRaisesRegex(ValueError,'Interrupted request'):study.run(self.args,FakeClient)
        self.assertEqual(FakeClient.calls,[])

    def test_groq_only_preparation_and_run_do_not_require_Gemini_credentials(self):
        target=Path(self.workspace.name)/'groq-only'
        study.prepare(argparse.Namespace(evidence_root=Path('/evidence'),output_root=target,
            attestation=self.account,providers='groq'))
        protocol=json.loads((target/'protocol.json').read_text())
        self.assertEqual(set(protocol['providers']),{'groq'});self.assertEqual(len(protocol['jobs']),10)
        with patch.dict(os.environ,{'GEMINI_API_KEY':''}):
            study.run(argparse.Namespace(output_root=target,max_assessments=1),{'groq':FakeClient})
        self.assertEqual(FakeClient.calls,[('sample-01','groq')])


if __name__=='__main__':unittest.main()
