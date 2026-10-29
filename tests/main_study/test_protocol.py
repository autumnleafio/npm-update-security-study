import argparse
import copy
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).parents[2];sys.path.insert(0,str(ROOT/'scripts'))
import npm_main_study as main
from npm_main_scoring import score_sheet, verify_sources


class FakeClient(main.runtime.GeminiClient):
    calls=[]
    def _assess_group(self,*args,**kwargs):
        self.calls.append(self.job.copy());self._transport_attempts+=1
        self._last_provider_text='## Overall Assessment\nStatic evidence only. Runtime remains unknown.'
        return self._last_provider_text


class MainStudyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporary=tempfile.TemporaryDirectory();cls.prepared=Path(cls.temporary.name)/'prepared'
        main.prepare(argparse.Namespace(manifest=ROOT/'studies/npm-main-v1.json',evidence_root=Path('/evidence'),fixtures_root=Path('/fixtures'),output_root=cls.prepared,attestation=None))
    @classmethod
    def tearDownClass(cls):cls.temporary.cleanup()
    def setUp(self):
        self.temporary=tempfile.TemporaryDirectory();self.addCleanup(self.temporary.cleanup)
        self.root=Path(self.temporary.name)/'study';shutil.copytree(self.prepared,self.root)
        self.args=argparse.Namespace(output_root=self.root,review_file=None,max_assessments=1)
        self.env=patch.dict(os.environ,{'GEMINI_API_KEY':'fake-gemini','GROQ_API_KEY':'fake-groq','GEMINI_PROJECT_TIER':'free','GROQ_ACCOUNT_TIER':'free'})
        self.env.start();self.addCleanup(self.env.stop)
        self.network=patch('urllib.request.urlopen',side_effect=AssertionError('Network forbidden'))
        self.urlopen=self.network.start();self.addCleanup(self.network.stop)
        FakeClient.calls=[]
    def approve(self):
        path=self.root/'review.json';review=json.loads(path.read_text())
        review.update(status='approved',reviewer='unit-test-human-declaration',reviewer_type='human',reviewed_at='2026-10-29T12:00:00+00:00',
          rubric_checked=True,expectations_checked_against_source=True,policy_and_case_selection_checked=True)
        main.dump(path,review)
    def run_fake(self):main.run(self.args,{'gemini':FakeClient,'groq':FakeClient})
    def test_balanced_repetitions_input_identity_and_R0_counts(self):
        p=json.loads((self.root/'protocol.json').read_text());self.assertEqual(len(p['cases']),12);self.assertEqual(len(p['jobs']),144)
        self.assertEqual({j['sample'] for j in p['jobs']},{1,2,3})
        for case in p['cases']:
            for sample in (1,2,3):
                jobs=[j for j in p['jobs'] if j['case']==case and j['sample']==sample]
                self.assertEqual({(j['provider'],j['mode']) for j in jobs},{(a,b) for a in ('gemini','groq') for b in ('source','observations')})
            for mode in ('source','observations'):
                jobs=[j for j in p['jobs'] if j['case']==case and j['mode']==mode]
                self.assertEqual(len({j['messages_sha256'] for j in jobs}),1)
                self.assertEqual(len({j['transport_messages_sha256'] for j in jobs}),1)
        key=json.loads((self.root/'candidate-key.json').read_text());self.assertEqual(len(key),156)
        self.assertEqual(sum(c['method']=='R0' for c in key),12)
        self.assertTrue(all(json.loads(p.read_text())['reviewer'] is None for p in (self.root/'scoring').glob('*.json')))
        self.assertEqual(json.loads((self.root/'progress.json').read_text())['generation_requests'],0)
        self.urlopen.assert_not_called()
    def test_human_review_and_both_Free_accounts_are_required_before_requests(self):
        with self.assertRaisesRegex(ValueError,'Human review'):self.run_fake()
        self.approve()
        with patch.dict(os.environ,{'GROQ_ACCOUNT_TIER':'unconfirmed'}):
            with self.assertRaisesRegex(ValueError,'Free account'):self.run_fake()
        self.assertEqual(FakeClient.calls,[])
    def test_success_writes_initial_candidates_and_resume_never_repeats(self):
        self.approve();self.run_fake();self.run_fake()
        self.assertEqual(len(FakeClient.calls),2);self.assertNotEqual(FakeClient.calls[0]['id'],FakeClient.calls[1]['id'])
        reports=list((self.root/'samples').rglob('*.assessment.json'));self.assertEqual(len(reports),2)
        self.assertTrue(all(p.name in ('gemini-3.8-flash.assessment.json','openai-gpt-oss-120b.assessment.json') for p in reports))
        key=json.loads((self.root/'candidate-key.json').read_text())
        ids=[next(c['candidate_id'] for c in key if c['job_id']==j['id']) for j in FakeClient.calls]
        for candidate in ids:
            text=self.root/'blind-candidates'/candidate/'initial.md';sheet=json.loads((self.root/'scoring'/f'{candidate}.json').read_text())
            self.assertEqual(sheet['candidate_sha256'],main.digest(text.read_bytes()));self.assertIsNone(sheet['coverage'][0]['verdict'])
    def test_real_provider_adapters_send_frozen_messages_and_record_usage(self):
        self.approve();self.args.max_assessments=4
        jobs=json.loads((self.root/'protocol.json').read_text())['jobs'][:4];seen=[]
        class Response:
            def __init__(self,body):self.body=body
            def __enter__(self):return self
            def __exit__(self,*args):pass
            def read(self):return json.dumps(self.body).encode()
        def respond(request,**kwargs):
            payload=json.loads(request.data);job=jobs[len(seen)]
            if 'api.groq.com' in request.full_url:
                self.assertEqual(job['provider'],'groq');wire=payload['messages']
                body={'model':'openai/gpt-oss-120b','usage':{'total_tokens':12},
                    'choices':[{'message':{'content':'## Overall Assessment\nRuntime unknown.'},'finish_reason':'stop'}]}
            else:
                self.assertEqual(job['provider'],'gemini')
                wire=[{'role':'system','content':payload['systemInstruction']['parts'][0]['text']},
                      {'role':'user','content':payload['contents'][0]['parts'][0]['text']}]
                body={'modelVersion':'server-version','usageMetadata':{'totalTokenCount':11},
                    'candidates':[{'content':{'parts':[{'text':'## Overall Assessment\nRuntime unknown.'}]},'finishReason':'STOP'}]}
            self.assertEqual(main.canonical_hash(wire),job['transport_messages_sha256']);seen.append(job)
            return Response(body)
        self.urlopen.side_effect=respond
        with patch('time.sleep'):main.run(self.args)
        self.assertEqual(len(seen),4)
        self.assertEqual({(j['provider'],j['mode']) for j in seen},{(p,m) for p in ('gemini','groq') for m in ('source','observations')})
        self.assertEqual(len(list((self.root/'samples').rglob('response-metadata.json'))),4)
        self.assertEqual(json.loads((self.root/'progress.json').read_text())['generation_requests'],4)

    def test_all_inputs_and_inflight_markers_checked_before_first_call(self):
        self.approve();protocol=json.loads((self.root/'protocol.json').read_text());last=protocol['jobs'][-1]
        path=self.root/'samples'/last['id']/last['case']/'in-progress.json';main.dump(path,{})
        with self.assertRaisesRegex(ValueError,'Interrupted'):self.run_fake()
        path.unlink()
        source=self.root/'prepared'/last['case']/'inputs'/f"{last['mode']}.messages.json";source.write_text('[]')
        with self.assertRaisesRegex(ValueError,'Frozen input changed'):self.run_fake()
        self.assertEqual(FakeClient.calls,[])
    def test_changed_code_R0_or_review_protocol_blocks_generation(self):
        self.approve()
        with patch.object(main,'implementation_hashes',return_value={}):
            with self.assertRaisesRegex(ValueError,'implementation changed'):self.run_fake()
        review=json.loads((self.root/'review.json').read_text());review['protocol_sha256']='0'*64;main.dump(self.root/'review.json',review)
        with self.assertRaisesRegex(ValueError,'another protocol'):self.run_fake()
        self.assertEqual(FakeClient.calls,[])
    def test_completed_candidate_tampering_blocks_resume_without_new_calls(self):
        self.approve();self.run_fake()
        key=json.loads((self.root/'candidate-key.json').read_text())
        entry=next(c for c in key if c['job_id']==FakeClient.calls[0]['id'])
        path=self.root/'blind-candidates'/entry['candidate_id']/'initial.md';path.write_text('changed')
        with self.assertRaisesRegex(ValueError,'Saved candidate changed'):self.run_fake()
        self.assertEqual(len(FakeClient.calls),1)

    def test_failure_counts_against_cap_and_is_terminal(self):
        self.approve()
        class Failure(FakeClient):
            def _assess_group(self,*args,**kwargs):
                self.calls.append(self.job.copy());raise RuntimeError('fake-gemini fake-groq')
        main.run(self.args,{'gemini':Failure,'groq':Failure})
        self.assertEqual(len(FakeClient.calls),1)
        result=next((self.root/'samples').rglob('result.json')).read_text();self.assertNotIn('fake-gemini',result);self.assertNotIn('fake-groq',result)
        self.run_fake();self.assertEqual(len(FakeClient.calls),2)
    def test_no_auto_grading_and_changed_denominators_are_rejected(self):
        main.summarize(self.args);summary=json.loads((self.root/'scoring-summary.json').read_text())
        self.assertEqual(summary['scored_candidates'],0);self.assertEqual(len(summary['missing_or_unscored']),156)
        self.assertFalse(summary['automatic_grading'])
        self.assertEqual(len(summary['family_condition_summary']),20)
        self.assertEqual(summary['response_availability']['not_started'],144)
        self.assertTrue(all(row['descriptive_precision'] is None for row in summary['family_condition_summary']))
        key=next(c for c in json.loads((self.root/'candidate-key.json').read_text()) if c['method']=='R0')
        path=self.root/'scoring'/f"{key['candidate_id']}.json";sheet=json.loads(path.read_text());sheet['status']='complete';sheet['coverage'].pop();main.dump(path,sheet)
        with self.assertRaisesRegex(ValueError,'denominator'):main.summarize(self.args)
    def test_ground_truth_and_case_identifiers_do_not_enter_model_inputs(self):
        for path in (self.root/'prepared').rglob('*.messages.json'):
            text=path.read_text()
            for label in ('npm-main-','expected_statement','draft_not_human','selection_rationale','@ai-supply-chain-fixtures/'):
                self.assertNotIn(label,text)
    def test_source_pin_and_literal_expectations_fail_on_drift(self):
        ledger=json.loads((ROOT/'expectations/npm-main-v1.json').read_text());self.assertTrue(verify_sources(ledger,ROOT,Path('/fixtures')))
        changed=copy.deepcopy(ledger);next(iter(changed['sources'].values()))['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'source changed'):verify_sources(changed,ROOT,Path('/fixtures'))
        changed=copy.deepcopy(ledger);changed['cases'][0]['items'][-1]['source_checks'][0]['contains']=['missing-literal']
        with self.assertRaisesRegex(ValueError,'differs from source'):verify_sources(changed,ROOT,Path('/fixtures'))


class ScoringTest(unittest.TestCase):
    def setUp(self):
        self.rubric=json.loads((ROOT/'policies/npm-review-scoring-v1.json').read_text())
        self.sheet={'status':'complete','reviewer':'human-rater','reviewer_type':'human','reviewed_at':'2026-10-29',
          'candidate_sha256':main.digest(b'candidate'),'valid_evidence_refs':['fact-0001'],
          'claims':[{'claim_id':'c1','text':'A supported concern','status':'supported','category':'review_target',
                     'expected_item_ids':['visible'],'evidence_refs':['fact-0001'],'rationale':'Source confirms it'}],
          'coverage':[{'item_id':'visible','category':'review_target','exposure':{'observations':{'status':'exposed'}},'verdict':'supported','rationale':'Mapped claim'},
                      {'item_id':'lost','category':'review_target','exposure':{'observations':{'status':'not_exposed'}},'verdict':'not_exposed','rationale':'Extraction omitted it'}]}
    def test_model_and_pipeline_denominators_are_separate(self):
        values=score_sheet(self.sheet,'observations',self.rubric,'candidate')
        self.assertEqual(values['review_target_precision'],1)
        self.assertEqual(values['model_conditional_review_target_recall'],1)
        self.assertEqual(values['pipeline_review_target_recall'],0.5)
    def test_zero_denominators_are_undefined_not_perfect(self):
        self.sheet.update(claims=[],coverage=[])
        values=score_sheet(self.sheet,'observations',self.rubric,'candidate')
        self.assertIsNone(values['review_target_precision']);self.assertIsNone(values['pipeline_review_target_recall'])
    def test_unseen_items_cannot_be_declared_model_misses(self):
        self.sheet['coverage'][1]['verdict']='not_addressed'
        with self.assertRaisesRegex(ValueError,'Unexposed'):score_sheet(self.sheet,'observations',self.rubric,'candidate')
    def test_claims_need_support_and_candidate_identity(self):
        self.sheet['claims'][0]['evidence_refs']=[]
        with self.assertRaisesRegex(ValueError,'requires evidence'):score_sheet(self.sheet,'observations',self.rubric,'candidate')
        with self.assertRaisesRegex(ValueError,'candidate changed'):score_sheet(self.sheet,'observations',self.rubric,'different')
    def test_unresolved_precision_has_explicit_bounds(self):
        self.sheet['claims'].append({'claim_id':'c2','text':'unresolved','status':'needs_review','category':'review_target','expected_item_ids':[],'rationale':'Not enough evidence'})
        values=score_sheet(self.sheet,'observations',self.rubric,'candidate');self.assertEqual(values['precision_bounds'],[0.5,1])


if __name__=='__main__':unittest.main()
