import copy,json,sys,tempfile,unittest
from pathlib import Path
from unittest import mock
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'));sys.path.insert(0,str(ROOT/'tests/study_binding'))
import test_study_binding as fixtures
import npm_review_openai as a
import npm_review_main_collection as collection
import npm_review_main_criteria as schema
import npm_review_main_scoring as main
import npm_review_scoring as scoring


class MainScoringTests(unittest.TestCase):
    def setUp(self):
        f=fixtures.BindingTests();f.setUp();self.addCleanup(f.doCleanups);self.f=f;self.root=f.root
        self.bundle=self.root/f.refs['synthetic-0']['bundle'];self.bundle_hash=f.refs['synthetic-0']['bundle_sha256']
        self.evidence=a.load(self.bundle/'evidence.json');self.alias=a.load(self.bundle/'manifest.json')['aliases']['case']
        self.condition=self.alias+'-r0';self.policy_path=ROOT/'policies/npm-review-scoring-v5-draft.json'
        self.policy_hash=collection.digest_file(self.policy_path);self.policy=a.load(self.policy_path)
        source=next(x for x in self.evidence['head']['files'] if x['path']=='index.js')
        self.citation=dict(state='head',path='index.js',sha256=source['sha256'],line_start=1,line_end=1,quote=source['text'].rstrip('\n'))
        checkpoint=dict(checkpoint_id='constant',kind='context_item',behavior='The head exports the number 0.',
            entry_or_trigger='Module evaluation; not executed',source_sink_or_effect='Constant export',base_evidence=[],head_evidence=[self.citation],
            temporal_relation='not_applicable',required_claim_elements=['The head exports the number 0.'],
            scope='Synthetic source',normal_purpose_context='Synthetic numeric export',unknowns=['No execution observed'],
            acceptable_review_action='Describe the source',applicability={
                'llm-source':dict(applicable=True,rationale='Synthetic context'),
                'guarddog-local-source':dict(applicable=False,rationale='No prose context required')})
        case=dict(case_id=self.alias,canonical_package='synthetic-0',base_version='1.0.0',head_version='1.0.1',
            stratum='development',campaign_or_package_group='synthetic-group',source_route='synthetic',
            archive_and_file_hashes={'files':{s:{x['path']:x['sha256'] for x in self.evidence[s]['files']} for s in ('base','head')}},
            source_scope='Synthetic',omitted_artifacts=[],external_dependency_limits=['No runtime'],checkpoint_ids=[],
            context_item_ids=['constant'],allowed_review_actions=['Describe source'],eligibility_evidence='Test fixture only')
        self.criteria=dict(schema_version=1,purpose=schema.PURPOSE,status='source_reviewed',outcomes_used=False,
                           source_record_sha256=a.digest(a.canonical(a.load(self.bundle/'audit.json')['criteria_record'])),bundle_sha256=self.bundle_hash,case=case,checkpoints=[checkpoint])
        self.criteria_path=self.root/'main-criteria.json';self.save_criteria()
        self.requests=self.root/'main-requests';self.requests.mkdir();self.req=self.requests/(self.alias+'.json')
        self.req.write_bytes((self.bundle/'request.json').read_bytes());body=a.load(self.req)
        self.contract=dict(schema_version=1,purpose='collection_development_contract',protocol_frozen=True,validation_complete=True,
            implementations=collection.implementations(),binding_sha256='1'*64,criteria_set_sha256=collection.digest_file(self.index),
            scoring_policy_sha256=self.policy_hash,protocol_sha256='4'*64,validation_sha256='5'*64,
            max_attempts=2,timeout=60,automatic_retry=False,uncertain_retry_allowed=False,retryable_reasons=list(collection.RETRYABLE),
            settings={k:v for k,v in body.items() if k!='input'},conditions=[dict(case_id=self.alias,condition_id=self.condition,
                repetition=0,request_file=self.req.name,request_sha256=collection.digest_file(self.req))])
        self.cp=self.root/'main-contract.json';self.save_contract();self.run=self.root/'collection';self.out=self.root/'scored'

    def save_criteria(self):
        self.criteria_path.write_bytes(a.canonical(self.criteria)+b'\n');self.criteria_hash=collection.digest_file(self.criteria_path)
        self.index=self.root/'criteria-index.json'
        self.index.write_bytes(a.canonical(dict(cases=[dict(case_id=self.alias,criteria_sha256=self.criteria_hash,
                    evidence_sha256=collection.digest_file(self.bundle/'evidence.json'))]))+b'\n')

    def save_contract(self):
        self.cp.write_bytes(a.canonical(self.contract)+b'\n');self.contract_hash=collection.digest_file(self.cp)

    def collect(self,scenario='complete'):
        def post(endpoint,body,**kwargs):
            status,raw=a.mock_response(scenario,body['model'])
            if scenario=='complete':
                d=json.loads(raw);d['output'][0]['content'][0]['text']='The head exports the number 0.';raw=a.canonical(d)
            return dict(http_status=status,body=raw,provider_request_id='synthetic',retry_after=None)
        return collection.collect(self.cp,self.contract_hash,self.requests,self.condition,self.run,_post=post)

    def prepare(self,run=True):
        result=main.prepare(self.bundle,self.bundle_hash,self.criteria_path,self.criteria_hash,self.policy_path,self.policy_hash,
            self.cp,self.contract_hash,self.requests,self.condition,self.out,self.index,llm_run=self.run if run else None)
        self.packet_hash=result['packet_sha256'];self.annotation=a.load(self.out/'annotation-template.json')
        return result

    def annotate(self):
        text='The head exports the number 0.'
        claim=dict(claim_id='export',verbatim_quote=text,response_location=dict(document='answer',start=0,end=len(text)),
            deduplication_group='export',claim_status='supported',source_citations=[self.citation],rationale='Exact synthetic source statement',
            temporal_relation='not_applicable',temporal_status='not_applicable',behavior_level='text_or_reference',uncertainty_reason=None)
        self.annotation['methods']['llm-source'].update(review_status='complete',claims=[claim],findings=[],
            coverage=[dict(checkpoint_id='constant',status='captured',rationale='Constant export identified',
                           element_claim_ids={text:['export']})],action=dict(status='not_applicable',claim_ids=[],rationale='No action statement'))

    def score(self):
        path=self.root/'annotations.json';path.write_bytes(a.canonical(self.annotation)+b'\n')
        return main.score(self.out/'packet.json',self.packet_hash,path,collection.digest_file(path),self.root/'score.json')

    def test_complete_pipeline_keeps_simulation_and_undefined_ratios(self):
        self.collect();self.prepare();self.annotate();r=self.score()
        self.assertFalse(r['main_results']);self.assertIsNone(r['paired_common_risk_capture'])
        metric=r['methods']['llm-source']['metrics'];self.assertEqual(metric['context_coverage']['counts']['captured'],1)
        self.assertIsNone(metric['risk_capture']['rate']);self.assertIsNone(r['methods']['guarddog-local-source']['metrics'])

    def test_partial_response_cannot_be_scored(self):
        self.collect('incomplete');self.prepare();self.annotate()
        with self.assertRaises(ValueError):self.score()

    def test_missing_response_remains_missing(self):
        self.prepare(run=False);r=self.score();self.assertIsNone(r['methods']['llm-source']['metrics'])

    def test_wrong_quote_rejected(self):
        self.collect();self.prepare();self.annotate();self.annotation['methods']['llm-source']['claims'][0]['verbatim_quote']='Different'
        with self.assertRaises(ValueError):self.score()

    def test_source_citation_mismatch_rejected(self):
        self.criteria['checkpoints'][0]['head_evidence'][0]['quote']='wrong'
        with self.assertRaises(ValueError):schema.validate(self.criteria,self.evidence,self.policy)

    def test_baseline_prose_penalty_rejected(self):
        self.criteria['checkpoints'][0]['applicability']['guarddog-local-source']['applicable']=True
        with self.assertRaises(ValueError):schema.validate(self.criteria,self.evidence,self.policy)

    def test_empty_required_elements_rejected(self):
        self.criteria['checkpoints'][0]['required_claim_elements']=[]
        with self.assertRaises(ValueError):schema.validate(self.criteria,self.evidence,self.policy)

    def test_outcome_dependent_criteria_rejected(self):
        self.criteria['outcomes_used']=True
        with self.assertRaises(ValueError):schema.validate(self.criteria,self.evidence,self.policy)

    def test_scoring_index_binding_rejected(self):
        self.collect();self.index.write_text('{}')
        with self.assertRaises(ValueError):self.prepare()

    def test_changed_policy_rejected(self):
        self.collect();self.contract['scoring_policy_sha256']='f'*64;self.save_contract()
        with self.assertRaises(ValueError):self.prepare()

    def test_unsupported_claim_cannot_capture_checkpoint(self):
        self.collect();self.prepare();self.annotate()
        # The engine validates quotes/evidence shape, not semantic entailment.
        self.annotation['methods']['llm-source']['claims'][0]['claim_status']='unsupported'
        with self.assertRaises(ValueError):self.score()

    def risk_criteria(self):
        # The numeric export is a synthetic metric checkpoint, not a security finding.
        c=self.criteria['checkpoints'][0];c['kind']='risk_checkpoint'
        c['applicability']['guarddog-local-source']=dict(applicable=True,rationale='Synthetic shared scope')
        self.criteria['case'].update(checkpoint_ids=['constant'],context_item_ids=[])
        self.save_criteria();self.contract['criteria_set_sha256']=collection.digest_file(self.index);self.save_contract()

    def test_paired_capture_and_miss_use_same_checkpoint(self):
        import subprocess
        import run_guarddog_pair as baseline
        self.risk_criteria()
        report=a.canonical(dict(results={'synthetic-rule':[]},errors={},issues=0,risk_score={'score':0},risks=[]))
        def fake(command,**kwargs):
            return subprocess.CompletedProcess(command,0,report if command[1]=='run' else b'',b'')
        gd=self.root/'guarddog'
        with mock.patch.object(baseline.subprocess,'run',side_effect=fake):
            baseline.run_pair(self.root/'sources/synthetic-0/base',self.root/'sources/synthetic-0/head','sha256:'+'a'*64,gd)
        manifest=a.load(gd/'manifest.json');self.contract['baseline']={k:manifest[k] for k in ('image_id','isolation','profile')}
        self.save_contract()
        # Collect again under the final synthetic contract identity in a separate directory.
        self.run=self.root/'final-collection';self.collect()
        prepared=main.prepare(self.bundle,self.bundle_hash,self.criteria_path,self.criteria_hash,self.policy_path,self.policy_hash,
            self.cp,self.contract_hash,self.requests,self.condition,self.out,self.index,llm_run=self.run,
            guarddog_run=gd,guarddog_manifest_hash=collection.digest_file(gd/'manifest.json'))
        self.packet_hash=prepared['packet_sha256'];self.annotation=a.load(self.out/'annotation-template.json');self.annotate()
        self.annotation['methods']['guarddog-local-source'].update(review_status='complete',claims=[],findings=[],
            coverage=[dict(checkpoint_id='constant',status='missed',rationale='No synthetic alert',element_claim_ids={})],
            action=dict(status='not_applicable',claim_ids=[],rationale='No recommendation field'))
        result=self.score()['paired_common_risk_capture']
        self.assertEqual(result['llm-source']['rate'],1.0);self.assertEqual(result['guarddog-local-source']['rate'],0.0)

    def test_partial_mechanism_cannot_capture_checkpoint(self):
        self.risk_criteria();self.criteria['checkpoints'][0]['required_claim_elements'].append('A second required element')
        self.save_criteria();self.contract['criteria_set_sha256']=collection.digest_file(self.index);self.save_contract()
        self.collect();self.prepare();self.annotate()
        with self.assertRaises(ValueError):self.score()

    def test_original_review_binding_rejected(self):
        self.criteria['source_record_sha256']='a'*64;self.save_criteria()
        self.contract['criteria_set_sha256']=collection.digest_file(self.index);self.save_contract()
        with self.assertRaises(ValueError):self.prepare(run=False)

    def test_repeat_requires_same_case_and_request(self):
        self.contract['conditions'][0]['case_id']='wrong';self.save_contract()
        with self.assertRaises(ValueError):self.prepare(run=False)


if __name__=='__main__':unittest.main()
