"""Archive one failed acquisition and reuse the unchanged frozen PR runner."""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inventory(root):
    return {str(p.relative_to(root)): sha(p) for p in sorted(root.rglob('*')) if p.is_file()}


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n')


def history_path(root, parent_run, job_id):
    if not re.fullmatch(r'[1-9][0-9]*', parent_run) or not re.fullmatch(r'job-[0-9]{4}', job_id):
        raise ValueError('Explicit numeric parent run and job ID required')
    return root/'history/acquisition-recovery'/parent_run/job_id


def prepare(root, parent_run, job_id):
    import npm_pr_study as study
    history = history_path(root, parent_run, job_id)
    if history.exists():
        raise ValueError('Recovery already prepared; inspect instead of resending')
    protocol = study.verify_frozen(root)
    jobs = protocol['jobs']
    if job_id not in {j['id'] for j in jobs}:
        raise ValueError('Unknown frozen job')
    target = root/'samples'/job_id
    result = read(target/'result.json')
    if result['status'] != 'unavailable':
        raise ValueError('Only unavailable acquisitions may be recovered')
    if (target/'in-progress.json').exists() or list(target.glob('received/*.json')):
        raise ValueError('Interrupted or received response requires separate inspection')
    entries = read(root/'candidate-key.json')
    entry = next(e for e in entries if e.get('job_id') == job_id)
    candidate_rel = 'blind-candidates/'+entry['candidate_id']+'/initial.md'
    if (root/candidate_rel).exists():
        raise ValueError('Existing candidate must never be resubmitted')
    unfinished = [j for j in jobs if not (root/'samples'/j['id']/'result.json').exists()
                  or read(root/'samples'/j['id']/'result.json')['status'] != 'recorded']
    if unfinished[0]['id'] != job_id:
        raise ValueError('Recover the earliest unresolved condition first')
    sheet_rel = 'scoring/'+entry['candidate_id']+'.json'
    sheet = read(root/sheet_rel)
    if sheet['status'] != 'pending' or sheet.get('claims'):
        raise ValueError('Do not mutate an evaluated condition')
    before = inventory(root)
    allowed = {'progress.json','accounts-used.json','collection-context.json',candidate_rel,sheet_rel}
    retained = {p:h for p,h in before.items() if not p.startswith('samples/'+job_id+'/') and p not in allowed}
    manifest = {
        'schema':'npm-pr-acquisition-recovery-v1', 'created_at':datetime.now(timezone.utc).isoformat(),
        'parent_run_id':parent_run, 'job_id':job_id, 'protocol_sha256':sha(root/'protocol.json'),
        'helper_sha256':sha(Path(__file__)), 'failed_sample_sha256':inventory(target),
        'retained_file_sha256':retained, 'candidate_path':candidate_rel, 'scoring_path':sheet_rel,
        'prior_score_sheet':sheet, 'prior_progress':read(root/'progress.json'),
        'reason':'Explicit recovery after user-reported quota relief; retain successful answers and failure history.',
        'max_assessments':1, 'settings_changed':False,
    }
    history.mkdir(parents=True)
    write(history/'recovery.json', manifest)
    # Move the complete failed sample, not just its result; parent Actions artifact is immutable.
    shutil.move(str(target), str(history/'failed-sample'))
    if (root/'progress.json').exists():
        shutil.move(str(root/'progress.json'), str(history/'prior-progress.json'))
    study.verify_frozen(root)
    return manifest


def verify(root, parent_run, job_id):
    import npm_pr_study as study
    history = history_path(root, parent_run, job_id)
    m = read(history/'recovery.json')
    if m['parent_run_id'] != parent_run or m['job_id'] != job_id:
        raise ValueError('Recovery linkage changed')
    if sha(root/'protocol.json') != m['protocol_sha256']:
        raise ValueError('Recovery changed the protocol')
    if inventory(history/'failed-sample') != m['failed_sample_sha256']:
        raise ValueError('Failed acquisition history changed')
    for path, expected in m['retained_file_sha256'].items():
        if sha(root/path) != expected:
            raise ValueError('Retained file changed: '+path)
    protocol = study.verify_frozen(root)
    sheet = read(root/m['scoring_path'])
    prior = m['prior_score_sheet']
    if {k:v for k,v in sheet.items() if k!='candidate_sha256'} != {k:v for k,v in prior.items() if k!='candidate_sha256'}:
        raise ValueError('Recovery changed scoring criteria or judgments')
    result = read(root/'samples'/job_id/'result.json')
    for job in protocol['jobs']:
        path = root/'samples'/job['id']/'result.json'
        if job['id'] != job_id and path.exists() and str(path.relative_to(root)) not in m['retained_file_sha256']:
            raise ValueError('Recovery submitted an unrequested condition')
    failed = list((root/'history/acquisition-recovery').glob('*/*/failed-sample/result.json'))
    active = [read(p) for p in (root/'samples').glob('*/result.json')]
    audit = {
        'schema':'npm-pr-acquisition-recovery-audit-v1', 'parent_run_id':parent_run,'job_id':job_id,
        'protocol_sha256':m['protocol_sha256'],'recovered_status':result['status'],
        'retained_files_verified':len(m['retained_file_sha256']),
        'recorded':sum(r['status']=='recorded' for r in active),
        'unavailable':sum(r['status']=='unavailable' for r in active),
        'unstarted':len(protocol['jobs'])-len(active),
        'current_result_transport_attempts':sum(r['transport_attempts'] for r in active),
        'archived_failed_transport_attempts':sum(read(p)['transport_attempts'] for p in failed),
        'note':'Acquisition attempts are not independent repetitions. Older separately saved failures remain separate records.',
    }
    write(history/'verification.json',audit)
    return audit


def main():
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=('prepare','verify'))
    p.add_argument('--output-root',type=Path,default=Path('/results'))
    p.add_argument('--parent-run-id',required=True)
    p.add_argument('--job-id',required=True)
    a=p.parse_args()
    result={'prepare':prepare,'verify':verify}[a.action](a.output_root,a.parent_run_id,a.job_id)
    print(json.dumps({k:v for k,v in result.items() if k in ('schema','parent_run_id','job_id','recorded','unavailable','unstarted','recovered_status')},indent=2))


if __name__=='__main__':
    main()
