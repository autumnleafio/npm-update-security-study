#!/usr/bin/env python3
"""Bind a frozen roster to exact source-only requests and private scoring evidence.

Offline preparation only: no API, detector, target execution or semantic scoring.
Historical candidate bundles and count receipts are never promoted or rewritten.
"""
import argparse
from collections import Counter
import json
from pathlib import Path

import npm_review_inputs as inputs
import npm_review_openai as artifacts
import npm_review_openai_transport as transport
import npm_review_readiness as readiness
import run_guarddog_pair as baseline

PURPOSE = 'selected_study_binding_not_execution_protocol'
COUNT_FILES = {'contract.json', 'environment.json', 'started.json', 'result.json', 'count-response.json'}
PENDING = ['final_checkpoint_elements_citations_and_method_scope',
           'saved_output_scoring_and_adjudication_overlay_integration',
           'timed_development_scoring_capacity_validation',
           'live_collection_adapter_and_runner_validation',
           'output_allowance_and_recovery_policy_freeze',
           'full_execution_protocol_freeze']
IMPLEMENTATIONS = ('npm_review_study_binding.py', 'npm_review_inputs.py', 'npm_review_openai.py',
                   'npm_review_openai_transport.py', 'npm_review_readiness.py', 'run_guarddog_pair.py')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def path_in(root, relative, *, directory=False):
    """Reject traversal and symlink ancestors, including links within the root."""
    require(isinstance(relative, str) and relative and '\\' not in relative, 'Invalid artifact path')
    rel = Path(relative)
    require(not rel.is_absolute() and all(p not in ('.', '..') for p in relative.split('/')),
            'Artifact path must be repository-relative without traversal')
    path = root
    for part in rel.parts:
        path = path / part
        require(not path.is_symlink(), 'Symlink artifact path rejected')
    require(path.is_dir() if directory else path.is_file(), 'Required artifact is absent: ' + relative)
    return path


def sha(path):
    return artifacts.digest(path.read_bytes())


def implementation_hashes():
    return {name: sha(Path(__file__).parent / name) for name in IMPLEMENTATIONS}


def pinned(root, relative, expected=None):
    path = path_in(root, relative)
    require(expected is None or sha(path) == expected, 'Artifact identity differs: ' + relative)
    return artifacts.load(path)


def validate_selection(selection):
    require(selection.get('schema_version') == 1 and selection.get('selection_frozen') is True,
            'A frozen selection is required')
    require(selection.get('sampling_seed') == readiness.SEED, 'Selection seed changed')
    rows = selection['cases']
    require(isinstance(rows, list) and rows, 'Empty selection')
    for field in ('candidate_id', 'package', 'group_id', 'selection_key'):
        values = [c.get(field) for c in rows]
        require(all(isinstance(v, str) and v for v in values) and len(set(values)) == len(values),
                'Missing or duplicate case identity: ' + field)
    for row in rows:
        require(row.get('selected') is True and row.get('decision') == 'eligible'
                and not readiness.blockers(row), 'Unresolved selected case')
    counts = Counter(c['stratum'] for c in rows)
    require(selection['counts'] == dict(G=counts[readiness.STRATA[0]], C=counts[readiness.STRATA[1]],
                                        R=counts[readiness.STRATA[2]], N=len(rows)), 'Selection counts differ')
    require(set(selection['source_inputs']) == {c['candidate_id'] for c in rows}, 'Input roster differs')
    return sorted(rows, key=lambda c: c['selection_key'])


def verify_count(bundle, bundle_hash, count_dir, request, current_limits):
    require({p.name for p in count_dir.iterdir()} == COUNT_FILES
            and all(p.is_file() and not p.is_symlink() for p in count_dir.iterdir()), 'Unexpected count receipt')
    c, started, result, env = (artifacts.load(count_dir / n) for n in
                              ('contract.json', 'started.json', 'result.json', 'environment.json'))
    token = artifacts.load(bundle / 'token-request.json')
    bm = artifacts.load(bundle / 'manifest.json')
    request_digest = artifacts.digest(artifacts.canonical(token))
    require(c.get('purpose') == 'candidate_native_input_preflight'
            and c.get('bundle_sha256') == bundle_hash
            and c.get('request_sha256') == request_digest
            and c.get('generation_request_sha256') == sha(bundle / 'request.json')
            and c.get('case_alias') == bm['aliases']['case']
            and c.get('model') == request['model']
            and c.get('output_reserve') == request['max_output_tokens']
            and c.get('endpoint') == '/v1/responses/input_tokens'
            and c.get('generation_requests') == 0, 'Count/input contract mismatch')
    require(started.get('contract_sha256') == artifacts.digest(artifacts.canonical(c))
            and started.get('request_sha256') == request_digest
            and started.get('endpoint') == c['endpoint']
            and isinstance(started.get('request_id'), str) and started['request_id']
            and result.get('request_id') == started['request_id'], 'Count attempt identity mismatch')
    require(result.get('status') == 'complete' and result.get('http_status') == 200
            and result.get('reason') is None, 'Count unavailable, not a measured fit')
    for name, digest in env.get('implementations', {}).items():
        require(name in ('npm_review_candidate_preflight.py', 'npm_review_inputs.py',
                         'npm_review_readiness.py', 'npm_review_openai.py', 'npm_review_openai_transport.py'),
                'Unexpected count implementation')
        require(sha(Path(__file__).parent / name) == digest, 'Count implementation changed')
    require(len(env.get('implementations', {})) == 5, 'Incomplete count environment')
    raw = (count_dir / 'count-response.json').read_bytes()
    require(artifacts.digest(raw) == result.get('response_sha256') and len(raw) == result.get('response_bytes'),
            'Count response changed')
    tokens = transport.parse_input_count(raw)
    require(tokens == result.get('input_tokens'), 'Count/result mismatch')
    historical = c['limits']
    require(historical['model'] == request['model'], 'Historical limit model differs')
    historical_fit = transport.input_fit(tokens, c['output_reserve'], input_limit=historical['input_limit'],
                                         context_limit=historical['context_limit'])
    require(result.get('fits_recorded_limits') is historical_fit, 'Historical count fit mismatch')
    require(current_limits['model'] == request['model'] and transport.input_fit(
        tokens, request['max_output_tokens'], input_limit=current_limits['input_limit'],
        context_limit=current_limits['context_limit']), 'Exact request exceeds current limits')
    return dict(input_tokens=tokens, output_reserve=request['max_output_tokens'],
                fits_current_limits=True, historical_limits_preserved=True,
                receipt_hashes={n: sha(count_dir / n) for n in sorted(COUNT_FILES)})


def source_paths(root, corpus, row, bundle, audit):
    roots = {}
    for state in ('base', 'head'):
        if 'source_directories' in row:
            rel = row['source_directories'][state]
        elif 'source_root' in audit['bindings']['states'][state]:
            rel = corpus + '/' + audit['bindings']['states'][state]['source_root']
        else:
            rel = (bundle.parent / 'source' / state).relative_to(root).as_posix()
        path = path_in(root, rel, directory=True)
        require(baseline.inventory(path) == audit['bindings']['states'][state]['files'],
                'Baseline source differs from full original inventory')
        roots[state] = rel
    return roots


def criterion_index(record):
    """Index existing semantics without inventing elements, citations or applicability."""
    if 'findings' in record:
        rows = record['findings']
        return [dict(source_pointer='/findings/' + str(i), source_id=f['id'],
                     source_kind=f.get('kind'), statement=f['claim']) for i, f in enumerate(rows)]
    if 'checkpoints' in record:
        return [dict(source_pointer='/checkpoints/' + str(i), source_id=f['id'],
                     source_kind=f.get('kind'), statement=f['claim']) for i, f in enumerate(record['checkpoints'])]
    rows = []
    for key in ('normal_purpose', 'change_summary', 'expected_distinctions', 'limitations'):
        if key in record:
            rows.append(dict(source_pointer='/' + key, source_id=key, source_kind='context_source_record',
                             statement=record[key]))
    require(rows, 'No bounded criterion content')
    return rows


def build(root, selection_path, selection_hash, limits_path, limits_hash, corpus):
    root = Path(root).resolve(strict=True)
    selection = pinned(root, selection_path, selection_hash)
    limits = pinned(root, limits_path, limits_hash)
    require(limits.get('schema_version') == 1 and isinstance(limits.get('reference'), str)
            and limits['reference'] and 0 < limits['input_limit'] <= limits['context_limit'], 'Invalid limits')
    rows = validate_selection(selection)
    cases, settings = [], None
    for row in rows:
        ref = selection['source_inputs'][row['candidate_id']]
        require(ref == row['native_count_evidence'], 'Roster and case source bindings differ')
        bundle = path_in(root, ref['bundle'], directory=True)
        inputs.verify(bundle, ref['bundle_sha256'])
        audit = artifacts.load(bundle / 'audit.json')
        original = audit['candidate']
        require(all(original[k] == row[k] for k in ('candidate_id', 'package', 'base_version',
                    'head_version', 'selection_key', 'stratum', 'group_id')), 'Candidate/selected identity differs')
        request = artifacts.load(bundle / 'request.json')
        config = {k: v for k, v in request.items() if k != 'input'}
        require(settings is None or settings == config, 'LLM configuration differs across cases')
        settings = config
        count_dir = path_in(root, ref['count_directory'], directory=True)
        count = verify_count(bundle, ref['bundle_sha256'], count_dir, request, limits)
        require(row['native_count_status'].get('input_tokens') == count['input_tokens']
                and row['native_count_status'].get('status') == 'complete'
                and row['native_count_status'].get('fits_recorded_limits') is True, 'Selected count status differs')
        roots = source_paths(root, corpus, row, bundle, audit)
        alias = artifacts.load(bundle / 'manifest.json')['aliases']['case']
        criteria_hash = artifacts.digest(artifacts.canonical(audit['criteria_record']))
        cases.append(dict(case_id=alias, candidate_id=row['candidate_id'], canonical_package=row['package'],
                          base_version=row['base_version'], head_version=row['head_version'],
                          stratum=row['stratum'], group_id=row['group_id'], source_route=row['frame'],
                          selection_key=row['selection_key'], bundle=ref['bundle'],
                          bundle_sha256=ref['bundle_sha256'], request_sha256=sha(bundle / 'request.json'),
                          count_directory=ref['count_directory'], count=count, baseline_sources=roots,
                          criteria_record_sha256=criteria_hash,
                          scoring_packet='scoring/' + alias + '.json'))
    repeated = []
    for stratum in readiness.STRATA:
        repeated.extend(c['case_id'] for c in [x for x in cases if x['stratum'] == stratum][:2])
    conditions = [dict(case_id=c['case_id'], repetition=rep, condition_id=c['case_id'] + '-r' + str(rep),
                       request_file='requests/' + c['case_id'] + '.json', request_sha256=c['request_sha256'])
                  for rep in (0, 1, 2) for c in cases if rep == 0 or c['case_id'] in repeated]
    return dict(schema_version=1, purpose=PURPOSE, selection=dict(path=selection_path, sha256=selection_hash),
                limits=dict(path=limits_path, sha256=limits_hash), corpus=corpus, counts=selection['counts'],
                settings=settings, cases=cases, repeat_plan=dict(seed=readiness.SEED,
                rule='first_two_selected_cases_per_stratum_by_selection_key', selected=repeated,
                additional_repetitions=[1, 2], extra_calls=len(repeated)*2), conditions=conditions,
                initial_llm_conditions=len(cases), planned_llm_conditions=len(conditions),
                baseline_state_scans=2*len(cases), repetitions_increase_independent_n=False,
                source_route_counts=dict(Counter(c['source_route'] for c in cases)),
                implementations=implementation_hashes(), protocol_frozen=False, executable=False,
                main_results=False, api_calls=0, detector_runs=0, target_code_executed=False,
                remaining_before_execution=PENDING)


def packet(root, case):
    audit = artifacts.load(path_in(root, case['bundle'], directory=True) / 'audit.json')
    return dict(schema_version=1, purpose='selected_scoring_workbench_not_final_rubric',
                case={k: case[k] for k in ('case_id', 'candidate_id', 'canonical_package', 'base_version',
                      'head_version', 'stratum', 'group_id', 'source_route', 'bundle', 'bundle_sha256')},
                criteria_record_sha256=case['criteria_record_sha256'], bounded_criteria=audit['criteria_record'],
                checkpoint_index=criterion_index(audit['criteria_record']),
                criteria_source_binding=audit['bindings']['criteria'],
                status='bounded_evidence_bound_final_scoring_contract_pending',
                final_scoring_contract=None, annotation=None, main_results=False)


def prepare(root, selection, selection_hash, limits, limits_hash, corpus, output):
    root = Path(root).resolve(strict=True)
    result = build(root, selection, selection_hash, limits, limits_hash, corpus)
    output = Path(output)
    require(not any(p.is_symlink() for p in (output, *output.parents)), 'Symlink output rejected')
    resolved = output.resolve()
    for case in result['cases']:
        for rel in (case['bundle'], case['count_directory'], *case['baseline_sources'].values()):
            source = root / rel
            require(source != resolved and source not in resolved.parents, 'Output overlaps protected evidence')
    output.mkdir(parents=True, exist_ok=False)
    (output / 'requests').mkdir()
    (output / 'scoring').mkdir()
    for case in result['cases']:
        artifacts.write(output / 'requests' / (case['case_id'] + '.json'),
                        (root / case['bundle'] / 'request.json').read_bytes())
        artifacts.write_json(output / case['scoring_packet'], packet(root, case))
    result['prepared_files'] = {p.relative_to(output).as_posix(): sha(p)
                               for p in sorted(output.rglob('*')) if p.is_file()}
    artifacts.write_json(output / 'binding.json', result)
    return dict(binding_sha256=sha(output / 'binding.json'), cases=len(result['cases']),
                planned_llm_conditions=len(result['conditions']), protocol_frozen=False, api_calls=0)


def verify(root, directory, expected):
    root, directory = Path(root).resolve(strict=True), Path(directory)
    require(directory.is_dir() and not any(p.is_symlink() for p in (directory, *directory.parents)),
            'Invalid binding directory')
    raw = (directory / 'binding.json').read_bytes()
    require(artifacts.digest(raw) == expected, 'Binding identity changed')
    result = json.loads(raw)
    require(result.get('purpose') == PURPOSE, 'Unexpected binding purpose')
    rebuilt = build(root, result['selection']['path'], result['selection']['sha256'],
                    result['limits']['path'], result['limits']['sha256'], result['corpus'])
    require({k:v for k,v in result.items() if k != 'prepared_files'} == rebuilt, 'Binding no longer reproducible')
    entries = list(directory.rglob('*'))
    require(all(not p.is_symlink() and (p.is_file() or p.is_dir()) for p in entries), 'Invalid prepared entry')
    actual = {p.relative_to(directory).as_posix():sha(p) for p in entries
              if p.is_file() and p != directory / 'binding.json'}
    require(actual == result['prepared_files'], 'Prepared artifact set or content changed')
    expected_files = {}
    for case in result['cases']:
        name = 'requests/' + case['case_id'] + '.json'
        expected_files[name] = case['request_sha256']
        p = artifacts.canonical(packet(root, case)) + b'\n'
        expected_files[case['scoring_packet']] = artifacts.digest(p)
    require(expected_files == actual, 'Request/scoring separation or content changed')
    return dict(status='verified_selected_binding', cases=len(result['cases']),
                planned_llm_conditions=len(result['conditions']), baseline_state_scans=result['baseline_state_scans'],
                protocol_frozen=False, executable=False, api_calls=0, detector_runs=0,
                remaining_before_execution=result['remaining_before_execution'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    prep = sub.add_parser('prepare')
    prep.add_argument('--root', type=Path, required=True)
    for field in ('selection', 'selection-hash', 'limits', 'limits-hash', 'corpus'):
        prep.add_argument('--' + field, required=True)
    prep.add_argument('--output', type=Path, required=True)
    check = sub.add_parser('verify')
    check.add_argument('--root', type=Path, required=True)
    check.add_argument('--directory', type=Path, required=True)
    check.add_argument('--expected', required=True)
    args = vars(parser.parse_args()); action = args.pop('action')
    print(json.dumps({'prepare':prepare, 'verify':verify}[action](**args)))


if __name__ == '__main__':
    main()
