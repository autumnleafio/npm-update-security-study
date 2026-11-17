#!/usr/bin/env python3
"""Offline, roster-bound descriptive aggregation of development scoring artifacts."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import statistics
import tempfile

import npm_review_openai as artifacts
import npm_review_scoring as scoring

METRICS = ('risk_capture', 'context_coverage', 'supported_alert_precision',
           'claim_support', 'temporal_accuracy')
IDENTITY = ('case_id', 'stratum', 'campaign_or_package_group', 'canonical_package',
            'base_version', 'head_version')


def sha(value):
    scoring.require(isinstance(value, str) and re.fullmatch('[0-9a-f]{64}', value), 'Invalid SHA-256')
    return value


def relative(root, reference, *, directory=False):
    scoring.require(isinstance(reference, dict) and set(reference) == {'path', 'sha256'},
                    'Expected pinned artifact reference')
    sha(reference['sha256'])
    name = reference['path']
    scoring.require(isinstance(name, str) and name and '\\' not in name
                    and not any(ord(c) < 32 for c in name)
                    and all(p not in ('', '.', '..') for p in name.split('/')), 'Unsafe artifact path')
    path = root
    for part in name.split('/'):
        path = path / part
        scoring.require(not path.is_symlink(), 'Symlink artifact path rejected')
    scoring.require(path.is_dir() if directory else path.is_file(), 'Artifact missing or wrong type')
    return path


def pinned(root, reference):
    return scoring.load_pinned(relative(root, reference), reference['sha256'])


def llm_configuration(bundle, manifest):
    request = artifacts.load(bundle / 'request.json')
    return dict(request_settings={k: v for k, v in request.items() if k != 'input'},
                max_attempts=manifest['max_attempts'])


def guarddog_configuration(manifest):
    return {k: manifest[k] for k in ('image_id', 'profile', 'isolation')}


def distribution(values):
    defined = [(identity, value) for identity, value in values if value is not None]
    numbers = [value for _, value in defined]
    return dict(n_defined=len(numbers), n_undefined=len(values) - len(numbers),
                defined_case_ids=[identity for identity, _ in defined],
                undefined_case_ids=[identity for identity, value in values if value is None],
                mean=statistics.mean(numbers) if numbers else None,
                median=statistics.median(numbers) if numbers else None,
                minimum=min(numbers) if numbers else None, maximum=max(numbers) if numbers else None)


def validate_roster(manifest):
    scoring.require(manifest.get('schema_version') == 1 and manifest.get('purpose') == 'development_only'
                    and manifest.get('repetition') == 0, 'Only initial-condition development rosters are supported')
    for key in ('policy_sha256', 'llm_configuration_sha256', 'guarddog_configuration_sha256'):
        sha(manifest[key])
    cases = manifest['cases']
    scoring.by_id(cases, 'case_id')
    groups, pairs = set(), set()
    for case in cases:
        scoring.require(all(scoring.nonempty(case.get(k)) for k in IDENTITY), 'Incomplete roster case identity')
        group = case['campaign_or_package_group']
        pair = tuple(case[k] for k in ('canonical_package', 'base_version', 'head_version'))
        scoring.require(group not in groups, 'Repeated declared group in initial-case roster')
        scoring.require(pair not in pairs and pair[1] != pair[2], 'Repeated or invalid package version pair')
        groups.add(group)
        pairs.add(pair)
        scoring.require('artifacts' in case, 'Explicit null artifacts required for an unreported case')
        if case['artifacts'] is not None:
            scoring.require(isinstance(case['artifacts'], dict) and set(case['artifacts']) == {
                'bundle', 'packet', 'annotation', 'report', 'guarddog_manifest'}, 'Incomplete scoring artifact set')
    return sorted(cases, key=lambda c: c['case_id'])


def read_case(root, case, manifest, temporary):
    result = {k: case[k] for k in IDENTITY}
    if case['artifacts'] is None:
        result.update(report_status='not_reported', report=None)
        return result
    refs = case['artifacts']
    bundle = relative(root, refs['bundle'], directory=True)
    prepared = artifacts.verify(bundle, refs['bundle']['sha256'])
    scoring.require(prepared['repetition'] == 0, 'A repetition cannot be aggregated as an initial case')
    configuration = llm_configuration(bundle, prepared)
    scoring.require(artifacts.digest(artifacts.canonical(configuration)) == manifest['llm_configuration_sha256'],
                    'LLM configuration differs from the roster')
    packet = pinned(root, refs['packet'])
    scoring.require(packet['bundle_sha256'] == refs['bundle']['sha256']
                    and packet['condition_id'] == prepared['condition_id'], 'Packet belongs to a different condition')
    scoring.require(packet['evidence'] == artifacts.load(bundle / 'evidence.json'), 'Packet source differs from bundle')
    scoring.require(packet['policy_sha256'] == manifest['policy_sha256'], 'Mixed scoring policies')
    criteria_case = packet['criteria']['case']
    scoring.require(all(criteria_case[k] == case[k] for k in IDENTITY), 'Roster case differs from scoring criteria')
    baseline_provenance = packet['methods']['guarddog-local-source']['provenance']
    baseline_ref = refs['guarddog_manifest']
    if baseline_provenance:
        scoring.require(isinstance(baseline_ref, dict)
                        and baseline_ref.get('sha256') == baseline_provenance.get('manifest.json'),
                        'Baseline configuration receipt is required')
        baseline_manifest = pinned(root, baseline_ref)
        baseline_config = guarddog_configuration(baseline_manifest)
        scoring.require(artifacts.digest(artifacts.canonical(baseline_config)) == manifest['guarddog_configuration_sha256'],
                        'GuardDog configuration differs from the roster')
    else:
        scoring.require(baseline_ref is None, 'Unexpected baseline configuration receipt')
    # Revalidate exact quotations and source mappings and recompute every metric.
    # A report hash alone cannot establish that its numbers match its annotations.
    report = pinned(root, refs['report'])
    recomputed = scoring.score(relative(root, refs['packet']), refs['packet']['sha256'],
                               relative(root, refs['annotation']), refs['annotation']['sha256'], temporary)
    scoring.require(report == recomputed, 'Saved report differs from recomputed annotation scores')
    result.update(report_status='verified', report=report,
                  artifact_hashes={key: value['sha256'] if value else None for key, value in refs.items()})
    return result


def method_summary(cases, method):
    acquisition = Counter()
    review = Counter()
    assessed, availability_rows = [], []
    for case in cases:
        identity, report = case['case_id'], case['report']
        if report is None:
            acquisition['not_reported'] += 1
            review['not_reported'] += 1
            availability_rows.append(dict(case_id=identity, acquisition='not_reported', review='not_reported',
                                           reason='no_scoring_artifact_set', attempts=[]))
            continue
        record = report['methods'][method]
        acquisition[record['acquisition_status']] += 1
        review[record['review_status']] += 1
        availability_rows.append(dict(case_id=identity, acquisition=record['acquisition_status'],
                                       review=record['review_status'], reason=record['acquisition_reason'],
                                       attempts=record['attempts']))
        if record['metrics'] is not None:
            assessed.append((identity, record['metrics']))
    metrics = {}
    for name in METRICS:
        counts = Counter()
        for _, metric in assessed:
            counts.update(metric[name]['counts'])
        metric_cases = {identity: metric[name] for identity, metric in assessed}
        metrics[name] = dict(
            status_counts=dict(sorted(counts.items())),
            case_distributions={key: distribution([(case['case_id'], metric_cases.get(case['case_id'], {}).get(key))
                                                    for case in cases]) for key in ('rate', 'lower', 'upper')},
            weighting='one_equal_weight_per_defined_case_not_per_claim',
            bounds_kind='sensitivity_not_confidence_interval')
    assessed_by_id = dict(assessed)
    burden = distribution([(c['case_id'], assessed_by_id.get(c['case_id'], {}).get('unwarranted_alert_burden'))
                           for c in cases])
    action_counts = dict(sorted(Counter(m['action_status'] for _, m in assessed).items()))
    return dict(scheduled_initial_conditions=len(cases),
                acquisition_counts={s: acquisition[s] for s in ('complete', 'unavailable', 'unknown', 'not_reported')},
                review_counts={s: review[s] for s in ('complete', 'pending', 'not_reported')},
                completed_fraction_of_scheduled=scoring.ratio(acquisition['complete'], len(cases)),
                fully_assessed_conditions=len(assessed), availability_rows=availability_rows,
                conditional_quality=metrics, unwarranted_alert_burden=burden, action_counts=action_counts)


def paired_summary(cases):
    rows = []
    for case in cases:
        report = case['report']
        row = dict(case_id=case['case_id'], eligible=False, reason=None,
                   llm_minus_guarddog=None, lower=None, upper=None)
        if report is None:
            row['reason'] = 'report_missing'
        elif not report['paired_quality_available']:
            row['reason'] = 'acquisition_or_assessment_incomplete'
        else:
            pair = report['paired_common_risk_capture']
            a, b = (pair[m] for m in scoring.METHODS)
            row['method_counts'] = {m: pair[m]['counts'] for m in scoring.METHODS}
            scoring.require(a['applicable'] == b['applicable'], 'Common-scope denominators differ')
            if a['rate'] is None or b['rate'] is None:
                row['reason'] = 'no_applicable_common_risk_checkpoint'
            else:
                row.update(eligible=True, llm_minus_guarddog=a['rate'] - b['rate'],
                           lower=a['lower'] - b['upper'], upper=a['upper'] - b['lower'])
        rows.append(row)
    return dict(rows=rows, eligible_cases=sum(row['eligible'] for row in rows),
                differences={key: distribution([(r['case_id'], r[key]) for r in rows])
                             for key in ('llm_minus_guarddog', 'lower', 'upper')},
                difference_definition='LLM captured/applicable minus GuardDog captured/applicable on the same common checkpoints',
                bounds_definition='LLM lower minus GuardDog upper; LLM upper minus GuardDog lower',
                bounds_kind='sensitivity_not_confidence_interval',
                statistical_superiority_test_performed=False)


def summarize(cases):
    return dict(scheduled_cases=len(cases), declared_groups=len({c['campaign_or_package_group'] for c in cases}),
                report_counts=dict(verified=sum(c['report_status'] == 'verified' for c in cases),
                                   not_reported=sum(c['report_status'] == 'not_reported' for c in cases)),
                methods={m: method_summary(cases, m) for m in scoring.METHODS},
                paired_common_risk_capture=paired_summary(cases))


def aggregate(manifest_path, manifest_hash, output):
    manifest_path = Path(manifest_path)
    manifest = scoring.load_pinned(manifest_path, manifest_hash)
    roster = validate_roster(manifest)
    root = manifest_path.parent.resolve()
    with tempfile.TemporaryDirectory(prefix='npm-analysis-') as temporary:
        cases = [read_case(root, c, manifest, Path(temporary) / f'recomputed-{i}.json')
                 for i, c in enumerate(roster)]
    result = dict(schema_version=1, purpose='development_only', main_results=False,
                  manifest_sha256=manifest_hash, policy_sha256=manifest['policy_sha256'],
                  llm_configuration_sha256=manifest['llm_configuration_sha256'],
                  guarddog_configuration_sha256=manifest['guarddog_configuration_sha256'],
                  implementations={**scoring.implementations(),
                                   'npm_review_analysis.py': artifacts.digest(scoring.read_file(Path(__file__)))},
                  cases=cases, overall=summarize(cases),
                  strata={s: summarize([c for c in cases if c['stratum'] == s])
                          for s in sorted({c['stratum'] for c in cases})},
                  actual_independence_established=False, sampling_frame_frozen=False,
                  semantic_judgments='supplied_annotations_not_automatically_validated',
                  repeated_case_analysis_implemented=False, api_calls=0, target_execution=False)
    artifacts.write_json(output, result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, required=True)
    parser.add_argument('--manifest-sha256', required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        result = aggregate(args.manifest, args.manifest_sha256, args.output)
    except (ValueError, OSError, KeyError, TypeError) as error:
        raise SystemExit('Analysis validation failed (' + type(error).__name__ + ')') from None
    print(artifacts.canonical(dict(purpose=result['purpose'], main_results=False,
                                  scheduled_cases=result['overall']['scheduled_cases'],
                                  report_counts=result['overall']['report_counts'],
                                  paired_cases=result['overall']['paired_common_risk_capture']['eligible_cases'],
                                  api_calls=0)).decode())


if __name__ == '__main__':
    main()
