"""Verify an extracted research checkpoint without APIs or target-code execution."""
import collections
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def checked_path(root, relative):
    name = PurePosixPath(relative)
    if name.is_absolute() or '..' in name.parts or '\\' in relative:
        raise ValueError('Unsafe inventory path')
    path = root.joinpath(*name.parts)
    if not path.resolve().is_relative_to(root.resolve()) or path.is_symlink():
        raise ValueError('Inventory path escapes checkpoint')
    return path


def require(condition, description):
    if not condition:
        raise ValueError(description)


def verify(root):
    root = Path(root)
    manifest = json.loads((root / 'CHECKPOINT.json').read_text())
    inventory = manifest['files']
    actual = {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    require(actual == set(inventory) | {'CHECKPOINT.json'}, 'File inventory differs')
    for name, expected in inventory.items():
        require(digest(checked_path(root, name)) == expected, 'File checksum mismatch: ' + name)
    artifact = checked_path(root, manifest['artifact'])
    study = artifact / 'npm-pr-study'
    protocol = json.loads((study / 'protocol.json').read_text())
    require(digest(study / 'protocol.json') == manifest['protocol_sha256'], 'Protocol mismatch')
    require((study / 'protocol.sha256').read_text().strip() == manifest['protocol_sha256'], 'Protocol hash record mismatch')
    for name, expected in protocol['frozen_files'].items():
        require(digest(checked_path(study, name)) == expected, 'Frozen input mismatch: ' + name)
    for name, expected in protocol['implementation_sha256'].items():
        path = (artifact / 'source-snapshot/scanner-source/ai_supply_chain_agent' / name.removeprefix('scanner/')) if name.startswith('scanner/') else artifact / 'source-revision' / name
        require(digest(path) == expected, 'Frozen implementation mismatch: ' + name)
    jobs = {j['id']: j for j in protocol['jobs']}
    results = {p.parent.name: json.loads(p.read_text()) for p in (study / 'samples').glob('*/result.json')}
    require(set(results) <= set(jobs), 'Unexpected study condition')
    key = json.loads((study / 'candidate-key.json').read_text())
    candidates = {c['job_id']: c for c in key if c['method'] == 'LLM'}
    counts = collections.Counter(r['status'] for r in results.values())
    counts['unstarted'] = len(jobs) - len(results)
    require(dict(counts) == manifest['acquisition_counts'], 'Acquisition counts mismatch')
    for job, result in results.items():
        if result['status'] != 'recorded':
            continue
        receipt = json.loads((study / 'samples' / job / 'received/completion-01.json').read_text())
        stops = receipt['metadata']['candidates']
        require(bool(stops) and all(c['finishReason'] == 'STOP' for c in stops), 'Incomplete retained answer: ' + job)
        answer = study / 'blind-candidates' / candidates[job]['candidate_id'] / 'initial.md'
        require(digest(answer) == result['candidate_sha256'], 'Answer checksum mismatch: ' + job)
        require(answer.read_text() == receipt['visible_provider_text'] + '\n', 'Receipt/answer mismatch: ' + job)
    sheets = [json.loads(p.read_text()) for p in (study / 'scoring').glob('*.json')]
    require(len(sheets) == 36 and all(s['status'] == 'pending' and s['reviewer'] is None for s in sheets), 'Formal scoring state changed')
    analysis = root / manifest['analysis']
    analysis_manifest = json.loads((analysis / 'manifest.json').read_text())
    for c in analysis_manifest['selected_candidates']:
        d = analysis / 'candidates' / c['candidate_id']
        require(digest(d / 'answer.md') == c['answer_sha256'], 'Analysis answer mismatch')
        require(digest(d / 'score-sheet.json') == c['score_sheet_sha256'], 'Analysis sheet mismatch')
    review = analysis / 'evidence-recheck-20261113'
    claims = json.loads((review / 'claims.rechecked.json').read_text())
    summary = json.loads((review / 'summary.json').read_text())
    require(dict(collections.Counter(c['status'] for c in claims)) == summary['revised_provisional_claim_counts'], 'Rechecked counts mismatch')
    return {'files_verified': len(inventory), 'frozen_files_verified': len(protocol['frozen_files']),
            'implementation_files_verified': len(protocol['implementation_sha256']),
            'acquisition_counts': dict(counts), 'formal_pending_sheets': len(sheets),
            'analysis_candidates': len(analysis_manifest['selected_candidates']),
            'claim_counts': summary['revised_provisional_claim_counts'], 'network_requests': 0,
            'target_code_executed': False, 'status': 'verified'}


if __name__ == '__main__':
    print(json.dumps(verify(Path(sys.argv[1])), indent=2))
