"""Create a local v4 research checkpoint; no submission, API call or target execution.

Usage: python3 scripts/export_npm_pr_checkpoint.py REPOSITORY OUTPUT.zip
This named checkpoint has fixed acquisition/analysis scope. Future completed
cohorts need a new explicit inventory, not silent replacement of this archive.
"""
import collections
import hashlib
import json
from pathlib import Path
import re
import sys
import zipfile

RUN = '43370676125'
ANALYSIS = 'npm-pr-v4-completion-analysis-20261113'
DIAGNOSTICS = ['43378606568', '43397507136']
PREFIX = 'npm-pr-checkpoint-' + RUN
SECRET_PATTERNS = [
    rb'AIza[0-9A-Za-z_-]{35}', rb'gh[pousr]_[A-Za-z0-9]{30,}',
    rb'github_pat_[A-Za-z0-9_]{30,}', rb'gsk_[A-Za-z0-9]{30,}',
    rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
    rb'(?im)^\s*(?:[^\r\n]*:)?_authToken\s*=\s*(?!\$)[A-Za-z0-9_-]{20,}\s*$',
]


def inspect_file(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError('Only regular files may be exported: ' + str(path))
    if '.git' in path.parts or path.name in {'.env', '.netrc', 'credentials', 'id_rsa', 'id_ed25519'}:
        raise ValueError('Private configuration is not exportable: ' + str(path))
    if path.name.startswith('.env.') and path.name != '.env.example':
        raise ValueError('Private environment file is not exportable: ' + str(path))
    data = path.read_bytes()
    if any(re.search(pattern, data) for pattern in SECRET_PATTERNS):
        raise ValueError('Credential-pattern check requires review: ' + str(path))
    return data


def build(repo, output):
    repo, output = Path(repo).resolve(), Path(output).resolve()
    if output.exists():
        raise ValueError('Refusing to overwrite checkpoint archive')
    files = {}
    sources = {}

    def add_file(path, dest):
        if dest in files:
            raise ValueError('Duplicate archive member: ' + dest)
        files[dest] = inspect_file(path)
        sources[str(path.relative_to(repo))] = hashlib.sha256(files[dest]).hexdigest()

    def add_tree(relative, dest):
        path = repo / relative
        if not path.is_dir():
            raise ValueError('Required input directory missing: ' + relative)
        for child in sorted(path.rglob('*')):
            if child.is_symlink():
                raise ValueError('Symlink in research inputs: ' + str(child))
            if child.is_file():
                add_file(child, dest + '/' + child.relative_to(path).as_posix())

    artifact = 'data/acquisition-' + RUN
    analysis = 'data/completion-analysis'
    add_tree('results/npm-pr-v4-actions-' + RUN, artifact)
    add_tree('results/' + ANALYSIS, analysis)
    add_tree('results/npm-pr-v4-interim-scoring-20261112', 'data/original-interim-analysis')
    for run in DIAGNOSTICS:
        add_tree('results/gemini-availability-' + run, 'data/diagnostics/' + run)
    for run, job in [('42817567041', 'job-0001'), ('42931438813', 'job-0002')]:
        base = 'results/npm-pr-v4-actions-' + run + '/npm-pr-study'
        add_tree(base + '/samples/' + job, 'data/earlier-failure-metadata/' + run + '/' + job)
        for name in ['protocol.json', 'protocol.sha256']:
            add_file(repo / base / name, 'data/earlier-failure-metadata/' + run + '/' + name)
    add_file(repo / 'results/npm-pr-v4-failure-metadata-42963100464.json', 'data/earlier-failure-metadata/42963100464.json')
    for name in ['README.md', 'EVALUATION_EXPECTATIONS.md', 'RESEARCH_EVOLUTION.md', 'AGENTS.md']:
        add_file(repo / name, 'documentation/' + name)
    for name in ['export_npm_pr_checkpoint.py', 'verify_npm_pr_checkpoint.py']:
        add_file(repo / 'scripts' / name, name)
    add_file(repo / 'tests/checkpoint/test_checkpoint.py', 'tests/test_checkpoint.py')
    study = repo / ('results/npm-pr-v4-actions-' + RUN) / 'npm-pr-study'
    protocol = json.loads((study / 'protocol.json').read_text())
    counts = collections.Counter(json.loads(p.read_text())['status'] for p in (study / 'samples').glob('*/result.json'))
    counts['unstarted'] = len(protocol['jobs']) - sum(counts.values())
    readme = '''# npm PR research checkpoint

This is a local, partial research-data checkpoint, not the final project report,
university submission or public release. It preserves eleven complete Gemini
answers, one unavailable and twelve unstarted conditions, twelve fixed-rule
outputs, original provisional analysis and the later contextual claim recheck.
All 36 formal scoring sheets remain pending. Missing responses have no score.

## Start here

1. Verify the extracted directory with `python3 verify_npm_pr_checkpoint.py .`.
   Python's standard library is sufficient; no installation, API key or network
   is needed. The verifier does not import or execute any fixture/application.
2. Read `data/completion-analysis/evidence-recheck-20261113/REVIEW.md` for the
   latest provisional results and discussion. Earlier ANALYSIS.md and judgment
   files are retained unchanged and contain earlier counts/status statements.
3. Read `documentation/EVALUATION_EXPECTATIONS.md` for current design, limits,
   literature and assessment alignment. Paths to ignored results in those
   historical repository documents are mapped to this archive below.
4. Inspect `data/completion-analysis/CASE_RESULTS.md`, exact candidate answers,
   evidence and original pending sheets. Revised claim judgments live in the
   separate evidence-recheck directory, not in the formal scoring sheets.

## Reproduce the revised analysis offline

From this extracted directory, choose a NEW output directory outside the archive:

```sh
python3 data/completion-analysis/evidence-recheck-20261113/build_recheck.py data/completion-analysis ../reproduced-recheck
```

Compare its `summary.json`, `review.json`, `claims.rechecked.json` and `REVIEW.md`
with the saved evidence-recheck files. The script checks and applies explicit
recorded judgments; it does not independently establish their correctness.
No model request or target execution is required. Input hash/provenance files can
refer to the original workstation and are retained verbatim for historical audit;
the root CHECKPOINT.json inventory is relative and portable.

## Included material and boundaries

- `data/acquisition-43370676125/`: frozen inputs/protocol, completed receipts,
  pending sheets, failed acquisition metadata/history, collection artifacts,
  three source snapshots and the amended evaluation implementation. Hidden source
  files are retained. The 183 frozen inputs and 37 implementation files are checked
  against protocol digests. Scanner implementation uses source-snapshot;
  evaluation implementation uses source-revision, as specified by the protocol.
- `data/completion-analysis/`: 23 candidates, original 130-claim proposals and
  65 coverage rows, exposure audit, and separate 18-claim evidence recheck.
- `data/original-interim-analysis/`: the earlier seventeen-candidate analysis.
- `data/diagnostics/`: the two separate one-request availability checks. Neither
  is a study response or an independent repetition of a study condition.
- `data/earlier-failure-metadata/`: initial failures for jobs 0001/0002 and the
  discarded-output metadata for 42963100464. The truncated response body is
  intentionally absent. These are historical records, not complete older runs.
- `documentation/`: report-planning documents at checkpoint construction time.

The acquisition's protocol and code snapshots govern reproduction; historical
README/AGENTS text in frozen snapshots is not the latest execution instruction.
The first pair retained a 4096 output cap; later conditions use 16384. Acquisition
retries are linked failures, not extra statistical repetitions. Additional older
studies outside v4 are not included; their archive tags remain separate.

This package verifies integrity and reproduces saved analysis, not stochastic
model outputs or future API availability. Rerunning collection/generation is a
separate Docker/Actions activity with account requirements. Do not install or
execute included fixture packages to inspect the results.

No credentials are intentionally included. Export rejects private configuration,
symlinks and recognized credential patterns; this check is not a proof that every
possible sensitive string is absent. Source and recorded evidence are not
redacted or translated. This local archive has not been uploaded or submitted.
It contains provisional research material and must be refreshed after acquisition
or adjudication changes before being used for the final assessment.
'''
    files['README.md'] = readme.encode()
    manifest = {'schema': 'npm-pr-local-checkpoint-v1', 'source_run_id': int(RUN),
                'status': 'partial_not_submitted', 'artifact': artifact, 'analysis': analysis,
                'protocol_sha256': hashlib.sha256((study / 'protocol.json').read_bytes()).hexdigest(),
                'acquisition_counts': dict(counts), 'source_file_sha256': sources,
                'credential_pattern_check': 'passed_known_patterns_not_exhaustive',
                'files': {n: hashlib.sha256(v).hexdigest() for n, v in sorted(files.items())}}
    files['CHECKPOINT.json'] = (json.dumps(manifest, indent=2) + '\n').encode()
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, 'x', compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(PREFIX + '/' + name, date_time=(2026, 11, 13, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    for name, expected in sources.items():
        if hashlib.sha256((repo / name).read_bytes()).hexdigest() != expected:
            raise ValueError('Source changed during export: ' + name)
    return {'archive': str(output), 'files': len(files), 'bytes': output.stat().st_size,
            'sha256': hashlib.sha256(output.read_bytes()).hexdigest(),
            'acquisition_counts': dict(counts), 'published': False}


if __name__ == '__main__':
    print(json.dumps(build(*sys.argv[1:3]), indent=2))
