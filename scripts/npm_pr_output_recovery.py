"""Explicit output-budget amendment; never edit a previously published artifact."""
from __future__ import annotations
import copy
import json
import re
from datetime import datetime, timezone
from pathlib import Path
import study_runtime as runtime
from npm_pr_budget import require_fit

PARENT_FILE = 'history/output-budget-parent.json'
ALLOWED_CHANGES = {
    'evaluation/scripts/study_runtime.py',
    'evaluation/scripts/npm_pr_study.py',
    'evaluation/scripts/npm_pr_output_recovery.py',
    'evaluation/.github/workflows/npm-pr-study.yml',
}


def validate_amendment(root, protocol):
    amendment = protocol.get('output_budget_amendment')
    if amendment is None:
        return {}
    if amendment.get('schema') != 'npm-pr-output-budget-amendment-v1':
        raise ValueError('Unsupported output-budget amendment')
    raw = (root/PARENT_FILE).read_bytes()
    if runtime.digest(raw) != amendment['parent_protocol_sha256']:
        raise ValueError('Output amendment parent protocol changed')
    parent = json.loads(raw)
    if parent.get('output_budget_amendment'):
        raise ValueError('Nested output amendments are not supported')
    for field in ('manifest','expectations','rubric','rule_policy','prs',
                  'human_review_policy','prompt_version','projection_version',
                  'presentation_version','input_limits'):
        if protocol[field] != parent[field]:
            raise ValueError('Output amendment changed evidence or criteria: '+field)
    if set(protocol['providers']) != {'gemini'} or protocol['providers']['gemini']['generation'] != {'maxOutputTokens':16384}:
        raise ValueError('Unsupported amended generation settings')
    for field in ('model','thinking_settings','reliability'):
        if protocol['providers']['gemini'][field] != parent['providers']['gemini'][field]:
            raise ValueError('Output amendment changed model or reliability')
    for name, sha in parent['frozen_files'].items():
        if name != 'input-limit-report.json' and protocol['frozen_files'].get(name) != sha:
            raise ValueError('Output amendment changed frozen evidence: '+name)
    retained = amendment['retained_result_sha256']
    old_jobs = {j['id']: j for j in parent['jobs']}
    if [j['id'] for j in protocol['jobs']] != list(old_jobs):
        raise ValueError('Output amendment changed job order')
    carried = {}
    for job in protocol['jobs']:
        old = old_jobs[job['id']]
        if {k:v for k,v in job.items() if k!='input_screening'} != {k:v for k,v in old.items() if k!='input_screening'}:
            raise ValueError('Output amendment changed a job or prompt')
        if job['id'] in retained:
            result_path = root/'samples'/job['id']/'result.json'
            if runtime.digest(result_path.read_bytes()) != retained[job['id']]:
                raise ValueError('Carried-forward result changed')
            result = json.loads(result_path.read_text())
            if result['status'] != 'recorded' or result['job'] != old or job != old:
                raise ValueError('Only unchanged complete results may be carried forward')
            carried[job['id']] = parent['providers'][job['provider']]['generation']
    if set(carried) != set(retained):
        raise ValueError('Unknown carried-forward job')
    return carried


def amend_output(args):
    import npm_pr_study as study
    root = args.output_root
    for name in ('parent_run_id','discarded_run_id'):
        if not re.fullmatch(r'[1-9][0-9]*', str(getattr(args,name,None))):
            raise ValueError('Output amendment requires original and discarded run IDs')
    raw = (root/'protocol.json').read_bytes()
    original = json.loads(raw)
    if original.get('output_budget_amendment') or (root/PARENT_FILE).exists():
        raise ValueError('Output budget has already been amended')
    if set(original['providers']) != {'gemini'} or original['providers']['gemini']['generation'] != {'maxOutputTokens':4096}:
        raise ValueError('Recovery expects the original Gemini 4096-token condition')
    snapshot = root.parent/'source-snapshot'
    original_implementation = {}
    for name in original['implementation_sha256']:
        repository, relative = name.split('/',1)
        directory = snapshot/('scanner-source/ai_supply_chain_agent' if repository=='scanner' else 'evaluation')
        original_implementation[name] = runtime.digest((directory/relative).read_bytes())
    parent = study.verify_frozen(root, expected_implementation=original_implementation)
    current = study.implementation_hashes()
    changed = {k for k in set(current)|set(original_implementation) if current.get(k)!=original_implementation.get(k)}
    if not changed <= ALLOWED_CHANGES:
        raise ValueError('Recovery may not alter collectors, prompts, criteria or other implementations: '+str(sorted(changed-ALLOWED_CHANGES)))
    retained = {}
    modes = {}
    for job in parent['jobs']:
        target = root/'samples'/job['id']/'result.json'
        if target.exists():
            result = json.loads(target.read_text())
            if result['status'] != 'recorded':
                raise ValueError('Use the last complete parent, not an artifact containing failed or partial answers')
            retained[job['id']] = runtime.digest(target.read_bytes())
            modes.setdefault(job['pr'],set()).add(job['mode'])
    if any(value != {'source','observations'} for value in modes.values()):
        raise ValueError('Retain complete input pairs to avoid different output caps within one PR')
    revised = copy.deepcopy(parent)
    revised['providers']['gemini']['generation'] = {'maxOutputTokens':16384}
    revised['implementation_sha256'] = current
    revised['created_at'] = datetime.now(timezone.utc).isoformat()
    revised['response_policy'] = 'Only complete responses are retained; incomplete text is discarded. Failure and usage metadata remain separate. No automatic content repair.'
    screens = {}
    for job in revised['jobs']:
        messages = json.loads((root/'prs'/job['pr']/'inputs'/(job['mode']+'.messages.json')).read_text())
        generation = parent['providers']['gemini']['generation'] if job['id'] in retained else {'maxOutputTokens':16384}
        job['input_screening'] = require_fit(messages,'gemini',generation,revised['input_limits'])
        screens[(job['pr'],job['mode'])] = job['input_screening']
    report = json.loads((root/'input-limit-report.json').read_text())
    for row in report['rows']:
        if row['selected']:
            row.update(screens[(row['pr'],row['mode'])])
    report['generation_requests'] = 0
    report['output_budget_amended'] = True
    revised['output_budget_amendment'] = {
        'schema':'npm-pr-output-budget-amendment-v1',
        'parent_protocol_sha256':runtime.digest(raw),
        'parent_run_id':args.parent_run_id,
        'discarded_incomplete_run_id':args.discarded_run_id,
        'reason':'User requested a complete retry after MAX_TOKENS; do not retain incomplete text.',
        'retained_result_sha256':retained,
        'retained_generation':{'maxOutputTokens':4096},
        'remaining_generation':{'maxOutputTokens':16384},
        'comparison_limit':'Retained pairs used 4096; remaining pairs use 16384. Report caps by pair; do not claim a uniform output-budget condition.',
    }
    review = json.loads((root/'review.json').read_text())
    if review['status'] != 'pending' or any(json.loads(p.read_text())['status'] != 'pending' for p in (root/'scoring').glob('*.json')):
        raise ValueError('Recovery requires pending scoring/review')
    # All validation and every expanded input screen precede any mutation or HTTP.
    (root/PARENT_FILE).parent.mkdir(parents=True,exist_ok=True)
    (root/PARENT_FILE).write_bytes(raw)
    revised['frozen_files'][PARENT_FILE] = runtime.digest(raw)
    runtime.dump(root/'input-limit-report.json',report)
    revised['frozen_files']['input-limit-report.json'] = runtime.digest((root/'input-limit-report.json').read_bytes())
    runtime.dump(root/'protocol.json',revised)
    digest = runtime.digest((root/'protocol.json').read_bytes())
    (root/'protocol.sha256').write_text(digest+'\n')
    review['protocol_sha256'] = digest
    runtime.dump(root/'review.json',review)
    study.verify_frozen(root)
    print(json.dumps({'status':'output-budget-amended','retained_answers':len(retained),
                     'remaining_jobs':len(revised['jobs'])-len(retained),'max_request_bound':max(s['request_bound'] for s in screens.values()),
                     'protocol_sha256':digest,'model_requests':0}),flush=True)
