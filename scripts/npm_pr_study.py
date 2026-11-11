"""Prepare, run and human-score a new frozen paired npm PR development study."""
from __future__ import annotations
import argparse
import copy
from datetime import datetime, timezone
import json
import os
import platform
from pathlib import Path
import random
import re
import subprocess

import ai_supply_chain_agent
from ai_supply_chain_agent.evidence_diff import build_evidence_diff, render_evidence_diff_markdown
from ai_supply_chain_agent.fact_extractor import extract_facts
from ai_supply_chain_agent.context_enricher import enrich_context_facts
from study_evidence import read_case
import study_runtime as runtime
from study_scoring import verify_sources, blank_sheet
from npm_pr_inputs import (SUFFIX, PREFILL, application_patch, paired_inputs, messages,
                           evidence_refs, evaluate_rules, render_rules, relative_file)
from npm_pr_scoring import expectation_rows, grade
from npm_pr_render import FORMAT
from npm_pr_budget import LIMITS, screen, require_fit

ROOT = Path(__file__).resolve().parents[1]
VERSION = 'npm-pr-study-v4'
HUMAN_REVIEW_POLICY = {'timing': 'after_collection_before_final_analysis', 'criteria_frozen_before_generation': True, 'pre_execution_human_attestation_required': False, 'human_scoring_required_for_final_metrics': True}
digest = runtime.digest
dump = runtime.dump
canonical_hash = runtime.messages_hash


def implementation_hashes():
    package = Path(ai_supply_chain_agent.__file__).parent
    files = {f'scanner/{p.relative_to(package)}': digest(p.read_bytes()) for p in sorted(package.rglob('*.py'))}
    for name in ('npm_pr_study.py', 'npm_pr_inputs.py', 'npm_pr_scoring.py', 'run-npm-pr-study.py',
                 'study_runtime.py', 'study_evidence.py', 'study_scoring.py', 'collect-npm-pr.py', 'npm_registry.py',
                 'npm_pr_render.py', 'npm_pr_budget.py', 'npm_pr_output_recovery.py'):
        files['evaluation/scripts/' + name] = digest((ROOT/'scripts'/name).read_bytes())
    for name in ('compose.npm-pr.yaml', '.github/workflows/npm-pr-study.yml', 'requirements.pr.txt'):
        files['evaluation/' + name] = digest((ROOT/name).read_bytes())
    return files


def manifest(path):
    plan = json.loads(path.read_text())
    if plan.get('schema') != VERSION or plan.get('providers') not in (['gemini'], ['gemini', 'groq']) or plan.get('modes') != ['source', 'observations']:
        raise ValueError('Unsupported PR study manifest')
    if plan.get('human_review_policy') != HUMAN_REVIEW_POLICY:
        raise ValueError('Freeze post-collection human review before generation')
    if plan.get('input_limits') != LIMITS:
        raise ValueError('Input limits must match the frozen screening policy')
    if type(plan.get('repetitions')) is not int or not 1 <= plan['repetitions'] <= 3:
        raise ValueError('Freeze one to three repetitions')
    ids = [p['id'] for p in plan['prs']]
    if not ids or len(ids) != len(set(ids)) or any(not re.fullmatch(r'pr-[a-z0-9-]+', x) for x in ids):
        raise ValueError('PR identifiers must be unique neutral directory identifiers')
    for key in ('source_manifest', 'expectations', 'rubric', 'rule_policy'):
        relative_file(ROOT, plan[key])
    for p in plan['prs']:
        for side in ('base', 'head'):
            relative_file(ROOT, p[side + '_case'])
    if plan['application_files'] != ['package.json', 'index.js', '.npmrc']:
        raise ValueError('Application patch scope must be explicitly frozen')
    return plan


def verify_artifact_sources(artifacts, facts, definition, fixtures):
    """Link supplied audit artifacts to pinned source, without executing packages."""
    case=definition['case'];prefix=case+'/'
    paths={a['path'] for a in artifacts}
    if len(paths)!=len(artifacts):
        raise ValueError('Duplicate collected artifact paths')
    roots={definition['application']:(relative_file(ROOT,case),prefix),
           definition['package']:(relative_file(fixtures,definition['package_directory']),prefix+'.installed-node-modules/'+definition['package']+'/'),
           definition['adapter']:(relative_file(fixtures,definition['adapter_directory']),prefix+'.installed-node-modules/'+definition['adapter']+'/')}
    for artifact in artifacts:
        if artifact['type']!='npm-source-coverage':
            continue
        coverage=artifact['source_coverage']
        if coverage['package'] not in roots:
            raise ValueError('Unexpected source inventory')
        directory,target_prefix=roots[coverage['package']]
        expected={str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file() and p.suffix in ('.js','.cjs','.mjs')}
        selected=coverage['selected_files']
        if set(selected)!=expected or len(selected)!=len(set(selected)) or coverage['selected_count']!=len(selected):
            raise ValueError('Source inventory differs from the pinned package tree')
        if any(target_prefix+name not in paths for name in selected):
            raise ValueError('Source inventory refers to a missing collected file')
    for artifact in artifacts:
        relative=artifact['path'][len(prefix):]
        source=None
        if relative in ('index.js','package.json'):
            source=relative_file(ROOT,case+'/'+relative)
        for package_key,directory_key in (('package','package_directory'),('adapter','adapter_directory')):
            installed='.installed-node-modules/'+definition[package_key]+'/'
            if relative.startswith(installed):
                source=relative_file(fixtures,definition[directory_key]+'/'+relative[len(installed):])
        if source is not None:
            content=artifact.get('content','')
            expected=source.read_text()
            equal=json.loads(content)==json.loads(expected) if source.suffix=='.json' else content==expected
            if not equal:
                raise ValueError('Collected artifact differs from pinned source: '+artifact['path'])
    compiled=enrich_context_facts(artifacts,extract_facts(artifacts))
    if [f.to_dict() for f in compiled] != [f.to_dict() for f in facts]:
        raise ValueError('Collected compiler facts differ from deterministic recompilation')


def prepare(args):
    out = args.output_root
    if out.exists() and any(out.iterdir()):
        raise ValueError('Preparation requires an empty output directory')
    plan = manifest(args.manifest)
    source_manifest = json.loads(relative_file(ROOT, plan['source_manifest']).read_text())
    definitions = {c['case']: c for c in source_manifest['cases']}
    ledger = json.loads(relative_file(ROOT, plan['expectations']).read_text())
    verify_sources(ledger, ROOT, args.fixtures_root)
    rubric = json.loads(relative_file(ROOT, plan['rubric']).read_text())
    policy = json.loads(relative_file(ROOT, plan['rule_policy']).read_text())
    expected = {c['id']: c for c in ledger['prs']}
    if set(expected) != {p['id'] for p in plan['prs']}:
        raise ValueError('PR selection differs from the source-derived expectation ledger')
    out.mkdir(parents=True, exist_ok=True)
    frozen, pr_records, candidates, jobs = {}, {}, [], []
    def freeze(path, value=None, text=None):
        if value is not None:
            dump(path, value)
        elif text is not None:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        frozen[str(path.relative_to(out))] = digest(path.read_bytes())
    for definition in plan['prs']:
        pid = definition['id']
        records = []
        for side in ('base', 'head'):
            case = definition[side + '_case']
            if case not in definitions:
                raise ValueError('Unknown base/head snapshot')
            raw, artifacts, facts = read_case(relative_file(args.evidence_root, case + '/evidence/evidence.json'), definitions[case])
            verify_artifact_sources(artifacts,facts,definitions[case],args.fixtures_root)
            copied = out/'prs'/pid/'audit'/side/'evidence.json'
            copied.parent.mkdir(parents=True, exist_ok=True)
            copied.write_bytes(raw)
            freeze(copied)
            records.append((raw, artifacts, facts))
        pr = application_patch(ROOT, definition['base_case'], definition['head_case'], plan['application_files'])
        inputs, mapping = paired_inputs(definition['base_case'], definition['head_case'],
            records[0][1], records[1][1], records[0][2], records[1][2], pr)
        audit_diff = build_evidence_diff(json.loads(records[0][0]), json.loads(records[1][0]))
        freeze(out/'prs'/pid/'audit/evidence-diff.json', audit_diff)
        freeze(out/'prs'/pid/'audit/evidence-diff-report.md', text=render_evidence_diff_markdown(audit_diff))
        freeze(out/'prs'/pid/'audit/projection-trace.json', mapping)
        rows = expectation_rows(expected[pid]['items'], inputs, mapping, definition)
        freeze(out/'prs'/pid/'expectation-exposure.json', rows)
        for mode, payload in inputs.items():
            encoded = json.dumps(payload, ensure_ascii=False)
            if any(x in encoded for x in ('@ai-supply-chain-fixtures/', 'npm-main-', 'expected_statement', 'draft_not_human')):
                raise ValueError('Research labels leaked into PR model input')
            freeze(out/'prs'/pid/'inputs'/(mode + '.payload.json'), payload)
            freeze(out/'prs'/pid/'inputs'/(mode + '.messages.json'), messages(payload))
            freeze(out/'prs'/pid/'inputs'/(mode + '.evidence.md'), text=messages(payload)[1]['content'][:-len(SUFFIX)])
        report = evaluate_rules(inputs['observations'], policy)
        report['input_messages_sha256'] = canonical_hash(messages(inputs['observations']))
        freeze(out/'prs'/pid/'R0.json', report)
        freeze(out/'prs'/pid/'R0.md', text=render_rules(report))
        pr_records[pid] = {'definition': definition, 'application_snapshot_hashes': {k: v for k, v in pr.items() if k.endswith('_sha256')}}
        candidates.append({'method': 'R0', 'pr': pid, 'family_id': definition['family_id'], 'mode': 'observations', 'job_id': None})
    screening=[]
    for definition in plan['prs']:
        for mode in plan['modes']:
            msgs=json.loads((out/'prs'/definition['id']/'inputs'/(mode+'.messages.json')).read_text())
            for provider in ('gemini','groq'):
                checked=screen(msgs,provider,runtime.MODELS[provider]['generation'],plan['input_limits'])
                if provider in plan['providers'] and not checked['fits']:
                    raise ValueError('Selected provider input budget failed: '+provider+'/'+definition['id']+'/'+mode)
                screening.append({'pr':definition['id'],'mode':mode,'selected':provider in plan['providers'],
                    'messages_sha256':canonical_hash(msgs),**checked})
    freeze(out/'input-limit-report.json',{'schema':'npm-pr-input-limits-v1','limits':plan['input_limits'],
        'selected_providers':plan['providers'],'generation_requests':0,'rows':screening})
    visible = sum(row['category'] == 'review_target' and row['exposure']['observations']['status'] == 'exposed'
                  for p in plan['prs'] for row in json.loads((out/'prs'/p['id']/'expectation-exposure.json').read_text()))
    if not visible:
        raise ValueError('PR comparison has zero visible review checkpoints; revise before generation')
    rng = random.Random(plan['order_seed'])
    for repetition in range(1, plan['repetitions'] + 1):
        prs = list(plan['prs']); rng.shuffle(prs)
        for definition in prs:
            pairs = [(p, m) for p in plan['providers'] for m in plan['modes']]; rng.shuffle(pairs)
            for provider, mode in pairs:
                pid = definition['id']
                msgs = json.loads((out/'prs'/pid/'inputs'/(mode + '.messages.json')).read_text())
                job = {'id': f'job-{len(jobs)+1:04}', 'pr': pid, 'case': pid, 'family_id': definition['family_id'],
                    'provider': provider, 'model': runtime.MODELS[provider]['model'], 'mode': mode,
                    'repetition': repetition, 'messages_sha256': canonical_hash(msgs),
                    'transport_messages_sha256': canonical_hash(msgs),
                    'input_utf8_bytes': sum(len(m['content'].encode()) for m in msgs),
                    'input_token_count': None, 'input_screening':require_fit(msgs,provider,runtime.MODELS[provider]['generation'],plan['input_limits'])}
                jobs.append(job)
                candidates.append({'method': 'LLM', **{k: job[k] for k in ('pr','family_id','provider','mode','repetition')}, 'job_id': job['id']})
    random.Random(plan['order_seed']+1).shuffle(candidates)
    key = []
    for i, entry in enumerate(candidates, 1):
        cid = f'candidate-{i:04}'; entry = {'candidate_id': cid, **entry}; key.append(entry)
        pid = entry['pr']; text = None
        if entry['method'] == 'R0':
            text = (out/'prs'/pid/'R0.md').read_text()
            freeze(out/'blind-candidates'/cid/'initial.md', text=text)
        rows = json.loads((out/'prs'/pid/'expectation-exposure.json').read_text())
        sheet = blank_sheet(cid, pid, rows, digest(text.encode()) if text else None)
        payload = json.loads((out/'prs'/pid/'inputs'/(entry['mode'] + '.payload.json')).read_text())
        sheet['valid_evidence_refs'] = evidence_refs(payload)
        dump(out/'scoring'/(cid + '.json'), sheet)
    freeze(out/'candidate-key.json', key)
    protocol = {'schema': VERSION, 'created_at': datetime.now(timezone.utc).isoformat(),
        'runtime':{'python':platform.python_version(),
                   'node':subprocess.check_output(['node','--version'],text=True).strip(),
                   'npm':subprocess.check_output(['npm','--version'],text=True).strip()},
        'manifest': plan, 'expectations': ledger, 'rubric': rubric, 'rule_policy': policy,
        'implementation_sha256': implementation_hashes(), 'frozen_files': frozen,
        'providers': {p: {**copy.deepcopy(runtime.MODELS[p]), 'reliability': {'timeout':300,'max_retries':5,'retry_backoff':20,'request_delay':60}} for p in plan['providers']},
        'prs': pr_records, 'jobs': jobs, 'human_adjudication': 'pending',
        'human_review_policy': copy.deepcopy(HUMAN_REVIEW_POLICY),
        'prompt_version': 'npm-pr-review-v1', 'projection_version': 'npm-observations-v1',
        'presentation_version':FORMAT,'input_limits':plan['input_limits'],
        'response_policy': 'Retain only complete provider responses; discard incomplete text and keep failure metadata. No automatic citation repair or deterministic replacement.',
        'analysis_unit': 'PR transition grouped by code family; repetitions are dependent',
        'limitations': plan['limitations']}
    dump(out/'protocol.json', protocol)
    sha = digest((out/'protocol.json').read_bytes()); (out/'protocol.sha256').write_text(sha+'\n')
    dump(out/'review.json', {'schema':'npm-study-final-review-v1','status':'pending',
        'protocol_sha256':sha,'timing':HUMAN_REVIEW_POLICY['timing']})
    dump(out/'progress.json', {'status':'prepared','generation_requests':0,'jobs':[]})
    summary = {'schema':VERSION,'status':'prepared-for-collection','prs':len(plan['prs']),
        'families':len({p['family_id'] for p in plan['prs']}),'initial_jobs':len(jobs),'R0_candidates':len(pr_records),
        'scoring_sheets':len(key),'visible_review_checkpoints':visible,'model_requests':0,'final_main_corpus':False}
    dump(out/'preparation-summary.json', summary)
    print(json.dumps(summary), flush=True)


def verify_frozen(root, *, expected_implementation=None):
    raw = (root/'protocol.json').read_bytes(); protocol = json.loads(raw)
    if digest(raw) != (root/'protocol.sha256').read_text().strip() or protocol['schema'] != VERSION:
        raise ValueError('Frozen PR protocol changed')
    if (protocol.get('human_review_policy') != HUMAN_REVIEW_POLICY
            or protocol['manifest'].get('human_review_policy') != HUMAN_REVIEW_POLICY):
        raise ValueError('Frozen human review timing differs from the collection protocol')
    if protocol['implementation_sha256'] != (implementation_hashes() if expected_implementation is None else expected_implementation):
        raise ValueError('Implementation changed; use the saved snapshot or a new cohort')
    for name, sha in protocol['frozen_files'].items():
        if digest(relative_file(root, name).read_bytes()) != sha:
            raise ValueError('Frozen PR input/candidate changed: '+name)
    from npm_pr_output_recovery import validate_amendment
    carried = validate_amendment(root, protocol)
    for job in protocol['jobs']:
        msgs = json.loads((root/'prs'/job['pr']/'inputs'/(job['mode']+'.messages.json')).read_text())
        if canonical_hash(msgs) != job['messages_sha256'] or canonical_hash(msgs) != job['transport_messages_sha256']:
            raise ValueError('Prepared messages differ from the protocol')
        generation = carried.get(job['id'], protocol['providers'][job['provider']]['generation'])
        checked=require_fit(msgs,job['provider'],generation,protocol['input_limits'])
        if checked != job['input_screening']:
            raise ValueError('Input screening differs from the frozen job')
        target = root/'samples'/job['id']
        if (target/'in-progress.json').exists() and not (target/'result.json').exists():
            raise ValueError('Interrupted submission requires inspection; do not automatically resend')
        if (target/'result.json').exists():
            result=json.loads((target/'result.json').read_text())
            if result.get('job')!=job or result.get('status') not in ('recorded','unavailable'):
                raise ValueError('Saved result differs from the frozen job')
            if result['status']=='recorded':
                entries=json.loads((root/'candidate-key.json').read_text())
                entry=next(e for e in entries if e.get('job_id')==job['id'])
                candidate=(root/'blind-candidates'/entry['candidate_id']/'initial.md').read_bytes()
                receipt=json.loads((target/'received/completion-01.json').read_text())
                request=json.loads((target/'requests/completion-01.json').read_text())
                if request['generation'] != generation or request['transport_messages_sha256'] != job['transport_messages_sha256']:
                    raise ValueError('Saved request settings differ from the recorded condition')
                if digest(candidate)!=result['candidate_sha256'] or candidate.decode()!=receipt['visible_provider_text']+'\n':
                    raise ValueError('Initial candidate differs from its durable response receipt')
    return protocol


def run(args, client_factories=None):
    root = args.output_root; protocol = verify_frozen(root)
    if type(args.max_assessments) is not int or not 1 <= args.max_assessments <= len(protocol['jobs']):
        raise ValueError('Initial-attempt cap is outside the planned jobs')
    factories = client_factories or {'gemini':runtime.RecordedGeminiClient,'groq':runtime.RecordedGroqClient}
    keys, accounts = {}, {}
    protected_keys=[os.environ.get(name,'') for name in ('GEMINI_API_KEY','GROQ_API_KEY')]
    for provider in protocol['providers']:
        variable, tier = ('GEMINI_API_KEY','GEMINI_PROJECT_TIER') if provider=='gemini' else ('GROQ_API_KEY','GROQ_ACCOUNT_TIER')
        keys[provider] = os.environ.get(variable, '')
        accounts[provider] = os.environ.get(tier, 'unconfirmed')
        if not keys[provider] or accounts[provider] != 'free':
            raise ValueError('Every selected provider needs its key and Free confirmation before any request')
    clients = {}
    for provider, config in protocol['providers'].items():
        if config['model'] != runtime.MODELS[provider]['model'] or config['generation'] != runtime.MODELS[provider]['generation']:
            raise ValueError('Unsupported frozen provider settings')
        clients[provider] = factories[provider](keys[provider], **config['reliability'])
        clients[provider].generation_settings = dict(config['generation'])
    entries = {e['job_id']: e for e in json.loads((root/'candidate-key.json').read_text()) if e['method']=='LLM'}
    dump(root/'collection-context.json', {
        'protocol_sha256':digest((root/'protocol.json').read_bytes()),
        'human_review_policy':protocol['human_review_policy'],
        'human_adjudication':'pending'})
    dump(root/'accounts-used.json', accounts)
    performed = 0
    for job in protocol['jobs']:
        target = root/'samples'/job['id']; result_path = target/'result.json'
        if result_path.exists():
            result = json.loads(result_path.read_text())
            if result['job'] != job or result['status'] not in ('recorded','unavailable'):
                raise ValueError('Saved result differs from frozen job')
            if result['status']=='recorded':
                cid=entries[job['id']]['candidate_id']
                if digest((root/'blind-candidates'/cid/'initial.md').read_bytes()) != result['candidate_sha256']:
                    raise ValueError('Saved initial answer changed')
            continue
        if performed >= args.max_assessments:
            break
        client = clients[job['provider']]
        client.job, client.job_output, client.response_metadata = job, target, []
        dump(target/'in-progress.json', {'job':job,'started_at':datetime.now(timezone.utc).isoformat()})
        msgs = json.loads((root/'prs'/job['pr']/'inputs'/(job['mode']+'.messages.json')).read_text())
        before = client._transport_attempts
        value = {'job':job, 'completion_attempts':1, 'generation_config':dict(client.generation_settings)}
        try:
            client.complete_markdown(msgs[0]['content'], msgs[1]['content'][:-len(SUFFIX)], job['model'], assistant_prefill=PREFILL)
            receipt = json.loads((target/'received/completion-01.json').read_text())
            candidate = receipt['visible_provider_text']
            if not candidate.strip():
                raise ValueError('Empty initial output is unavailable')
        except Exception as error:
            value.update(status='unavailable', error_type=type(error).__name__, error=runtime.redact_error(error, protected_keys))
        else:
            cid = entries[job['id']]['candidate_id']
            text = candidate+'\n'; path = root/'blind-candidates'/cid/'initial.md'
            path.parent.mkdir(parents=True, exist_ok=True); path.write_text(text)
            report=target/'reports/models'/(runtime.report_model_name(job['model'])+'.md')
            report.parent.mkdir(parents=True,exist_ok=True);report.write_text(text)
            (target/'reports/report.md').write_text(text)
            sheet_path = root/'scoring'/(cid+'.json'); sheet = json.loads(sheet_path.read_text())
            sheet['candidate_sha256'] = digest(text.encode()); dump(sheet_path, sheet)
            allowed = set(sheet['valid_evidence_refs'])
            citations = re.findall(r'\[((?:base/|head/|base-fact-|head-fact-|pr/)[^\]\n]+)\]', candidate)
            value.update(status='recorded', candidate_sha256=sheet['candidate_sha256'],
                         citation_warnings=[c for c in citations if c not in allowed], fallback_used=False)
        value['transport_attempts'] = client._transport_attempts - before
        dump(result_path, value); (target/'in-progress.json').unlink(); performed += 1
    results = [json.loads(p.read_text()) for p in sorted((root/'samples').glob('*/result.json'))]
    dump(root/'progress.json', {'status':'complete' if len(results)==len(protocol['jobs']) and all(r['status']=='recorded' for r in results) else 'partial',
        'jobs':results,'generation_requests':sum(r['transport_attempts'] for r in results),
        'completion_attempts':sum(r['completion_attempts'] for r in results),'human_adjudication':'pending'})


def summarize(args):
    root=args.output_root; protocol=verify_frozen(root); records=[]; missing=[]
    for entry in json.loads((root/'candidate-key.json').read_text()):
        cid=entry['candidate_id']; sheet=json.loads((root/'scoring'/(cid+'.json')).read_text())
        path=root/'blind-candidates'/cid/'initial.md'
        if not path.exists() or sheet['status']!='complete':
            missing.append(cid); continue
        rows=json.loads((root/'prs'/entry['pr']/'expectation-exposure.json').read_text())
        expected=[(r['item_id'],r['category'],r['exposure']) for r in rows]
        if sheet['case']!=entry['pr'] or sheet['candidate_id']!=cid or [(r['item_id'],r['category'],r['exposure']) for r in sheet['coverage']]!=expected:
            raise ValueError('Scoring denominator or candidate identity changed')
        payload=json.loads((root/'prs'/entry['pr']/'inputs'/(entry['mode']+'.payload.json')).read_text())
        if sheet['valid_evidence_refs']!=evidence_refs(payload):
            raise ValueError('Scoring evidence scope changed')
        records.append({**entry,**grade(sheet,entry['mode'],protocol['rubric'],path.read_text())})
    results=[json.loads(p.read_text()) for p in (root/'samples').glob('*/result.json')]
    counts={s:sum(r['status']==s for r in results) for s in ('recorded','unavailable')}
    groups={};indexed={r['candidate_id']:r for r in records}
    for entry in json.loads((root/'candidate-key.json').read_text()):
        key=(entry['family_id'],entry['method'],entry.get('provider','shared'),entry['mode'])
        groups.setdefault(key,[]).append(entry)
    family_summary=[]
    for group,entries in sorted(groups.items()):
        values=[indexed[e['candidate_id']] for e in entries if e['candidate_id'] in indexed]
        concern_counts={k:sum(v['concern_counts'][k] for v in values) for k in ('supported','unsupported','unresolved')}
        denominator=concern_counts['supported']+concern_counts['unsupported']
        family_summary.append({'family_id':group[0],'method':group[1],'provider':group[2],'mode':group[3],
            'planned_candidates':len(entries),'scored_candidates':len(values),
            'missing_or_unscored':len(entries)-len(values),'concern_counts':concern_counts,
            'descriptive_precision':concern_counts['supported']/denominator if denominator else None,
            'temporal_errors':sum(v['temporal_errors'] for v in values),
            'interpretation':'Dependent transitions/repetitions; descriptive counts only.'})
    dump(root/'scoring-summary.json', {'schema':'npm-pr-scoring-summary-v1','status':'partial' if missing else 'complete',
        'records':records,'missing_or_unscored':missing,'response_availability':{**counts,'not_started':len(protocol['jobs'])-len(results)},
        'family_condition_summary':family_summary,
        'automatic_grading':False,'analysis_unit':'PR transition grouped by family; no independent repetition claim'})
    print(json.dumps({'scored':len(records),'pending':len(missing),'automatic_grading':False}))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['prepare','run','summarize','amend-output'])
    parser.add_argument('--manifest',type=Path,default=ROOT/'studies/npm-pr-v4.json')
    parser.add_argument('--evidence-root',type=Path,default=Path('/evidence'))
    parser.add_argument('--fixtures-root',type=Path,default=Path('/fixtures'))
    parser.add_argument('--output-root',type=Path,default=Path('/results'))
    parser.add_argument('--max-assessments',type=int,default=1)
    parser.add_argument('--parent-run-id')
    parser.add_argument('--discarded-run-id')
    args=parser.parse_args()
    from npm_pr_output_recovery import amend_output
    {'prepare':prepare,'run':run,'summarize':summarize,'amend-output':amend_output}[args.action](args)
