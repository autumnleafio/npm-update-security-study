#!/usr/bin/env python3
"""Development-only repeat planning, saved-output scoring and within-case stability."""
import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path
import tempfile

import npm_review_openai as artifacts
import npm_review_scoring as scoring
import npm_review_analysis as analysis


def implementations():
    return {**scoring.implementations(), **{name: artifacts.digest(scoring.read_file(Path(__file__).parent / name))
            for name in ('npm_review_analysis.py', 'npm_review_repetitions.py')}}


def construct_plan(roster, seed, strata):
    cases = analysis.validate_roster(roster)
    scoring.require(scoring.nonempty(seed) and isinstance(strata, list) and strata
                    and all(scoring.nonempty(s) for s in strata) and len(set(strata)) == len(strata),
                    'Seed and distinct declared strata required')
    pool = [{k: c[k] for k in analysis.IDENTITY} for c in cases]
    scoring.require('|' not in seed and all('|' not in c[k] for c in pool
                    for k in ('canonical_package', 'base_version', 'head_version')), 'Ambiguous seeded key')
    scoring.require({c['stratum'] for c in pool} <= set(strata), 'Undeclared stratum')
    selected, selection = [], {}
    for stratum in sorted(strata):
        candidates = [c for c in pool if c['stratum'] == stratum]
        def rank(c):
            value = '|'.join([seed, c['canonical_package'], c['base_version'], c['head_version']])
            return artifacts.digest(value.encode()), c['case_id']
        ranked = sorted(candidates, key=rank)
        chosen = ranked[:2]
        selected.extend(chosen)
        selection[stratum] = dict(available=len(ranked), selected=[c['case_id'] for c in chosen],
                                  shortfall=max(0, 2 - len(chosen)))
    return dict(schema_version=1, purpose='development_only', kind='repeat_plan', seed=seed,
                strata=sorted(strata), pool=pool, pool_sha256=artifacts.digest(artifacts.canonical(pool)),
                selection_rule='first_two_by_sha256_seed_pipe_package_pipe_base_pipe_head_per_stratum',
                selected=selected, selection=selection, additional_repetitions=[1, 2],
                configurations={k: roster[k] for k in ('policy_sha256', 'llm_configuration_sha256',
                                                       'guarddog_configuration_sha256')},
                implementation_hashes=implementations(), main_results=False)


def validate_plan(plan):
    scoring.require(plan.get('kind') == 'repeat_plan', 'Expected repeat plan')
    roster = dict(schema_version=1, purpose='development_only', repetition=0, **plan['configurations'],
                  cases=[dict(c, artifacts=None) for c in plan['pool']])
    scoring.require(plan == construct_plan(roster, plan['seed'], plan['strata']), 'Plan selection or implementation changed')
    return {c['case_id']: c for c in plan['selected']}


def make_plan(roster_path, roster_hash, seed, strata, output):
    plan = construct_plan(scoring.load_pinned(roster_path, roster_hash), seed, strata)
    artifacts.write_json(output, plan)
    return dict(plan_sha256=artifacts.digest(scoring.read_file(output)), selected_cases=len(plan['selected']),
                scheduled_additional_conditions=2 * len(plan['selected']), main_results=False)


def prepare_repeat(plan_path, plan_hash, initial_packet, initial_hash, initial_bundle, initial_bundle_hash,
                   bundle, bundle_hash, output, *, run=None):
    plan = scoring.load_pinned(plan_path, plan_hash)
    selected = validate_plan(plan)
    parent = scoring.load_pinned(initial_packet, initial_hash)
    scoring.require(parent.get('purpose') == 'development_only' and parent.get('repetition') == 0
                    and parent.get('main_results') is False and parent['implementations'] == scoring.implementations(),
                    'Expected verified initial development packet')
    case = parent['criteria']['case']
    scoring.require(case['case_id'] in selected and all(case[k] == selected[case['case_id']][k] for k in analysis.IDENTITY),
                    'Case not in planned repeat subset')
    before = artifacts.verify(initial_bundle, initial_bundle_hash)
    repeated = artifacts.verify(bundle, bundle_hash)
    scoring.require(before['repetition'] == 0 and type(repeated['repetition']) is int
                    and repeated['repetition'] in plan['additional_repetitions'], 'Wrong repetition index')
    without_index = lambda m: {k: v for k, v in m.items() if k not in ('repetition', 'condition_id')}
    scoring.require(without_index(before) == without_index(repeated), 'Repeat request/source/configuration changed')
    scoring.require(parent['bundle_sha256'] == initial_bundle_hash and parent['condition_id'] == before['condition_id']
                    and parent['evidence'] == artifacts.load(Path(initial_bundle) / 'evidence.json'), 'Initial input binding differs')
    scoring.require(parent['policy_sha256'] == plan['configurations']['policy_sha256'], 'Policy differs from plan')
    settings = analysis.llm_configuration(Path(initial_bundle), before)
    scoring.require(artifacts.digest(artifacts.canonical(settings)) == plan['configurations']['llm_configuration_sha256'],
                    'Configuration differs from plan')
    scoring.validate_criteria(parent['criteria'], parent['evidence'], parent['policy'])
    packet = dict(schema_version=1, purpose='development_only', kind='repeat_packet', main_results=False,
                  plan_sha256=plan_hash, initial_packet_sha256=initial_hash, bundle_sha256=bundle_hash,
                  repetition=repeated['repetition'], condition_id=repeated['condition_id'],
                  implementations=implementations(), criteria=parent['criteria'], evidence=parent['evidence'],
                  policy=parent['policy'], policy_sha256=parent['policy_sha256'],
                  output=scoring.llm_saved(bundle, bundle_hash, repeated, run))
    output = Path(output)
    scoring.require(not output.is_symlink(), 'Symlink output rejected')
    output.mkdir(parents=True, exist_ok=False)
    artifacts.write_json(output / 'packet.json', packet)
    packet_hash = artifacts.digest(scoring.read_file(output / 'packet.json'))
    annotation = dict(schema_version=1, purpose='development_only', repeat_packet_sha256=packet_hash,
                      method=dict(review_status='pending', claims=[], findings=[], coverage=[], action=None))
    artifacts.write_json(output / 'annotation-template.json', annotation)
    return dict(packet_sha256=packet_hash, repetition=packet['repetition'], main_results=False)


def evaluate_repeat(packet, packet_hash, annotation, annotation_hash):
    scoring.require(packet.get('kind') == 'repeat_packet' and packet.get('purpose') == 'development_only'
                    and packet.get('main_results') is False and type(packet.get('repetition')) is int
                    and packet['repetition'] in (1, 2) and packet['implementations'] == implementations(),
                    'Invalid repeat packet')
    scoring.require(annotation.get('schema_version') == 1 and annotation.get('purpose') == 'development_only'
                    and annotation.get('repeat_packet_sha256') == packet_hash, 'Annotation differs from repeat packet')
    scoring.validate_criteria(packet['criteria'], packet['evidence'], packet['policy'])
    method = scoring.score_method('llm-source', packet['output'], annotation['method'],
                                  packet['criteria'], packet['evidence'], packet['policy'])
    return dict(schema_version=1, purpose='development_only', kind='repeat_score', main_results=False,
                packet_sha256=packet_hash, annotation_sha256=annotation_hash, plan_sha256=packet['plan_sha256'],
                initial_packet_sha256=packet['initial_packet_sha256'], repetition=packet['repetition'],
                case_id=packet['criteria']['case']['case_id'], method=method, api_calls=0)


def score_repeat(packet_path, packet_hash, annotation_path, annotation_hash, output):
    result = evaluate_repeat(scoring.load_pinned(packet_path, packet_hash), packet_hash,
                             scoring.load_pinned(annotation_path, annotation_hash), annotation_hash)
    artifacts.write_json(output, result)
    return result


def compare_conditions(conditions, checkpoints, kind):
    applicable = [c['checkpoint_id'] for c in checkpoints
                  if c['kind'] == kind and c['applicability']['llm-source']['applicable']]
    rows, counts = [], Counter()
    for first, second in combinations(range(3), 2):
        a, b = conditions[first], conditions[second]
        for checkpoint in applicable:
            left = a.get('checkpoint_statuses', {}).get(checkpoint)
            right = b.get('checkpoint_statuses', {}).get(checkpoint)
            if a['metrics'] is None or b['metrics'] is None:
                status = 'missing_assessment'
            elif 'unresolved' in (left, right):
                status = 'unresolved'
            elif left == right == 'captured':
                status = 'both_captured'
            elif left == right == 'missed':
                status = 'both_missed'
            elif left == 'captured' and right == 'missed':
                status = 'first_only_captured'
            elif left == 'missed' and right == 'captured':
                status = 'second_only_captured'
            else:
                raise ValueError('Unexpected applicable checkpoint status')
            counts[status] += 1
            rows.append(dict(first_repetition=first, second_repetition=second, checkpoint_id=checkpoint,
                             first_status=left, second_status=right, comparison=status))
    equal = counts['both_captured'] + counts['both_missed']
    determinate = equal + counts['first_only_captured'] + counts['second_only_captured']
    unresolved = counts['unresolved']
    return dict(rows=rows, counts={s: counts[s] for s in ('both_captured', 'both_missed', 'first_only_captured',
                                                        'second_only_captured', 'unresolved', 'missing_assessment')},
                agreement_rate=scoring.ratio(equal, determinate),
                agreement_lower=scoring.ratio(equal, determinate + unresolved),
                agreement_upper=scoring.ratio(equal + unresolved, determinate + unresolved),
                bounds_kind='sensitivity_not_confidence_interval',
                agreement_implies_correctness=False, comparisons_are_independent_samples=False)


def analyze(plan_path, plan_hash, roster_path, roster_hash, index_path, index_hash, output):
    plan = scoring.load_pinned(plan_path, plan_hash)
    selected = validate_plan(plan)
    roster = scoring.load_pinned(roster_path, roster_hash)
    cases = analysis.validate_roster(roster)
    scoring.require(construct_plan(roster, plan['seed'], plan['strata']) == plan, 'Roster identities or settings differ from plan')
    index = scoring.load_pinned(index_path, index_hash)
    scoring.require(index.get('purpose') == 'development_only' and index.get('plan_sha256') == plan_hash,
                    'Repeat index differs from plan')
    records = {}
    for r in index['records']:
        key = (r['case_id'], r['repetition'])
        scoring.require(type(r['repetition']) is int and key not in records and 'artifacts' in r,
                        'Duplicate or invalid repeated condition')
        records[key] = r
    scoring.require(set(records) == {(case, rep) for case in selected for rep in (1, 2)},
                    'Every scheduled repeat needs a record or explicit null artifacts')
    root, repeat_root = Path(roster_path).parent.resolve(), Path(index_path).parent.resolve()
    results = []
    with tempfile.TemporaryDirectory(prefix='npm-repeat-') as tmp:
        for number, case in enumerate(c for c in cases if c['case_id'] in selected):
            initial = analysis.read_case(root, case, roster, Path(tmp) / f'initial-{number}.json')
            absent = lambda: dict(acquisition_status='not_reported', review_status='not_reported',
                                  metrics=None, attempts=[])
            conditions = {0: initial['report']['methods']['llm-source'] if initial['report'] else absent()}
            parent = analysis.pinned(root, case['artifacts']['packet']) if case['artifacts'] else None
            for repetition in (1, 2):
                refs = records[(case['case_id'], repetition)]['artifacts']
                if refs is None:
                    conditions[repetition] = absent()
                    continue
                scoring.require(parent is not None and isinstance(refs, dict)
                                and set(refs) == {'packet', 'annotation', 'report', 'bundle'}, 'Incomplete repeated artifacts')
                packet = analysis.pinned(repeat_root, refs['packet'])
                repeated_bundle = analysis.relative(repeat_root, refs['bundle'], directory=True)
                repeated_manifest = artifacts.verify(repeated_bundle, refs['bundle']['sha256'])
                original_bundle = analysis.relative(root, case['artifacts']['bundle'], directory=True)
                original_manifest = artifacts.verify(original_bundle, case['artifacts']['bundle']['sha256'])
                strip = lambda m: {k: v for k, v in m.items() if k not in ('repetition', 'condition_id')}
                scoring.require(strip(repeated_manifest) == strip(original_manifest)
                                and repeated_manifest['repetition'] == repetition
                                and packet['bundle_sha256'] == refs['bundle']['sha256']
                                and packet['condition_id'] == repeated_manifest['condition_id'], 'Repeat input/configuration differs')
                scoring.require(packet['repetition'] == repetition and packet['plan_sha256'] == plan_hash
                                and packet['initial_packet_sha256'] == case['artifacts']['packet']['sha256']
                                and all(packet[k] == parent[k] for k in ('criteria', 'evidence', 'policy', 'policy_sha256')),
                                'Repeat belongs to another case, scope, policy or plan')
                annotation = analysis.pinned(repeat_root, refs['annotation'])
                report = analysis.pinned(repeat_root, refs['report'])
                expected = evaluate_repeat(packet, refs['packet']['sha256'], annotation, refs['annotation']['sha256'])
                scoring.require(report == expected, 'Repeated scores differ from annotations')
                conditions[repetition] = report['method']
            # Missing the initial packet means checkpoint scope is unknown, not empty.
            comparisons = {kind: compare_conditions(conditions, parent['criteria']['checkpoints'], kind)
                           for kind in ('risk_checkpoint', 'context_item')} if parent else None
            results.append(dict(case_id=case['case_id'], stratum=case['stratum'],
                                campaign_or_package_group=case['campaign_or_package_group'],
                                conditions=conditions, checkpoint_comparisons=comparisons))
    def summary(rows):
        return dict(cases=len(rows), scheduled_conditions=3 * len(rows),
                    acquisition_counts=dict(Counter(c['acquisition_status'] for r in rows for c in r['conditions'].values())),
                    assessed_conditions=sum(c['metrics'] is not None for r in rows for c in r['conditions'].values()),
                    case_agreement={kind: analysis.distribution([(r['case_id'],
                        r['checkpoint_comparisons'][kind]['agreement_rate'] if r['checkpoint_comparisons'] else None)
                        for r in rows]) for kind in ('risk_checkpoint', 'context_item')})
    result = dict(schema_version=1, purpose='development_only', kind='repeat_analysis', main_results=False,
                  plan_sha256=plan_hash, roster_sha256=roster_hash, index_sha256=index_hash,
                  implementations=implementations(), original_scheduled_cases=len(cases), selected_cases=len(results),
                  additional_independent_cases=0, selection=plan['selection'], cases=results, overall=summary(results),
                  strata={s: summary([r for r in results if r['stratum'] == s]) for s in plan['strata']},
                  scope='Fixed checkpoint capture stability; no automatic alignment of free-text claims or new findings',
                  semantic_judgments='supplied_annotations_not_automatically_validated',
                  actual_independence_established=False, api_calls=0, target_execution=False)
    artifacts.write_json(output, result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    plan = commands.add_parser('plan')
    plan.add_argument('--seed', required=True)
    plan.add_argument('--strata', nargs='+', required=True)
    prepare = commands.add_parser('prepare-repeat')
    prepare.add_argument('--run', type=Path)
    score = commands.add_parser('score-repeat')
    analyze_parser = commands.add_parser('analyze')
    for command, names in ((plan, ('roster',)), (prepare, ('plan', 'initial-packet', 'initial-bundle', 'bundle')),
                           (score, ('packet', 'annotation')), (analyze_parser, ('plan', 'roster', 'index'))):
        for name in names:
            command.add_argument('--' + name, type=Path, required=True)
            command.add_argument('--' + name + '-sha256', required=True)
        command.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.action == 'plan':
            result = make_plan(args.roster, args.roster_sha256, args.seed, args.strata, args.output)
        elif args.action == 'prepare-repeat':
            result = prepare_repeat(args.plan, args.plan_sha256, args.initial_packet, args.initial_packet_sha256,
                args.initial_bundle, args.initial_bundle_sha256, args.bundle, args.bundle_sha256, args.output, run=args.run)
        elif args.action == 'score-repeat':
            result = score_repeat(args.packet, args.packet_sha256, args.annotation, args.annotation_sha256, args.output)
        else:
            result = analyze(args.plan, args.plan_sha256, args.roster, args.roster_sha256,
                             args.index, args.index_sha256, args.output)
    except (ValueError, OSError, KeyError, TypeError) as error:
        raise SystemExit('Repeat validation failed (' + type(error).__name__ + ')') from None
    print(artifacts.canonical(dict(purpose='development_only', main_results=False,
                                  artifact_sha256=artifacts.digest(scoring.read_file(args.output))
                                  if args.output.is_file() else result['packet_sha256'], api_calls=0)).decode())


if __name__ == '__main__':
    main()
