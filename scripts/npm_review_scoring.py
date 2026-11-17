#!/usr/bin/env python3
"""Offline development scoring of saved outputs and explicit source-grounded judgments.

No semantic judge, model calls, detector execution or main-study eligibility changes.
"""
import argparse
from collections import Counter
import json
from pathlib import Path

import npm_review_openai as artifacts
import run_guarddog_pair as baseline

METHODS = ('llm-source', 'guarddog-local-source')
SUPPORT = ('supported', 'contradicted', 'unsupported', 'unresolved')
COVERAGE = ('captured', 'missed', 'unresolved', 'not_applicable')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def read_file(path):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), 'Expected a regular artifact file')
    return path.read_bytes()


def load_pinned(path, expected):
    raw = read_file(path)
    require(artifacts.digest(raw) == expected, 'Artifact hash mismatch')
    return json.loads(raw)


def implementations():
    return {name: artifacts.digest(read_file(Path(__file__).parent / name)) for name in
            ('npm_review_scoring.py', 'npm_review_openai.py', 'run_guarddog_pair.py')}


def by_id(records, key):
    require(isinstance(records, list), 'Expected record list')
    require(all(isinstance(r, dict) and nonempty(r.get(key)) for r in records), 'Missing record identity')
    result = {r[key]: r for r in records}
    require(len(result) == len(records), 'Duplicate record identity')
    return result


def cite(citation, evidence):
    require(isinstance(citation, dict), 'Expected source citation')
    state = citation.get('state')
    require(state in ('base', 'head'), 'Invalid source state')
    files = {f['path']: f for f in evidence[state]['files']}
    require(citation.get('path') in files, 'Citation file absent from frozen source')
    source = files[citation['path']]
    require(source['text'] is not None and citation.get('sha256') == source['sha256'],
            'Citation source hash/text mismatch')
    start, end = citation.get('line_start'), citation.get('line_end')
    lines = source['text'].splitlines()
    require(type(start) is int and type(end) is int and 1 <= start <= end <= len(lines),
            'Invalid source line range')
    require(nonempty(citation.get('quote')) and citation['quote'] == '\n'.join(lines[start - 1:end]),
            'Source quotation differs from the frozen lines')


def validate_criteria(criteria, evidence, policy):
    require(criteria.get('purpose') == 'development_only', 'Main criteria integration is not implemented')
    case = criteria['case']
    require(set(policy['case_record_required']) <= set(case), 'Incomplete case metadata')
    for field in ('case_id', 'stratum', 'campaign_or_package_group'):
        require(nonempty(case[field]), 'Missing case/group/stratum')
    require(case['canonical_package'] == evidence['base']['name'] == evidence['head']['name'],
            'Criteria package differs from source')
    for state in ('base', 'head'):
        require(case[state + '_version'] == evidence[state]['version'], 'Criteria version differs')
    expected_files = {state: {f['path']: f['sha256'] for f in evidence[state]['files']}
                      for state in ('base', 'head')}
    require(case['archive_and_file_hashes'].get('files') == expected_files, 'Criteria file set differs')
    checkpoints = by_id(criteria['checkpoints'], 'checkpoint_id')
    risk_ids, context_ids = [], []
    for identity, checkpoint in checkpoints.items():
        require(set(policy['checkpoint_required']) <= set(checkpoint), 'Incomplete checkpoint')
        require(checkpoint.get('kind') in ('risk_checkpoint', 'context_item'), 'Unknown checkpoint kind')
        (risk_ids if checkpoint['kind'] == 'risk_checkpoint' else context_ids).append(identity)
        elements = checkpoint['required_claim_elements']
        require(isinstance(elements, list) and elements and all(nonempty(v) for v in elements)
                and len(set(elements)) == len(elements), 'Checkpoint elements must be explicit and unique')
        citations = checkpoint['base_evidence'] + checkpoint['head_evidence']
        require(bool(citations), 'Checkpoint source evidence is required')
        for c in checkpoint['base_evidence']:
            require(c.get('state') == 'base', 'Wrong base citation state')
            cite(c, evidence)
        for c in checkpoint['head_evidence']:
            require(c.get('state') == 'head', 'Wrong head citation state')
            cite(c, evidence)
        scope = checkpoint.get('applicability', {})
        require(set(scope) == set(METHODS), 'Scope required for both methods before scoring')
        for value in scope.values():
            require(type(value.get('applicable')) is bool and nonempty(value.get('rationale')),
                    'Prospective scope needs a boolean and rationale')
    require(set(case['checkpoint_ids']) == set(risk_ids) and len(case['checkpoint_ids']) == len(risk_ids),
            'Risk checkpoint inventory differs')
    require(set(case['context_item_ids']) == set(context_ids) and len(case['context_item_ids']) == len(context_ids),
            'Context item inventory differs')
    return checkpoints


def missing(reason):
    return dict(status='unavailable', reason=reason, documents={}, attempts=[], provenance={})


def llm_saved(bundle, bundle_hash, manifest, run):
    if run is None:
        return missing('not_collected')
    run = Path(run)
    require(run.is_dir() and not run.is_symlink(), 'Expected saved LLM run directory')
    require(not (run / '.lock').exists(), 'Collection still locked')
    for path in run.rglob('*'):
        require(not path.is_symlink() and (path.is_dir() or path.is_file()), 'Invalid saved run entry')
    records = artifacts.history(run, manifest, bundle_hash)
    complete = [r for r in records if r['status'] == 'complete']
    require(len(complete) <= 1, 'Multiple completed attempts cannot be selected by quality')
    require(not complete or complete[0]['attempt'] == len(records), 'Unexpected attempts after a completed answer')
    result = missing('no_complete_answer')
    result['attempts'] = [{'attempt': r['attempt'], 'status': r['status'], 'reason': r.get('reason')}
                          for r in records]
    result['provenance'] = {p.relative_to(run).as_posix(): artifacts.digest(read_file(p))
                            for p in run.rglob('*') if p.is_file()}
    if complete:
        record = complete[0]
        raw = read_file(run / f"attempt-{record['attempt']:04d}" / 'response.json')
        status, _, answer, _ = artifacts.assess(raw)
        require(status == 'complete', 'Partial answer cannot be scored')
        result.update(status='complete', reason=None, documents={'answer': answer},
                      completed_attempt=record['attempt'])
    elif any(r['status'] == 'unknown' for r in records):
        result.update(status='unknown', reason='submission_outcome_unknown')
    return result


def guarddog_saved(evidence, run, manifest_hash):
    if run is None:
        require(manifest_hash is None, 'Manifest hash without GuardDog run')
        return missing('not_collected')
    run = Path(run)
    require(run.is_dir() and not run.is_symlink(), 'Expected saved GuardDog run directory')
    manifest = load_pinned(run / 'manifest.json', manifest_hash)
    require(manifest.get('purpose') == 'static_baseline_collection'
            and manifest.get('profile') == 'upstream_local_source_only_no_registry_metadata'
            and manifest.get('collector_invoked_target_code') is False
            and manifest.get('runtime_observation_performed') is False,
            'Unexpected GuardDog collection contract')
    states = by_id(manifest['states'], 'state')
    require(set(states) <= {'base', 'head'}, 'Unexpected GuardDog state')
    result = missing('incomplete_baseline_collection')
    result['provenance'] = {'manifest.json': manifest_hash}
    documents, state_records = {}, []
    for state, record in states.items():
        expected = {f['path']: {'sha256': f['sha256'], 'bytes': f['bytes']}
                    for f in evidence[state]['files']}
        require(record['inventory_before'] == expected, 'GuardDog scanned different source bytes')
        raw = read_file(run / (state + '.stdout.json'))
        stderr = read_file(run / (state + '.stderr.txt'))
        require(artifacts.digest(raw) == record['stdout_sha256']
                and artifacts.digest(stderr) == record['stderr_sha256'], 'GuardDog output changed')
        result['provenance'].update({state + '.stdout.json': artifacts.digest(raw),
                                     state + '.stderr.txt': artifacts.digest(stderr)})
        status, _, reason = baseline.assess_process(record['exit_code'], raw)
        if record['inventory_after'] != expected:
            status, reason = 'unavailable', 'source_changed_during_scan'
        require(status == record['status'], 'GuardDog status inconsistent with saved report')
        state_records.append(dict(state=state, status=status, reason=record.get('reason') or reason,
                                  independent_validation_reason=reason))
        if status == 'complete':
            documents[state] = raw.decode('utf-8')
    result['states'] = state_records
    if set(documents) == {'base', 'head'} and manifest.get('status') == 'complete':
        result.update(status='complete', reason=None, documents=documents)
    return result


def prepare(bundle, bundle_hash, criteria_path, criteria_hash, policy_path, policy_hash,
            output, *, llm_run=None, guarddog_run=None, guarddog_manifest_hash=None):
    manifest = artifacts.verify(bundle, bundle_hash)
    require(manifest['repetition'] == 0, 'This development scorer handles initial conditions only')
    evidence = artifacts.load(Path(bundle) / 'evidence.json')
    criteria = load_pinned(criteria_path, criteria_hash)
    policy = load_pinned(policy_path, policy_hash)
    require(policy['policy_id'] == 'npm-review-scoring-v5-draft'
            and policy['status'] == 'draft_not_frozen', 'Unexpected development policy')
    validate_criteria(criteria, evidence, policy)
    methods = {
        'llm-source': llm_saved(bundle, bundle_hash, manifest, llm_run),
        'guarddog-local-source': guarddog_saved(evidence, guarddog_run, guarddog_manifest_hash),
    }
    packet = dict(schema_version=1, purpose='development_only', simulated_or_development=True,
                  main_results=False, bundle_sha256=bundle_hash, condition_id=manifest['condition_id'],
                  criteria_sha256=criteria_hash, policy_sha256=policy_hash, repetition=0,
                  implementations=implementations(), evidence=evidence, criteria=criteria,
                  policy=policy, methods=methods)
    output = Path(output)
    require(not output.is_symlink(), 'Symlink output rejected')
    output.mkdir(parents=True, exist_ok=False)
    artifacts.write_json(output / 'packet.json', packet)
    packet_hash = artifacts.digest(read_file(output / 'packet.json'))
    annotation = dict(schema_version=1, purpose='development_only', packet_sha256=packet_hash,
                      methods={m: dict(review_status='pending', claims=[], findings=[], coverage=[],
                                      action=None) for m in METHODS})
    artifacts.write_json(output / 'annotation-template.json', annotation)
    return dict(packet_sha256=packet_hash, purpose='development_only', main_results=False,
                availability={m: r['status'] for m, r in methods.items()})


def ratio(a, b):
    return a / b if b else None


def support_metrics(statuses):
    counts = {status: 0 for status in SUPPORT}
    counts.update(Counter(statuses))
    s, c, u, r = (counts[k] for k in SUPPORT)
    return dict(counts=counts, determinate=s + c + u, total=s + c + u + r,
                rate=ratio(s, s + c + u), lower=ratio(s, s + c + u + r),
                upper=ratio(s + r, s + c + u + r), bounds_kind='sensitivity_not_confidence_interval')


def coverage_metrics(statuses):
    counts = {status: 0 for status in COVERAGE}
    counts.update(Counter(statuses))
    c, m, u = (counts[k] for k in ('captured', 'missed', 'unresolved'))
    return dict(counts=counts, applicable=c + m + u, rate=ratio(c, c + m + u),
                lower=ratio(c, c + m + u), upper=ratio(c + u, c + m + u),
                bounds_kind='sensitivity_not_confidence_interval')


def quote(record, documents):
    location = record['response_location']
    require(isinstance(location, dict) and location.get('document') in documents, 'Unknown response document')
    text = documents[location['document']]
    start, end = location.get('start'), location.get('end')
    require(type(start) is int and type(end) is int and 0 <= start < end <= len(text),
            'Invalid response character offsets')
    require(nonempty(record['verbatim_quote']) and text[start:end] == record['verbatim_quote'],
            'Response quotation does not match saved output')


def references(ids, records, *, non_empty=False):
    require(isinstance(ids, list) and all(isinstance(i, str) for i in ids)
            and len(ids) == len(set(ids)) and set(ids) <= set(records)
            and (bool(ids) or not non_empty), 'Invalid or missing claim references')


def deduplicate(records, fields):
    groups = {}
    for record in records.values():
        group = record['deduplication_group']
        require(nonempty(group), 'Missing deduplication group')
        if group in groups:
            require(all(record[field] == groups[group][field] for field in fields),
                    'Conflicting judgments within a deduplication group')
        else:
            groups[group] = record
    return list(groups.values())


def score_method(method, output, annotation, criteria, evidence, policy):
    require(set(annotation) == {'review_status', 'claims', 'findings', 'coverage', 'action'},
            'Unexpected method annotation fields')
    review = annotation['review_status']
    require(review in ('pending', 'complete'), 'Invalid review status')
    result = dict(acquisition_status=output['status'], acquisition_reason=output['reason'],
                  review_status=review, metrics=None,
                  attempts=output.get('attempts', []), main_results=False)
    if output['status'] != 'complete':
        require(review == 'pending' and all(annotation[k] == [] for k in ('claims', 'findings', 'coverage'))
                and annotation['action'] is None, 'Unavailable or partial output cannot receive scores')
        return result
    if review == 'pending':
        # Draft judgments may be retained, but no partial denominators are published.
        return result
    claims = by_id(annotation['claims'], 'claim_id')
    for claim in claims.values():
        require(set(policy['claim_record_required']) <= set(claim), 'Incomplete claim annotation')
        quote(claim, output['documents'])
        require(claim['claim_status'] in SUPPORT and nonempty(claim['rationale']), 'Invalid claim judgment')
        require(claim['temporal_relation'] in policy['temporal_relations']
                and claim['behavior_level'] in policy['behavior_levels'], 'Invalid claim interpretation')
        temporal = claim.get('temporal_status')
        require(temporal in (*SUPPORT, 'not_applicable'), 'Separate temporal judgment required')
        require((temporal == 'not_applicable') == (claim['temporal_relation'] == 'not_applicable'),
                'Temporal applicability mismatch')
        if 'unresolved' in (claim['claim_status'], temporal):
            require(nonempty(claim['uncertainty_reason']), 'Unresolved judgment needs a reason')
        citations = claim['source_citations']
        require(isinstance(citations, list), 'Expected source citations')
        if claim['claim_status'] in ('supported', 'contradicted') or temporal in ('supported', 'contradicted'):
            require(bool(citations), 'Determinate evidence-based judgment needs source citations')
        for c in citations:
            cite(c, evidence)
    unique_claims = deduplicate(claims, ('claim_status', 'temporal_relation', 'temporal_status', 'behavior_level'))
    findings = by_id(annotation['findings'], 'finding_id')
    for finding in findings.values():
        require(finding.get('role') in policy['review_finding_roles'] and finding.get('support_status') in SUPPORT
                and nonempty(finding.get('rationale')), 'Invalid finding judgment')
        references(finding.get('claim_ids'), claims, non_empty=True)
        if finding['support_status'] == 'unresolved':
            require(nonempty(finding.get('uncertainty_reason')), 'Unresolved finding needs a reason')
        if finding['support_status'] in ('supported', 'contradicted'):
            require(any(claims[i]['source_citations'] for i in finding['claim_ids']), 'Finding lacks cited evidence')
    unique_findings = deduplicate(findings, ('role', 'support_status'))
    checkpoints = by_id(criteria['checkpoints'], 'checkpoint_id')
    coverage = by_id(annotation['coverage'], 'checkpoint_id')
    require(set(coverage) == set(checkpoints), 'Every checkpoint requires an explicit coverage judgment')
    for identity, item in coverage.items():
        checkpoint = checkpoints[identity]
        require(item.get('status') in COVERAGE and nonempty(item.get('rationale')), 'Invalid coverage judgment')
        applicable = checkpoint['applicability'][method]['applicable']
        require((item['status'] == 'not_applicable') == (not applicable), 'Scope changed after output')
        mapping = item.get('element_claim_ids')
        require(isinstance(mapping, dict) and set(mapping) <= set(checkpoint['required_claim_elements']),
                'Invalid element-to-claim mapping')
        for ids in mapping.values():
            references(ids, claims, non_empty=True)
        if item['status'] == 'captured':
            require(set(mapping) == set(checkpoint['required_claim_elements']), 'Capture lacks required elements')
            require(all(claims[i]['claim_status'] == 'supported' for ids in mapping.values() for i in ids),
                    'Unsupported claims cannot establish capture')
    action = annotation['action']
    require(isinstance(action, dict) and action.get('status') in policy['action_statuses']
            and nonempty(action.get('rationale')), 'Explicit action judgment or non-applicability required')
    references(action.get('claim_ids'), claims, non_empty=action['status'] != 'not_applicable')
    if action['status'] == 'unresolved':
        require(nonempty(action.get('uncertainty_reason')), 'Unresolved action needs a reason')
    if method == 'guarddog-local-source':
        require(action['status'] == 'not_applicable', 'Do not invent a GuardDog recommendation score')
    adverse = [f['support_status'] for f in unique_findings if f['role'] == 'adverse_alert']
    metric = dict(
        risk_capture=coverage_metrics([c['status'] for i, c in coverage.items()
                                      if checkpoints[i]['kind'] == 'risk_checkpoint']),
        context_coverage=coverage_metrics([c['status'] for i, c in coverage.items()
                                          if checkpoints[i]['kind'] == 'context_item']),
        supported_alert_precision=support_metrics(adverse),
        unwarranted_alert_burden=sum(s in ('contradicted', 'unsupported') for s in adverse),
        claim_support=support_metrics([c['claim_status'] for c in unique_claims]),
        temporal_accuracy=support_metrics([c['temporal_status'] for c in unique_claims
                                           if c['temporal_status'] != 'not_applicable']),
        action_status=action['status'], unique_claims=len(unique_claims),
        unique_findings=len(unique_findings))
    result.update(metrics=metric, checkpoint_statuses={i: c['status'] for i, c in coverage.items()})
    return result


def score(packet_path, packet_hash, annotation_path, annotation_hash, output):
    packet = load_pinned(packet_path, packet_hash)
    require(packet.get('purpose') == 'development_only' and packet.get('main_results') is False
            and packet.get('repetition') == 0, 'Main/repeated-case scoring is not implemented')
    require(packet['implementations'] == implementations(), 'Scoring implementation changed')
    criteria, evidence, policy = (packet[k] for k in ('criteria', 'evidence', 'policy'))
    checkpoints = validate_criteria(criteria, evidence, policy)
    annotation = load_pinned(annotation_path, annotation_hash)
    require(annotation.get('purpose') == 'development_only' and annotation.get('schema_version') == 1
            and annotation['packet_sha256'] == packet_hash, 'Annotation belongs to another packet')
    require(set(annotation['methods']) == set(packet['methods']) == set(METHODS), 'Method inventory differs')
    reports = {m: score_method(m, packet['methods'][m], annotation['methods'][m], criteria, evidence, policy)
               for m in METHODS}
    paired = all(r['acquisition_status'] == 'complete' and r['review_status'] == 'complete'
                 for r in reports.values())
    common = [i for i, c in checkpoints.items() if c['kind'] == 'risk_checkpoint'
              and all(c['applicability'][m]['applicable'] for m in METHODS)]
    result = dict(schema_version=1, purpose='development_only', main_results=False,
                  packet_sha256=packet_hash, annotation_sha256=annotation_hash,
                  policy_sha256=packet['policy_sha256'], criteria_sha256=packet['criteria_sha256'],
                  case_id=criteria['case']['case_id'], stratum=criteria['case']['stratum'],
                  campaign_or_package_group=criteria['case']['campaign_or_package_group'],
                  methods=reports, paired_quality_available=paired,
                  paired_common_risk_capture={m: coverage_metrics([reports[m]['checkpoint_statuses'][i] for i in common])
                                              for m in METHODS} if paired else None,
                  availability={m: dict(scheduled_initial_conditions=1,
                                        completed_conditions=int(r['acquisition_status'] == 'complete'),
                                        fully_assessed_conditions=int(r['metrics'] is not None))
                                for m, r in reports.items()},
                  semantic_judgments='supplied_annotations_not_automatically_validated',
                  independent_adjudication_claimed=False, api_calls=0, target_execution=False)
    artifacts.write_json(output, result)  # Exclusive: never replace a prior assessment.
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    prep = commands.add_parser('prepare-development')
    for name in ('bundle', 'criteria', 'policy'):
        prep.add_argument('--' + name, type=Path, required=True)
        prep.add_argument('--' + name + '-sha256', required=True)
    prep.add_argument('--llm-run', type=Path)
    prep.add_argument('--guarddog-run', type=Path)
    prep.add_argument('--guarddog-manifest-sha256')
    prep.add_argument('--output', type=Path, required=True)
    scoring = commands.add_parser('score-development')
    for name in ('packet', 'annotation'):
        scoring.add_argument('--' + name, type=Path, required=True)
        scoring.add_argument('--' + name + '-sha256', required=True)
    scoring.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.action == 'prepare-development':
            result = prepare(args.bundle, args.bundle_sha256, args.criteria, args.criteria_sha256,
                             args.policy, args.policy_sha256, args.output, llm_run=args.llm_run,
                             guarddog_run=args.guarddog_run, guarddog_manifest_hash=args.guarddog_manifest_sha256)
        else:
            result = score(args.packet, args.packet_sha256, args.annotation, args.annotation_sha256, args.output)
    except (ValueError, OSError, TypeError, KeyError) as error:
        raise SystemExit('Scoring validation failed (' + type(error).__name__ + ')') from None
    print(artifacts.canonical(result).decode())


if __name__ == '__main__':
    main()
