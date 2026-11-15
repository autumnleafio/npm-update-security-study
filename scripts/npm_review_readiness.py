#!/usr/bin/env python3
"""Build an outcome-independent case review queue; never authorize execution."""
import argparse
import hashlib
import json
from pathlib import Path

SEED = 'npm-review-20261113'
STRATA = ('documented_harmful_update', 'legitimate_risk_looking_behavior', 'routine_update')
GATES = ('source_identity', 'predecessor_validity', 'incident_or_normal_purpose',
         'campaign_grouping', 'declared_scope', 'criteria', 'native_input_fit',
         'license_and_access')


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def selection_key(package, base, head):
    if not all(isinstance(x, str) and x and '|' not in x for x in (package, base, head)):
        raise ValueError('Selection key requires canonical package and both versions')
    return sha(f'{SEED}|{package}|{base}|{head}'.encode())


def blockers(row):
    if row['decision'] == 'excluded':
        if not row.get('exclusion_reason'):
            raise ValueError('Excluded cases require a reason')
        return []
    if row['decision'] not in ('pending', 'eligible'):
        raise ValueError('Unknown decision')
    checks = row['checks']
    if set(checks) != set(GATES) or any(v not in ('pending', 'verified', 'failed') for v in checks.values()):
        raise ValueError('Incomplete or invalid eligibility checks')
    missing = [name for name in GATES if checks[name] != 'verified']
    if row.get('stratum') not in STRATA:
        missing.append('stratum')
    if not row.get('group_id'):
        missing.append('group_id')
    holds = row.get('review_holds', [])
    if not isinstance(holds, list):
        raise ValueError('Review holds must be a list')
    hold_ids = set()
    for hold in holds:
        if (not isinstance(hold, dict) or not isinstance(hold.get('id'), str)
                or not hold['id'].strip() or hold['id'] in hold_ids
                or hold.get('status') not in ('pending', 'resolved')
                or not isinstance(hold.get('reason'), str) or not hold['reason'].strip()):
            raise ValueError('Invalid or duplicate review hold')
        hold_ids.add(hold['id'])
        if hold['status'] == 'pending':
            missing.append('review_hold:' + hold['id'])
        elif (not isinstance(hold.get('resolution'), str) or not hold['resolution'].strip()
                or not isinstance(hold.get('evidence_refs'), list) or not hold['evidence_refs']
                or any(not isinstance(ref, str) or not ref.strip() for ref in hold['evidence_refs'])):
            raise ValueError('Resolved review holds require rationale and evidence references')
    if row.get('selection_key') != selection_key(row['package'], row['base_version'], row['head_version']):
        raise ValueError('Selection ordering changed')
    if row['decision'] == 'eligible' and missing:
        raise ValueError('Cannot mark unresolved evidence eligible: ' + ', '.join(missing))
    return missing


def selection_preview(rows, target=None):
    """Legacy equal-stratum preview only; no implicit sample-size decision."""
    if target is not None and (type(target) is not int or target <= 0):
        raise ValueError('Target must be a positive integer')
    ids = [r['candidate_id'] for r in rows]
    if len(set(ids)) != len(ids):
        raise ValueError('Duplicate candidate IDs')
    for row in rows:
        blockers(row)
    if target is None:
        return {'ready': False, 'reason': 'group_and_control_sampling_plan_not_frozen',
                'pending_candidates': sum(r['decision'] == 'pending' for r in rows),
                'selected': [], 'exclusions': [], 'execution_authorized': False}
    pending = [r['candidate_id'] for r in rows if r['decision'] == 'pending']
    if pending:
        return {'ready': False, 'reason': 'candidate_review_incomplete', 'pending_candidates': len(pending), 'selected': [], 'exclusions': []}
    selected, exclusions, packages, groups = [], [], set(), set()
    for stratum in STRATA:
        count = 0
        candidates = sorted((r for r in rows if r['decision'] == 'eligible' and r['stratum'] == stratum), key=lambda r: r['selection_key'])
        for row in candidates:
            if row['package'] in packages:
                reason = 'package_already_selected'
            elif row['group_id'] in groups:
                reason = 'campaign_or_group_already_selected'
            elif count >= target:
                reason = 'beyond_planned_stratum_count'
            else:
                selected.append(row['candidate_id'])
                packages.add(row['package']); groups.add(row['group_id']); count += 1
                continue
            exclusions.append({'candidate_id': row['candidate_id'], 'reason': reason})
        if count < target:
            return {'ready': False, 'reason': 'insufficient_eligible_independent_groups', 'stratum': stratum,
                    'available': count, 'required': target, 'selected': [], 'exclusions': exclusions}
    return {'ready': True, 'reason': None, 'selected': selected, 'exclusions': exclusions,
            'execution_authorized': False, 'note': 'Selection preview only; protocol freeze remains separate.'}


def build_queue(progress, audit, campaigns, normal_notes):
    matched = {(p['frame'], p['package']): p for p in audit['pairs']}
    notes = {p['package']: p for p in normal_notes['notes']}
    group_by_package = {p: g['group_id'] for g in campaigns['groups'] for p in g['members']}
    holds = {}
    for hold in campaigns.get('eligibility_holds', []):
        holds.setdefault(hold['package'], []).append(hold['reason'])
    rows = []
    for frame, entries in [('popularity', progress['popular_candidates']), ('raid2025_known_update', progress['reported_harmful_candidates'])]:
        for entry in entries:
            original_name = entry.get('package', entry.get('archive_label'))
            name = entry.get('canonical_package_name') or original_name
            excluded = entry.get('screening_status') == 'excluded'
            if frame == 'popularity':
                base, head = entry.get('base_version'), entry.get('head_version')
            else:
                base, head = (entry[s + '_reference'].rsplit('@', 1)[1] for s in ('base', 'head'))
            key = selection_key(name, base, head) if base and head else None
            row = {'candidate_id': frame + ':' + name, 'frame': frame, 'package': name,
                   'archive_label': original_name, 'base_version': base, 'head_version': head,
                   'selection_key': key, 'decision': 'excluded' if excluded else 'pending',
                   'exclusion_reason': entry.get('screening_reason') if excluded else None,
                   'stratum': None, 'proposed_stratum': None, 'group_id': None,
                   'selected': False, 'checks': {g: 'pending' for g in GATES}, 'notes': []}
            pair = matched.get((frame, original_name))
            if pair:
                row['checks']['source_identity'] = 'verified' if pair['identity_verified'] else 'pending'
                row['paired_utf8_bytes'] = sum(s['utf8_text_bytes'] for s in pair['states'].values())
                row['non_text_files'] = sum(s['non_text_files'] for s in pair['states'].values())
            elif not excluded:
                row['notes'].append('Source pair unavailable; do not equate acquisition failure with a detector miss.')
            if frame == 'raid2025_known_update':
                row['proposed_stratum'] = 'documented_harmful_update'
                if name in group_by_package:
                    row['group_id'] = group_by_package[name]
                    row['notes'].append('Recorded dependence-group constraint exists; complete campaign overlap review remains pending.')
                if not entry['identities_match_archive_paths']:
                    row['notes'].append('Archive identity or scoped-name alias needs corroboration.')
            elif name in notes:
                row['proposed_stratum'] = notes[name]['proposed_stratum']
                row['notes'].append('Source-cited normal-purpose draft exists; it is not a final benign verdict or completed criterion.')
            for reason in holds.get(name, []):
                row['notes'].append('Eligibility hold: ' + reason)
                record = {'id': 'recorded-' + sha(reason.encode())[:16],
                          'status': 'pending', 'reason': reason}
                if record not in row.setdefault('review_holds', []):
                    row['review_holds'].append(record)
            row['remaining_checks'] = blockers(row)
            rows.append(row)
    rows.sort(key=lambda r: (r['frame'], r['selection_key'] is None, r['selection_key'] or '', r['package']))
    return {'schema_version': 1, 'sampling_seed': SEED, 'purpose': 'review_queue_not_frozen_selection',
            'no_model_or_detector_outputs_used': True, 'cases': rows,
            'selection_preview': selection_preview(rows)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ('progress', 'audit', 'campaigns', 'normal-notes', 'output'):
        parser.add_argument('--' + option, type=Path, required=True)
    args = parser.parse_args()
    paths = {k: getattr(args, k) for k in ('progress', 'audit', 'campaigns', 'normal_notes')}
    result = build_queue(**{k: json.loads(p.read_bytes()) for k, p in paths.items()})
    result['input_sha256'] = {k: sha(p.read_bytes()) for k, p in paths.items()}
    with args.output.open('x') as stream:
        json.dump(result, stream, indent=2, sort_keys=True); stream.write('\n')
    print(json.dumps({'candidate_records': len(result['cases']), **result['selection_preview']}))
