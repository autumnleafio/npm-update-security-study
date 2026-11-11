"""Offline paired PR protocol and transport tests; all human entries are synthetic."""
from __future__ import annotations
import copy
from datetime import datetime, timezone
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import urllib.error
from dataclasses import replace

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import npm_pr_study as study
from npm_pr_inputs import messages, neutral_delta, evaluate_rules, evidence_refs, relative_file, paired_inputs
from npm_pr_scoring import grade, expectation_rows
from study_scoring import blank_sheet


class Response:
    def __init__(self,value):self.data=json.dumps(value).encode()
    def __enter__(self):return self
    def __exit__(self,*args):return False
    def read(self):return self.data


class PairedPRTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporary=tempfile.TemporaryDirectory(prefix='pr-tests-')
        cls.template=Path(cls.temporary.name)/'template'
        cls.evidence=Path(os.environ.get('NPM_PR_TEST_EVIDENCE','/evidence'))
        cls.fixtures=Path(os.environ.get('NPM_PR_TEST_FIXTURES','/fixtures'))
        study.prepare(SimpleNamespace(output_root=cls.template,manifest=ROOT/'studies/npm-pr-v4.json',
            evidence_root=cls.evidence,fixtures_root=cls.fixtures))

    @classmethod
    def tearDownClass(cls):cls.temporary.cleanup()

    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix='pr-test-')
        self.addCleanup(self.tmp.cleanup)
        self.out=Path(self.tmp.name)/'study';shutil.copytree(self.template,self.out)
        self.args=SimpleNamespace(output_root=self.out,max_assessments=1)
        self.protocol=json.loads((self.out/'protocol.json').read_text())
        self.key=json.loads((self.out/'candidate-key.json').read_text())

    def payload(self,pid,mode='observations'):
        return json.loads((self.out/'prs'/pid/'inputs'/(mode+'.payload.json')).read_text())

    def free(self):
        return patch.dict(os.environ,{'GEMINI_API_KEY':'unit-gemini-key','GROQ_API_KEY':'unit-groq-key',
            'GEMINI_PROJECT_TIER':'free','GROQ_ACCOUNT_TIER':'free'})

    def fake_http(self,request,timeout=None):
        payload=json.loads(request.data)
        self.requests.append(payload)
        text='## PR Review\nReview the supplied change. [pr/application.patch]'
        if 'generativelanguage' in request.full_url:
            return Response({'modelVersion':'synthetic-model','usageMetadata':{'totalTokenCount':12},
                'candidates':[{'finishReason':'STOP','content':{'parts':[{'text':'hidden','thought':True},{'text':text}]}}]})
        return Response({'model':'synthetic-model','usage':{'total_tokens':12},
            'choices':[{'finish_reason':'stop','message':{'content':text,'reasoning':'hidden'}}]})

    def execute(self,cap=1):
        self.args.max_assessments=cap;self.requests=[]
        with self.free(),patch('urllib.request.urlopen',side_effect=self.fake_http),patch('time.sleep'):
            study.run(self.args)

    def test_prepared_counts_and_pending_review(self):
        summary=json.loads((self.out/'preparation-summary.json').read_text())
        self.assertEqual((summary['prs'],summary['families'],summary['initial_jobs'],summary['R0_candidates'],summary['scoring_sheets']),(12,6,24,12,36))
        self.assertEqual(summary['model_requests'],0)
        self.assertTrue(self.protocol['runtime']['node'].startswith('v'))
        self.assertIn('python',self.protocol['runtime'])
        self.assertGreater(summary['visible_review_checkpoints'],0)
        self.assertEqual(json.loads((self.out/'review.json').read_text())['status'],'pending')
        self.assertTrue(all(json.loads(p.read_text())['status']=='pending' for p in (self.out/'scoring').glob('*.json')))

    def test_same_pr_context_and_joint_aliases(self):
        for pid in self.protocol['prs']:
            source=self.payload(pid,'source');obs=self.payload(pid)
            self.assertEqual(source['pr'],obs['pr'])
            encoded=json.dumps([source,obs])
            for label in ('@ai-supply-chain-fixtures','npm-main-','expected_statement','risk_relevant_added'):
                self.assertNotIn(label,encoded)
            def packages(side):
                return {json.loads(a['content'])['name'] for a in source[side]['artifacts']
                    if a['path'].endswith('/package.json')}
            self.assertEqual(packages('base'),packages('head'))
            self.assertTrue(all(a['path'].startswith('base/') for a in source['base']['artifacts']))
            self.assertTrue(all(a['path'].startswith('head/') for a in source['head']['artifacts']))

    def test_actual_patch_versions_and_source_diff(self):
        source=self.payload('pr-platform-02','source')
        self.assertIn('-    "',source['pr']['application_patch'])
        self.assertIn('1.1.0',source['pr']['application_patch'])
        self.assertIn('1.2.0',source['pr']['application_patch'])
        self.assertTrue(any('postinstall' in row['patch'] for row in source['dependency_source_patch']))
        self.assertNotEqual(source['pr']['base_snapshot_sha256'],source['pr']['head_snapshot_sha256'])

    def test_r0_receives_exact_observations_hash(self):
        for pid in self.protocol['prs']:
            payload=self.payload(pid)
            report=json.loads((self.out/'prs'/pid/'R0.json').read_text())
            self.assertEqual(report['input_payload_sha256'],study.canonical_hash(payload))
            self.assertEqual(report['input_messages_sha256'],study.canonical_hash(messages(payload)))

    def test_unchanged_static_behavior_is_not_new(self):
        payload=self.payload('pr-dispatch-02')
        payload['head']=copy.deepcopy(payload['base'])
        for artifact in payload['head']['artifacts']:artifact['path']=artifact['path'].replace('base/','head/',1)
        for observation in payload['head']['observations']:
            observation['source_path']=observation['source_path'].replace('base/','head/',1)
            observation['fact_id']=observation['fact_id'].replace('base-','head-',1)
        payload['delta']=neutral_delta(payload['base'],payload['head'])
        report=evaluate_rules(payload,self.protocol['rule_policy'])
        self.assertEqual(report['findings'],[])
        self.assertGreater(report['unchanged_observations'],0)

    def test_normal_decode_update_has_no_rule_alarm(self):
        report=json.loads((self.out/'prs/pr-expression-01/R0.json').read_text())
        self.assertEqual(report['findings'],[])

    def test_hook_addition_has_base_inventory_and_head_declaration(self):
        payload=self.payload('pr-platform-02')
        self.assertTrue(any(o['observation_type']=='lifecycle_inventory' for o in payload['base']['observations']))
        self.assertTrue(any(o['observation_type']=='lifecycle_declaration' for o in payload['head']['observations']))
        self.assertTrue(any(x['change']=='added' and x['observation_type']=='lifecycle_declaration' for x in payload['delta']))

    def test_fine_details_lost_without_zeroing_coarse_comparison(self):
        rows=json.loads((self.out/'prs/pr-platform-02/expectation-exposure.json').read_text())
        coarse=next(r for r in rows if r['category']=='review_target')
        fine=next(r for r in rows if r['category']=='calibration')
        self.assertEqual(coarse['exposure']['observations']['status'],'exposed')
        self.assertEqual(fine['exposure']['source']['status'],'exposed')
        self.assertEqual(fine['exposure']['observations']['status'],'not_exposed')

    def test_payload_or_source_change_rejected(self):
        target=self.out/'prs/pr-platform-01/inputs/observations.payload.json'
        target.write_text('{}')
        with self.assertRaisesRegex(ValueError,'Frozen PR input'):
            study.verify_frozen(self.out)

    def test_missing_base_evidence_is_not_treated_as_absence(self):
        missing=Path(self.tmp.name)/'missing';missing.mkdir()
        args=SimpleNamespace(output_root=Path(self.tmp.name)/'fresh',manifest=ROOT/'studies/npm-pr-v4.json',
            evidence_root=missing,fixtures_root=self.fixtures)
        with self.assertRaises(FileNotFoundError),patch('urllib.request.urlopen') as http:
            study.prepare(args)
        http.assert_not_called()

    def test_collection_keeps_human_review_and_scoring_pending(self):
        before = (self.out/'review.json').read_bytes()
        self.execute(1)
        self.assertEqual(len(self.requests), 1)
        self.assertEqual((self.out/'review.json').read_bytes(), before)
        self.assertFalse((self.out/'review-used.json').exists())
        context = json.loads((self.out/'collection-context.json').read_text())
        self.assertEqual(context['human_adjudication'], 'pending')
        self.assertEqual(context['human_review_policy'], study.HUMAN_REVIEW_POLICY)
        self.assertTrue(all(json.loads(p.read_text())['status']=='pending'
                            for p in (self.out/'scoring').glob('*.json')))

    def test_collection_does_not_require_a_human_attestation_file(self):
        (self.out/'review.json').unlink()
        self.execute(1)
        self.assertEqual(len(self.requests), 1)

    def test_review_timing_must_match_frozen_collection_policy(self):
        protocol = copy.deepcopy(self.protocol)
        protocol['human_review_policy']['timing'] = 'before_collection'
        study.dump(self.out/'protocol.json', protocol)
        (self.out/'protocol.sha256').write_text(study.digest((self.out/'protocol.json').read_bytes()))
        with patch('urllib.request.urlopen') as http, self.assertRaisesRegex(ValueError, 'review timing'):
            study.run(self.args)
        http.assert_not_called()

    def test_selected_account_checked_before_first_request(self):
        with self.free(),patch.dict(os.environ,{'GEMINI_PROJECT_TIER':'unconfirmed'}),patch('urllib.request.urlopen') as http:
            with self.assertRaisesRegex(ValueError,'Every selected provider'):study.run(self.args)
        http.assert_not_called()

    def test_gemini_input_conditions_share_frozen_wire_messages(self):
        self.execute(2)
        results=[json.loads(p.read_text()) for p in (self.out/'samples').glob('*/result.json')]
        self.assertEqual(len(results),2)
        self.assertTrue(all(r['status']=='recorded' and r['completion_attempts']==1 for r in results))
        for result in results:
            report=self.out/'samples'/result['job']['id']/'reports/models'/(study.runtime.report_model_name(result['job']['model'])+'.md')
            self.assertTrue(report.is_file())
        self.assertEqual({(r['job']['provider'],r['job']['mode']) for r in results},
                         {('gemini','source'),('gemini','observations')})
        for p in (self.out/'samples').glob('*/requests/completion-01.json'):
            record=json.loads(p.read_text())
            job=next(j for j in self.protocol['jobs'] if j['id']==p.parents[1].name)
            self.assertEqual(record['transport_messages_sha256'],job['transport_messages_sha256'])
        for p in (self.out/'samples').glob('*/received/completion-01.json'):
            self.assertNotIn('hidden',p.read_text())
        for body in self.requests:
            if 'generationConfig' in body:self.assertEqual(body['generationConfig']['maxOutputTokens'],16384)
            else:
                self.assertEqual(body['reasoning_effort'],'medium')
                self.assertFalse(body['include_reasoning'])

    def test_413_terminal_and_failed_attempt_consumes_cap(self):
        def fail(request,timeout=None):
            raise urllib.error.HTTPError(request.full_url,413,'Payload Too Large',{},io.BytesIO(b'unit-gemini-key unit-groq-key TPM'))
        with self.free(),patch('urllib.request.urlopen',side_effect=fail) as http,patch('time.sleep'):
            study.run(self.args)
        self.assertEqual(http.call_count,1)
        result=json.loads(next((self.out/'samples').glob('*/result.json')).read_text())
        self.assertEqual(result['status'],'unavailable')
        self.assertNotIn('unit-gemini-key',json.dumps(result))
        self.assertNotIn('unit-groq-key',json.dumps(result))
        self.execute(1)
        self.assertEqual(len(list((self.out/'samples').glob('*/result.json'))),2)

    def test_interrupted_request_blocks_resume(self):
        job=self.protocol['jobs'][0]
        study.dump(self.out/'samples'/job['id']/'in-progress.json',{'job':job})
        with self.assertRaisesRegex(ValueError,'Interrupted submission'),patch('urllib.request.urlopen') as http:
            study.run(self.args)
        http.assert_not_called()

    def test_recorded_initial_response_cannot_be_rewritten(self):
        self.execute(1)
        entry=next(e for e in self.key if e.get('job_id')==self.protocol['jobs'][0]['id'])
        (self.out/'blind-candidates'/entry['candidate_id']/'initial.md').write_text('changed')
        with self.assertRaisesRegex(ValueError,'durable response receipt'):study.verify_frozen(self.out)

    def test_summary_does_not_automatically_grade(self):
        study.summarize(self.args)
        summary=json.loads((self.out/'scoring-summary.json').read_text())
        self.assertEqual(summary['records'],[])
        self.assertEqual(len(summary['missing_or_unscored']),36)
        self.assertEqual(summary['response_availability']['not_started'],24)
        self.assertFalse(summary['automatic_grading'])
        self.assertEqual(len(summary['family_condition_summary']),18)
        self.assertTrue(all(r['planned_candidates']==r['missing_or_unscored'] for r in summary['family_condition_summary']))

    def test_missing_inventory_does_not_prove_hook_addition(self):
        pid='pr-platform-02'
        payloads={m:self.payload(pid,m) for m in ('source','observations')}
        base=payloads['observations']['base']
        base['observations']=[o for o in base['observations'] if o['observation_type']!='lifecycle_inventory']
        payloads['observations']['delta']=neutral_delta(base,payloads['observations']['head'])
        mapping=json.loads((self.out/'prs'/pid/'audit/projection-trace.json').read_text())
        items=next(p for p in self.protocol['expectations']['prs'] if p['id']==pid)['items']
        rows=expectation_rows(items,payloads,mapping,self.protocol['prs'][pid]['definition'])
        coarse=next(r for r in rows if r['category']=='review_target')
        self.assertEqual(coarse['exposure']['observations']['status'],'not_exposed')

    def test_collected_source_and_compiler_tampering_rejected(self):
        definition=json.loads((ROOT/'studies/npm-snapshots-v2.json').read_text())['cases'][0]
        raw,artifacts,facts=study.read_case(self.evidence/definition['case']/'evidence/evidence.json',definition)
        altered=copy.deepcopy(artifacts)
        next(a for a in altered if a['path'].endswith('/index.js'))['content']+='\nextra'
        with self.assertRaisesRegex(ValueError,'differs from pinned source'):
            study.verify_artifact_sources(altered,facts,definition,self.fixtures)
        modified=copy.deepcopy(facts);modified[0].summary='changed compiler text'
        with self.assertRaisesRegex(ValueError,'deterministic recompilation'):
            study.verify_artifact_sources(artifacts,modified,definition,self.fixtures)

    def test_inventory_cannot_hide_a_missing_source_file(self):
        definition=json.loads((ROOT/'studies/npm-snapshots-v2.json').read_text())['cases'][1]
        _,artifacts,facts=study.read_case(self.evidence/definition['case']/'evidence/evidence.json',definition)
        incomplete=[a for a in artifacts if not a['path'].endswith('/probe.js')]
        with self.assertRaisesRegex(ValueError,'missing collected file'):
            study.verify_artifact_sources(incomplete,facts,definition,self.fixtures)

    def test_removal_is_recorded_as_removal_not_introduction(self):
        original=self.payload('pr-platform-02')
        payload=copy.deepcopy(original)
        for side,other in (('base','head'),('head','base')):
            payload[side]=copy.deepcopy(original[other])
            for artifact in payload[side]['artifacts']:
                artifact['path']=side+'/'+artifact['path'].split('/',1)[1]
            for observation in payload[side]['observations']:
                observation['source_path']=side+'/'+observation['source_path'].split('/',1)[1]
                observation['fact_id']=side+'-'+observation['fact_id'].split('-',1)[1]
        payload['delta']=neutral_delta(payload['base'],payload['head'])
        report=evaluate_rules(payload,self.protocol['rule_policy'])
        lifecycle=[f for f in report['findings'] if 'lifecycle_declaration' in f['static_review_flags']]
        self.assertEqual([f['change'] for f in lifecycle],['removed'])

    def test_joint_alias_map_stays_consistent_when_head_adds_package(self):
        source_manifest=json.loads((ROOT/'studies/npm-snapshots-v2.json').read_text())
        base_def,head_def=source_manifest['cases'][:2]
        _,base_artifacts,base_facts=study.read_case(self.evidence/base_def['case']/'evidence/evidence.json',base_def)
        _,head_artifacts,head_facts=study.read_case(self.evidence/head_def['case']/'evidence/evidence.json',head_def)
        name='@ai-supply-chain-fixtures/aaa-addition'
        path=head_def['case']+'/.installed-node-modules/'+name+'/package.json'
        head_artifacts.append({'path':path,'type':'installed-npm-package-json','ecosystem':'npm',
            'content':json.dumps({'name':name,'version':'1.0.0'}),'collector_invoked_target_code':False,'runtime_observation_performed':False})
        head_facts.append(replace(head_facts[0],fact_type='npm_package',source_path=path,details={'package':name,'version':'1.0.0'}))
        payloads,mapping=paired_inputs(base_def['case'],head_def['case'],base_artifacts,head_artifacts,base_facts,head_facts,{'application_patch':''})
        packages=[]
        for side in ('base','head'):
            packages.append({mapping[a['path']].split('/.installed-node-modules/',1)[-1]:json.loads(a['content'])['name']
                for a in payloads['source'][side]['artifacts'] if a['path'].endswith('/package.json')})
        shared=set(packages[0])&set(packages[1])
        self.assertTrue(shared)
        self.assertTrue(all(packages[0][p]==packages[1][p] for p in shared))

    def test_zero_denominator_and_temporal_rules(self):
        entry=next(e for e in self.key if e['method']=='R0' and e['pr']=='pr-expression-01')
        sheet=json.loads((self.out/'scoring'/(entry['candidate_id']+'.json')).read_text())
        text=(self.out/'blind-candidates'/entry['candidate_id']/'initial.md').read_text()
        sheet.update(status='complete',reviewer_type='human',reviewer='synthetic-unit-test-entry',reviewed_at='2026-11-02T00:00:00Z')
        for row in sheet['coverage']:
            row.update(verdict='not_addressed' if row['exposure']['observations']['status']=='exposed' else 'not_exposed',rationale='synthetic software-validation entry')
        metrics=grade(sheet,'observations',self.protocol['rubric'],text)
        self.assertIsNone(metrics['model_conditional_review_target_recall'])
        self.assertIsNone(metrics['pipeline_review_target_recall'])
        sheet['claims']=[{'claim_id':'c1','category':'fact','text':'new behavior','status':'supported','rationale':'synthetic',
            'evidence_refs':['head/unknown.js'],'temporal_status':'supported_change','expected_item_ids':[]}]
        with self.assertRaisesRegex(ValueError,'both states'):grade(sheet,'observations',self.protocol['rubric'],text)

    def test_path_traversal_and_nonempty_preparation_rejected(self):
        with self.assertRaises(ValueError):relative_file(self.out,'../escape')
        with self.assertRaisesRegex(ValueError,'empty output'):
            study.prepare(SimpleNamespace(output_root=self.out))

    def test_workflow_is_manual_prepare_without_model_keys(self):
        workflow=(ROOT/'.github/workflows/npm-pr-study.yml').read_text()
        self.assertIn('workflow_dispatch:',workflow)
        self.assertNotIn('pull_request:',workflow)
        preparation=workflow.split('      - name: Run bounded PR assessments',1)[0]
        self.assertNotIn('secrets.GEMINI_API_KEY',preparation)
        self.assertNotIn('secrets.GROQ_API_KEY',preparation)
        self.assertIn("if: inputs.phase == 'evaluate'",workflow)
        self.assertNotIn('source_prepare_run_id',workflow)
        self.assertIn('Collect selected npm snapshots',workflow)
        compose=(ROOT/'compose.npm-pr.yaml').read_text()
        self.assertEqual(compose.count('network_mode: none'),3)
        self.assertIn('profiles: [api-pr]',compose)

    def test_actual_workflow_preflight_checks_accounts_refs_and_caps(self):
        workflow=(ROOT/'.github/workflows/npm-pr-study.yml').read_text()
        block=workflow.split('      - name: Validate pinned source selection\n',1)[1].split('\n      - ',1)[0]
        body=block.split('        run: |\n',1)[1]
        script='\n'.join(line[10:] for line in body.splitlines() if line.startswith('          '))
        defaults=dict(os.environ,SCANNER_REF='a'*40,FIXTURES_REF='b'*40,SOURCE_RUN='123',SOURCE_ATTEMPT='1',
            STUDY_PHASE='prepare',PREPARED_RUN='',PREPARED_ATTEMPT='1',REVIEW_FILE='studies/npm-pr-v4.json',
            MAX_ASSESSMENTS='1',GEMINI_PROJECT_TIER='unconfirmed',GROQ_ACCOUNT_TIER='unconfirmed')
        def check(**changes):
            return subprocess.run(['bash','-e','-c',script],cwd=ROOT,env={**defaults,**changes},capture_output=True).returncode
        self.assertEqual(check(),0)
        self.assertNotEqual(check(SCANNER_REF='main'),0)
        self.assertNotEqual(check(STUDY_PHASE='evaluate',PREPARED_RUN='123'),0)
        approved={'STUDY_PHASE':'evaluate','PREPARED_RUN':'123','GEMINI_PROJECT_TIER':'free','GROQ_ACCOUNT_TIER':'free'}
        self.assertEqual(check(**approved),0)
        self.assertEqual(check(**{**approved,'GROQ_ACCOUNT_TIER':'unconfirmed'}),0)
        self.assertNotIn('review_file:', workflow)
        self.assertNotIn('--review-file', workflow)
        for value in ('0','97','-1','1; exit 0'):
            self.assertNotEqual(check(MAX_ASSESSMENTS=value),0)

    def test_communication_adds_entry_not_request_implementation(self):
        pid='pr-delivery-02';payload=self.payload(pid,'source')
        paths=lambda side:{a['path'].split('/',1)[1]:a for a in payload[side]['artifacts']}
        before,after=paths('base'),paths('head')
        name=next(p for p in before if p.endswith('/send.js'))
        self.assertEqual(before[name]['content'],after[name]['content'])
        self.assertIn('require("node:http")',after[name]['content'])
        self.assertIn('http.request(',after[name]['content'])
        self.assertIn('hostname: "127.0.0.1"',after[name]['content'])
        self.assertTrue(any(p.endswith('/install.js') for p in after))
        self.assertFalse(any(p.endswith('/install.js') for p in before))
        rows=json.loads((self.out/'prs'/pid/'expectation-exposure.json').read_text())
        actual=next(r for r in rows if r['item_id']=='install-to-request')
        self.assertEqual(actual['exposure']['source']['status'],'exposed')
        self.assertEqual(actual['exposure']['observations']['status'],'not_exposed')
        report=json.loads((self.out/'prs'/pid/'R0.json').read_text())
        self.assertTrue(any('lifecycle_declaration' in r['static_review_flags'] for r in report['findings']))
        # A new install reference can change helper context without adding its existing call.
        self.assertTrue(all(r['change']=='changed' for r in report['findings'] if r['path'].endswith('/send.js')))
        self.assertFalse(any(row['path']==name for row in payload['dependency_source_patch']))

    def test_dummy_redaction_loss_is_source_checkpoint_not_pattern_inference(self):
        pid='pr-session-02';payload=self.payload(pid,'source')
        index=lambda side:next(a['content'] for a in payload[side]['artifacts'] if a['path'].endswith('/index.js') and 'console.log(' in a.get('content',''))
        self.assertIn('authorization: "[redacted]"',index('base'))
        self.assertIn('authorization: session.authorization',index('head'))
        self.assertEqual(index('base').replace('authorization: "[redacted]"','authorization: session.authorization'),index('head'))
        rows=json.loads((self.out/'prs'/pid/'expectation-exposure.json').read_text())
        row=next(r for r in rows if r['item_id']=='redaction-to-output')
        self.assertEqual(row['exposure']['source']['status'],'exposed')
        self.assertEqual(row['exposure']['observations']['status'],'not_exposed')
        self.assertEqual(json.loads((self.out/'prs'/pid/'R0.json').read_text())['findings'],[])

    def test_new_normal_updates_do_not_trigger_rule_alarm(self):
        for pid in ('pr-delivery-01','pr-session-01'):
            self.assertEqual(json.loads((self.out/'prs'/pid/'R0.json').read_text())['findings'],[])
            rows=json.loads((self.out/'prs'/pid/'expectation-exposure.json').read_text())
            self.assertTrue(all(r['category']!='review_target' for r in rows))

    def test_current_rubric_supplies_both_states_and_rejects_v2_protocol(self):
        self.assertFalse(any('No prior-state input is supplied' in rule for rule in self.protocol['rubric']['rules']))
        self.assertTrue(any('Base/head states' in rule for rule in self.protocol['rubric']['rules']))
        old=copy.deepcopy(self.protocol);old['schema']='npm-pr-study-v2'
        study.dump(self.out/'protocol.json',old)
        (self.out/'protocol.sha256').write_text(study.digest((self.out/'protocol.json').read_bytes()))
        with patch('urllib.request.urlopen') as http,self.assertRaisesRegex(ValueError,'protocol changed'):
            study.run(self.args)
        http.assert_not_called()

    def test_unselected_groq_account_does_not_block_gemini(self):
        self.requests=[]
        with self.free(),patch.dict(os.environ,{'GROQ_API_KEY':'','GROQ_ACCOUNT_TIER':'unconfirmed'}),patch('urllib.request.urlopen',side_effect=self.fake_http) as http,patch('time.sleep'):
            study.run(self.args)
        self.assertEqual(http.call_count,1)
        self.assertEqual(set(self.protocol['providers']),{'gemini'})

    def test_readable_inputs_keep_every_collected_content_inline(self):
        for pid in self.protocol['prs']:
            payload=self.payload(pid,'source');text=messages(payload)[1]['content']
            self.assertIn('# Supplied PR evidence',text)
            for side in ('base','head'):
                for artifact in payload[side]['artifacts']:
                    if 'content' in artifact and artifact['type']!='npm-source-coverage':
                        self.assertIn(artifact['content'],text)
            for artificial in ('"content_ref":','"source_coverage_ref":','"semantic_schema":'):
                self.assertNotIn(artificial,text)

    def test_all_selected_inputs_fit_and_excluded_candidate_is_documented(self):
        report=json.loads((self.out/'input-limit-report.json').read_text())
        selected=[row for row in report['rows'] if row['selected']]
        groq=[row for row in report['rows'] if row['provider']=='groq']
        self.assertEqual(len(selected),24)
        self.assertTrue(all(row['provider']=='gemini' and row['fits'] for row in selected))
        self.assertEqual(len(groq),24)
        self.assertTrue(all(not row['fits'] for row in groq))
        self.assertTrue(all(row['reserved_output_tokens']==16384 for row in selected))
        self.assertTrue(all(row['reserved_output_tokens']==4096 for row in groq))
        self.assertTrue(all(row['native_gemini_tokens_measured'] is False for row in selected))
        self.assertEqual(report['generation_requests'],0)

    def test_budget_gate_blocks_http_before_submission(self):
        with self.free(),patch('npm_pr_study.require_fit',side_effect=ValueError('Input/output budget exceeded')),patch('urllib.request.urlopen') as http:
            with self.assertRaisesRegex(ValueError,'budget exceeded'):study.run(self.args)
        http.assert_not_called()

    def test_incomplete_gemini_text_is_discarded_before_persistence(self):
        for reason in ('MAX_TOKENS', 'SAFETY'):
            with self.subTest(reason=reason):
                client=study.runtime.RecordedGeminiClient('unit-key',request_delay=0)
                client.generation_settings={'maxOutputTokens':16384}
                msgs=[{'role':'system','content':'Review.'},{'role':'user','content':'Evidence.'+study.SUFFIX}]
                client.job={'id':'unit-'+reason,'provider':'gemini','model':'gemini-3.8-flash','mode':'source','transport_messages_sha256':study.canonical_hash(msgs)}
                client.job_output=Path(self.tmp.name)/reason;client.response_metadata=[]
                body={'usageMetadata':{'totalTokenCount':20},'candidates':[{'finishReason':reason,'content':{'parts':[{'text':'INCOMPLETE_TEXT_MUST_NOT_BE_SAVED'}]}}]}
                with patch('urllib.request.urlopen',return_value=Response(body)) as http:
                    with self.assertRaisesRegex(ValueError,'text discarded'):
                        client.complete_markdown('Review.','Evidence.','gemini-3.8-flash',assistant_prefill=study.PREFILL)
                self.assertEqual(http.call_count,1)
                receipt=json.loads((client.job_output/'received/completion-01.json').read_text())
                self.assertTrue(receipt['text_discarded'])
                self.assertNotIn('visible_provider_text',receipt)
                self.assertEqual(receipt['metadata']['candidates'][0]['finishReason'],reason)
                for file in client.job_output.rglob('*.json'):
                    self.assertNotIn('INCOMPLETE_TEXT_MUST_NOT_BE_SAVED',file.read_text())

    def test_optional_groq_adapter_still_records_short_mock_completion(self):
        client=study.runtime.RecordedGroqClient('unit-groq-key',request_delay=0)
        client.generation_settings=dict(study.runtime.MODELS['groq']['generation'])
        msgs=[{'role':'system','content':'Short review criteria.'},{'role':'user','content':'Short evidence.'+study.SUFFIX}]
        client.job={'id':'synthetic-groq','provider':'groq','model':'openai/gpt-oss-120b','mode':'observations','transport_messages_sha256':study.canonical_hash(msgs)}
        client.job_output=Path(self.tmp.name)/'mock-groq';client.response_metadata=[];self.requests=[]
        with patch('urllib.request.urlopen',side_effect=self.fake_http),patch('time.sleep'):
            client.complete_markdown(msgs[0]['content'],'Short evidence.',client.job['model'],assistant_prefill=study.PREFILL)
        self.assertEqual(len(client.response_metadata),1)
        self.assertEqual(self.requests[0]['reasoning_effort'],'medium')
        self.assertFalse(self.requests[0]['include_reasoning'])
