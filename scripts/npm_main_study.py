"""Manifest-driven npm main-study preparation and bounded execution."""
from __future__ import annotations
import argparse
import copy
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
import platform
from pathlib import Path
import random
import shutil
import subprocess
import sys

from ai_supply_chain_agent.ai_advisory import AdvisoryClient
from ai_supply_chain_agent.models import EvidenceFact
from ai_supply_chain_agent.openai_compatible_client import _openai_compatible_messages
import ai_supply_chain_agent
from npm_review_baseline import evaluate, render, payload_from_messages
from npm_main_scoring import verify_sources, exposure, blank_sheet, score_sheet

HERE=Path(__file__).resolve().parent
EVALUATION=HERE.parent
SPEC=importlib.util.spec_from_file_location('npm_development_runtime',HERE/'run-npm-input-study.py')
runtime=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(runtime)
VERSION='npm-main-study-v1'
dump=runtime.dump
digest=runtime.digest
canonical_hash=runtime.messages_hash


def load_manifest(path):
    plan=json.loads(path.read_text())
    if plan.get('schema')!='npm-main-manifest-v1' or plan['providers']!=['gemini','groq'] or plan['modes']!=['source','observations']:
        raise ValueError('Unsupported main-study design')
    if not isinstance(plan['repetitions'],int) or not 1<=plan['repetitions']<=3:
        raise ValueError('Repetition count must be frozen between one and three')
    families={f['id']:f for f in plan['families']}
    groups=[c['case'] for c in plan['cases']]
    if len(groups)!=len(set(groups)) or len(families)!=len(plan['families']) or not groups:
        raise ValueError('Duplicate or empty case/family definitions')
    for c in plan['cases']:
        parts=Path(c['case']).parts
        if len(parts)!=3 or parts[:2]!=('cases','main') or '..' in parts or c['family_id'] not in families:
            raise ValueError('Invalid main-study case path/family')
        for key in ('package_directory','adapter_directory'):
            value=Path(c[key])
            if value.is_absolute() or '..' in value.parts or value.parts[:2]!=('npm','packages'):
                raise ValueError('Invalid package source path')
        f=families[c['family_id']]
        if any(c[k]!=f[k] for k in ('package','adapter','application')):
            raise ValueError('Case identity differs from family')
        if c['package'].endswith('record-core') or c['adapter_version']!='1.0.0':
            raise ValueError('Development family or changed adapter cannot enter main study')
    for key in ('rule_policy','expectations','rubric'):
        p=Path(plan[key])
        if p.is_absolute() or '..' in p.parts:raise ValueError('Invalid study resource path')
    return plan


def implementation_hashes():
    package=Path(ai_supply_chain_agent.__file__).parent
    hashes={'scanner/'+str(p.relative_to(package)):digest(p.read_bytes()) for p in sorted(package.rglob('*.py'))}
    for name in ('npm_main_study.py','npm_main_scoring.py','run-npm-main-study.py','collect-npm-main-study.py',
                 'run-npm-input-study.py','validate-npm-chain.py','validate-research-inputs.py','npm_review_baseline.py'):
        hashes['evaluation/'+name]=digest((HERE/name).read_bytes())
    for name in ('compose.npm-main.yaml','.github/workflows/npm-main-study.yml'):
        hashes['evaluation/'+name]=digest((EVALUATION/name).read_bytes())
    return hashes


def read_case(path, definition):
    raw=path.read_bytes();data=json.loads(raw);artifacts=data['collected_artifacts']
    facts=[EvidenceFact(**f) for f in data['ai_input_facts']]
    group=definition['case']
    if not artifacts or any(not a['path'].startswith(group+'/') for a in artifacts):raise ValueError('Evidence belongs to another case')
    if any(a.get('truncated') or a.get('collector_invoked_target_code',a.get('executed',False)) or a.get('runtime_observation_performed') or 'diagnostic' in a['type'] for a in artifacts):
        raise ValueError('Incomplete evidence or unsupported runtime provenance')
    expected=[definition['application'],definition['adapter'],definition['package']]
    transitive=[f.details for f in facts if f.fact_type=='npm_transitive_dependency' and f.details.get('package')==definition['package']]
    if len(transitive)!=1 or any(transitive[0].get(k)!=v for k,v in {
       'version':definition['version'],'dependency_depth':2,'dependency_path_packages':expected,
       'missing':False,'invalid':False,'extraneous':False}.items()):raise ValueError('Resolved dependency path/version differs from manifest')
    direct=[f.details for f in facts if f.fact_type=='npm_direct_dependency']
    if len(direct)!=1 or direct[0].get('package')!=definition['adapter'] or direct[0].get('version')!=definition['adapter_version']:
        raise ValueError('Resolved direct dependency differs from manifest')
    inventories=[a['source_coverage'] for a in artifacts if a['type']=='npm-source-coverage']
    if len(inventories)!=3 or any(c.get('discovery_complete') is not True or any(c.get(k) for k in (
      'omitted_count','omitted_manifests','truncated_source_count','collection_error','unresolved_entries','unresolved_relative_references')) for c in inventories):
        raise ValueError('Source collection is incomplete; do not change evidence for one model')
    package_path=group+'/.installed-node-modules/'+definition['package']+'/package.json'
    manifest=next(a for a in artifacts if a['path']==package_path)
    scripts=json.loads(manifest['content']).get('scripts',{})
    if {k:v for k,v in scripts.items() if k in ('preinstall','install','postinstall','prepare')}!=definition['lifecycle']:
        raise ValueError('Lifecycle differs from manifest')
    return raw,artifacts,facts


def prepare(args):
    if args.output_root.exists() and any(args.output_root.iterdir()):raise ValueError('Use an empty output directory; never overwrite a frozen study')
    plan=load_manifest(args.manifest)
    ledger=json.loads((EVALUATION/plan['expectations']).read_text());policy=json.loads((EVALUATION/plan['rule_policy']).read_text())
    rubric=json.loads((EVALUATION/plan['rubric']).read_text())
    verify_sources(ledger,EVALUATION,args.fixtures_root)
    definitions={c['case']:c for c in plan['cases']};expected={c['case']:c for c in ledger['cases']}
    found={str(p.relative_to(args.evidence_root).parent.parent) for p in args.evidence_root.rglob('evidence.json')}
    if found!=set(definitions) or set(expected)!=set(definitions):raise ValueError('Corpus/expectations do not exactly match the frozen manifest')
    args.output_root.mkdir(parents=True,exist_ok=True);root=args.output_root
    for group,definition in definitions.items():
        path=args.evidence_root/group/'evidence/evidence.json';read_case(path,definition)
        destination=root/'corpus'/group/'evidence/evidence.json';destination.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(path,destination)
    subprocess.run([sys.executable,str(HERE/'validate-research-inputs.py'),'--evidence-root',str(root/'corpus'),'--output-root',str(root/'prepared')],check=True)
    cases={};R0_candidates=[]
    for group,definition in definitions.items():
        inputs=root/'prepared'/group/'inputs'
        messages={m:json.loads((inputs/f'{m}.messages.json').read_text()) for m in plan['modes']}
        payloads={m:payload_from_messages(v) for m,v in messages.items()}
        mapping=json.loads((inputs/'projection-trace.json').read_text())['model_path_to_audit_path']
        rows=[{**item,'exposure':exposure(definition,expected[group],item,payloads['source'],payloads['observations'],mapping)} for item in expected[group]['items']]
        if any(r['exposure']['source']['status']!='exposed' for r in rows):raise ValueError('A source expectation is outside the collected corpus: '+group)
        report=evaluate(payloads['observations'],policy);report['input_messages_sha256']=canonical_hash(messages['observations'])
        target=root/'offline-assessment'/group;dump(target/'R0.json',report);(target/'R0.md').write_text(render(report)+'\n');dump(target/'expectation-exposure.json',rows)
        raw=(root/'corpus'/group/'evidence/evidence.json').read_bytes()
        cases[group]={'definition':definition,'evidence_sha256':digest(raw),'prompt_hashes':{m:canonical_hash(v) for m,v in messages.items()}}
        R0_candidates.append({'method':'R0','case':group,'family_id':definition['family_id'],'mode':'observations','sample':None,'job_id':None})
    jobs=[];rng=random.Random(plan['order_seed'])
    for sample in range(1,plan['repetitions']+1):
        groups=list(definitions);rng.shuffle(groups)
        for group in groups:
            pairs=[(p,m) for p in plan['providers'] for m in plan['modes']];rng.shuffle(pairs)
            for provider,mode in pairs:
                messages=json.loads((root/'prepared'/group/'inputs'/f'{mode}.messages.json').read_text());wire=_openai_compatible_messages(messages)
                jobs.append({'id':f'sample-{len(jobs)+1:04}','case':group,'family_id':definitions[group]['family_id'],
                    'mode':mode,'provider':provider,'model':runtime.MODELS[provider]['model'],'sample':sample,
                    'messages_sha256':canonical_hash(messages),'transport_messages_sha256':canonical_hash(wire),
                    'input_utf8_bytes':sum(len(m['content'].encode()) for m in wire),'input_token_count':None,
                    'evidence_sha256':cases[group]['evidence_sha256']})
    candidates=R0_candidates+[{'method':'LLM','case':j['case'],'family_id':j['family_id'],'mode':j['mode'],'sample':j['sample'],'job_id':j['id'],'provider':j['provider'],'model':j['model']} for j in jobs]
    random.Random(plan['order_seed']+1).shuffle(candidates)
    key=[]
    for index,c in enumerate(candidates,1):
        candidate_id=f'candidate-{index:04}';entry={'candidate_id':candidate_id,**c};key.append(entry)
        if c['method']=='R0':
            text=(root/'offline-assessment'/c['case']/'R0.md').read_text();folder=root/'blind-candidates'/candidate_id;folder.mkdir(parents=True);(folder/'initial.md').write_text(text)
        else:text=None
        rows=json.loads((root/'offline-assessment'/c['case']/'expectation-exposure.json').read_text())
        sheet=blank_sheet(candidate_id,c['case'],rows,digest(text.encode()) if text is not None else None)
        messages=json.loads((root/'prepared'/c['case']/'inputs'/f"{c['mode']}.messages.json").read_text());payload=payload_from_messages(messages)
        sheet['valid_evidence_refs']=[a['path'] for a in payload['artifacts']]+[o['fact_id'] for o in payload.get('observations',[])]+['artifact provenance']
        dump(root/'scoring'/f'{candidate_id}.json',sheet)
    dump(root/'candidate-key.json',key)
    providers={p:{**copy.deepcopy(runtime.MODELS[p]),'reliability':{'timeout':300,'max_retries':5,'retry_backoff':20,'request_delay':60},
                  'account_tier_attestation':runtime.account_attestation(args,p)} for p in plan['providers']}
    protocol={'schema':VERSION,'created_at':datetime.now(timezone.utc).isoformat(),'study_id':plan['study_id'],
      'runtime':{'python':platform.python_version(),'node':subprocess.check_output(['node','--version'],text=True).strip(),
                 'npm':subprocess.check_output(['npm','--version'],text=True).strip()},
      'analysis_phase':'pre-execution','analysis_unit':'case family; repetitions and variants are dependent',
      'human_adjudication':'pending','manifest_sha256':digest(args.manifest.read_bytes()),
      'manifest':plan,'expectations':ledger,'rubric':rubric,'rule_policy':policy,
      'providers':providers,'cases':cases,'jobs':jobs,'candidate_key_sha256':digest((root/'candidate-key.json').read_bytes()),
      'implementation_sha256':implementation_hashes(),
      'offline_comparison_sha256':{str(p.relative_to(root)):digest(p.read_bytes()) for p in sorted((root/'offline-assessment').rglob('*')) if p.is_file()},
      'prompt_version':'npm-review-v1','projection_version':'npm-observations-v1','citation_validation_version':'npm-visible-literals-v2',
      'primary_response':'initial; repairs and final outputs are secondary',
      'order':'seeded case shuffle per repetition, seeded four-condition shuffle within each case',
      'request_budget':{'initial_jobs':len(jobs),'default_max_assessments':1,'repairs_and_transport_retries_additional':True},
      'limitations':['Synthetic controlled cases; not malware detection.','No runtime observation.','Limited families and two model paths.','Token counts and Free-tier fit unverified.','Human review pending.']}
    dump(root/'protocol.json',protocol);sha=digest((root/'protocol.json').read_bytes());(root/'protocol.sha256').write_text(sha+'\n')
    dump(root/'review.json',{'schema':'npm-study-review-v1','status':'pending','reviewer':None,'reviewer_type':None,'reviewed_at':None,
      'protocol_sha256':sha,'rubric_checked':False,'expectations_checked_against_source':False,'policy_and_case_selection_checked':False})
    dump(root/'progress.json',{'status':'prepared','generation_requests':0,'jobs':[]})
    dump(root/'preparation-summary.json',{'status':'prepared-pending-human-review','families':len(plan['families']),'states':len(cases),
      'repetitions':plan['repetitions'],'initial_jobs':len(jobs),'R0_candidates':len(cases),'scoring_sheets':len(key),
      'expectation_items':sum(len(c['items']) for c in ledger['cases']),'model_requests':0})
    print(json.dumps(json.loads((root/'preparation-summary.json').read_text())),flush=True)


def verify_frozen(root):
    data=(root/'protocol.json').read_bytes();protocol=json.loads(data)
    if digest(data)!=(root/'protocol.sha256').read_text().strip() or protocol['schema']!=VERSION:raise ValueError('Frozen protocol changed or unsupported')
    if implementation_hashes()!=protocol['implementation_sha256']:raise ValueError('Study implementation changed; use the saved snapshot')
    if digest((root/'candidate-key.json').read_bytes())!=protocol['candidate_key_sha256']:raise ValueError('Candidate mapping changed')
    for path,sha in protocol['offline_comparison_sha256'].items():
        if digest((root/path).read_bytes())!=sha:raise ValueError('Frozen offline comparison changed')
    for job in protocol['jobs']:
        definition=protocol['cases'][job['case']]['definition'];raw,artifacts,facts=read_case(root/'corpus'/job['case']/'evidence/evidence.json',definition)
        if digest(raw)!=job['evidence_sha256']:raise ValueError('Frozen evidence changed')
        messages=AdvisoryClient('http://unused.invalid').build_messages(artifacts,job['case'],facts=facts,input_mode=job['mode'])
        prepared=json.loads((root/'prepared'/job['case']/'inputs'/f"{job['mode']}.messages.json").read_text())
        if canonical_hash(messages)!=job['messages_sha256'] or canonical_hash(prepared)!=job['messages_sha256'] or canonical_hash(_openai_compatible_messages(messages))!=job['transport_messages_sha256']:
            raise ValueError('Frozen input changed')
        target=root/'samples'/job['id']/job['case']
        if (target/'in-progress.json').exists() and not (target/'result.json').exists():raise ValueError('Interrupted request found; inspect it before resuming')
    return protocol


def verify_review(path,root):
    review=json.loads(path.read_text())
    if review.get('schema')!='npm-study-review-v1' or review.get('status')!='approved' or review.get('reviewer_type')!='human' or not isinstance(review.get('reviewer'),str) or not review['reviewer'].strip() or not review.get('reviewed_at'):
        raise ValueError('Human review of criteria, sources and case selection is pending')
    if review.get('protocol_sha256')!=(root/'protocol.sha256').read_text().strip() or any(review.get(k) is not True for k in ('rubric_checked','expectations_checked_against_source','policy_and_case_selection_checked')):
        raise ValueError('Human review is for another protocol or incomplete')
    datetime.fromisoformat(review['reviewed_at'].replace('Z','+00:00'))
    return review


def run(args,client_factory=None):
    root=args.output_root;protocol=verify_frozen(root)
    review=verify_review(args.review_file or root/'review.json',root)
    if not 1<=args.max_assessments<=len(protocol['jobs']):raise ValueError('Initial assessment cap is outside the frozen job count')
    keys={};accounts={};clients={};factories={'gemini':runtime.RecordedGeminiClient,'groq':runtime.RecordedGroqClient}
    if client_factory:factories.update(client_factory)
    for provider,config in protocol['providers'].items():
        if provider not in runtime.MODELS or config['model']!=runtime.MODELS[provider]['model'] or config['generation']!=runtime.MODELS[provider]['generation']:
            raise ValueError('Unsupported model or generation setting')
        key_name='GEMINI_API_KEY' if provider=='gemini' else 'GROQ_API_KEY';keys[provider]=os.environ.get(key_name,'')
        variable='GEMINI_PROJECT_TIER' if provider=='gemini' else 'GROQ_ACCOUNT_TIER'
        accounts[provider]={'tier':os.environ.get(variable,'unconfirmed'),'source':f'Execution operator attestation: {variable}',
                            'recorded_at':datetime.now(timezone.utc).isoformat()}
        if not keys[provider] or accounts[provider]['tier']!='free':
            raise ValueError('Each selected provider requires its API key and confirmed Free account before any request')
    for provider,config in protocol['providers'].items():
        client=factories[provider](keys[provider],**config['reliability']);client.generation_settings=dict(config['generation']);clients[provider]=client
    candidate_key={c['job_id']:c for c in json.loads((root/'candidate-key.json').read_text()) if c['method']=='LLM'}
    dump(root/'review-used.json',review);dump(root/'accounts-used.json',accounts);performed=0
    for job in protocol['jobs']:
        target=root/'samples'/job['id']/job['case'];result=target/'result.json'
        if result.exists():
            saved=json.loads(result.read_text())
            if saved['job']!=job or saved['status'] not in ('recorded','unavailable'):raise ValueError('Saved result belongs to another condition')
            if saved['status']=='recorded':
                trace_path=target/'reports/models'/(runtime.report_model_name(job['model'])+'.assessment.json')
                trace=json.loads(trace_path.read_text())
                if trace['attempts'][0]['messages_sha256']!=job['messages_sha256']:raise ValueError('Saved response input changed')
                cid=candidate_key[job['id']]['candidate_id'];text=(root/'blind-candidates'/cid/'initial.md').read_bytes()
                sheet=json.loads((root/'scoring'/f'{cid}.json').read_text())
                if digest(text)!=sheet['candidate_sha256'] or text.decode()!=trace['attempts'][0].get('candidate_markdown','')+'\n':
                    raise ValueError('Saved candidate changed; never silently regenerate it')
            continue
        if performed>=args.max_assessments:break
        definition=protocol['cases'][job['case']]['definition'];raw,artifacts,facts=read_case(root/'corpus'/job['case']/'evidence/evidence.json',definition)
        client=clients[job['provider']];client.job,client.job_output,client.response_metadata=job,target,[]
        dump(target/'in-progress.json',{'job':job,'started_at':datetime.now(timezone.utc).isoformat()})
        (target/'evidence').mkdir(parents=True,exist_ok=True);(target/'evidence/evidence.json').write_bytes(raw)
        report=target/'reports/models'/runtime.report_model_name(job['model']);report.parent.mkdir(parents=True,exist_ok=True)
        try:
            client.assess(artifacts,job['model'],facts=facts,input_mode=job['mode'])
            trace=client.assessment_traces[job['case']]
            if trace['attempts'][0]['messages_sha256']!=job['messages_sha256'] or trace.get('citation_validation_version')!=protocol['citation_validation_version']:
                raise ValueError('Actual assessment differs from frozen input')
            if trace['outcome']=='empty_response':raise ValueError('Empty output is unavailable')
        except Exception as error:
            trace=client.assessment_traces.get(job['case'],{})
            value={'status':'unavailable','job':job,'error_type':type(error).__name__,'error':runtime.redact_error(error,keys.values())}
        else:
            value={'status':'recorded','job':job,'outcome':trace['outcome'],'fallback_used':trace['fallback_used']}
            Path(str(report)+'.md').write_text(trace['final_markdown']+'\n')
            (target/'reports/report.md').write_text(trace['final_markdown']+'\n')
            candidate_id=candidate_key[job['id']]['candidate_id'];folder=root/'blind-candidates'/candidate_id;folder.mkdir(parents=True,exist_ok=True)
            for attempt in trace['attempts']:(folder/f"{attempt['kind']}.md").write_text(attempt.get('candidate_markdown','')+'\n')
            sheet_path=root/'scoring'/f'{candidate_id}.json';sheet=json.loads(sheet_path.read_text())
            sheet['candidate_sha256']=digest((folder/'initial.md').read_bytes());dump(sheet_path,sheet)
        value.update(completion_attempts=trace.get('completion_attempts',0),transport_attempts=trace.get('transport_attempts',0))
        dump(Path(str(report)+'.assessment.json'),json.loads(runtime.redact_error(json.dumps(trace),keys.values())))
        dump(result,value);(target/'in-progress.json').unlink();performed+=1
    results=[json.loads(p.read_text()) for p in sorted((root/'samples').rglob('result.json'))]
    dump(root/'progress.json',{'status':'complete' if len(results)==len(protocol['jobs']) and all(r['status']=='recorded' for r in results) else 'partial',
      'jobs':results,'generation_requests':sum(r['transport_attempts'] for r in results),'completion_attempts':sum(r['completion_attempts'] for r in results),'human_adjudication':'pending'})


def summarize(args):
    root=args.output_root;protocol=verify_frozen(root);rubric=protocol['rubric'];key=json.loads((root/'candidate-key.json').read_text());records=[];missing=[]
    for entry in key:
        path=root/'scoring'/f"{entry['candidate_id']}.json";sheet=json.loads(path.read_text());text=root/'blind-candidates'/entry['candidate_id']/'initial.md'
        if not text.exists() or sheet['status']!='complete':missing.append(entry['candidate_id']);continue
        rows=json.loads((root/'offline-assessment'/entry['case']/'expectation-exposure.json').read_text())
        if sheet['candidate_id']!=entry['candidate_id'] or sheet['case']!=entry['case'] or [(r['item_id'],r['category'],r['exposure']) for r in sheet['coverage']]!=[(r['item_id'],r['category'],r['exposure']) for r in rows]:
            raise ValueError('Scoring denominator or exposure changed')
        payload=payload_from_messages(json.loads((root/'prepared'/entry['case']/'inputs'/f"{entry['mode']}.messages.json").read_text()))
        allowed=[a['path'] for a in payload['artifacts']]+[o['fact_id'] for o in payload.get('observations',[])]+['artifact provenance']
        if sheet['valid_evidence_refs']!=allowed:raise ValueError('Scoring evidence scope changed')
        metrics=score_sheet(sheet,entry['mode'],rubric,text.read_text())
        records.append({**entry,**metrics})
    # Descriptive summaries retain family grouping and missing-response counts.
    indexed={r['candidate_id']:r for r in records};groups={}
    for entry in key:
        group=(entry['family_id'],entry['method'],entry.get('provider','shared'),entry['mode'])
        groups.setdefault(group,[]).append(entry)
    family_summaries=[]
    for group,entries in sorted(groups.items()):
        rated=[indexed[c['candidate_id']] for c in entries if c['candidate_id'] in indexed]
        counts={k:sum(r['concern_counts'][k] for r in rated) for k in ('supported','unsupported','unresolved')}
        denominator=counts['supported']+counts['unsupported']
        family_summaries.append({'family_id':group[0],'method':group[1],'provider':group[2],'mode':group[3],
            'planned_candidates':len(entries),'scored_candidates':len(rated),'concern_counts':counts,
            'descriptive_precision':counts['supported']/denominator if denominator else None,
            'interpretation':'Dependent variants/repetitions; descriptive counts only, not independent samples.'})
    statuses=[json.loads(p.read_text())['status'] for p in (root/'samples').rglob('result.json')]
    output={'schema':'npm-scoring-summary-v1','status':'complete' if not missing else 'partial',
       'family_condition_summary':family_summaries,
       'response_availability':{'recorded':statuses.count('recorded'),'unavailable':statuses.count('unavailable'),'not_started':len(protocol['jobs'])-len(statuses)},
       'scored_candidates':len(records),'planned_candidates':len(key),'missing_or_unscored':missing,'records':records,
       'automatic_grading':False,'analysis_unit':'family; R0 is not duplicated per repetition/model',
       'claim':'Human-scored static review only; no malware detection or statistical superiority claim.'}
    dump(root/'scoring-summary.json',output);print(json.dumps({'scored':len(records),'pending':len(missing),'automatic_grading':False}))


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('action',choices=['prepare','run','summarize'])
    parser.add_argument('--manifest',type=Path,default=EVALUATION/'studies/npm-main-v1.json')
    parser.add_argument('--evidence-root',type=Path,default=Path('/evidence'));parser.add_argument('--fixtures-root',type=Path,default=Path('/fixtures'))
    parser.add_argument('--output-root',type=Path,default=Path('/results'));parser.add_argument('--attestation',type=Path)
    parser.add_argument('--review-file',type=Path);parser.add_argument('--max-assessments',type=int,default=1)
    args=parser.parse_args();{'prepare':prepare,'run':run,'summarize':summarize}[args.action](args)
