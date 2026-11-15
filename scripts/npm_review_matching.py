#!/usr/bin/env python3
"""Outcome-independent group/contrast selection preview, never execution approval."""
import argparse
from collections import defaultdict
import hashlib
import json
import math
from pathlib import Path

from npm_review_readiness import blockers, STRATA

ENTRIES = {'install', 'import', 'explicit_call', 'cli'}
TEMPORAL = {'introduced', 'modified', 'pre_existing'}


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _validate_matching(row):
    for field, minimum in [('paired_utf8_bytes', 1), ('changed_text_bytes', 0)]:
        if type(row.get(field)) is not int or row[field] < minimum:
            raise ValueError('Invalid source-size field: ' + field)
    review = row.get('matching_review', {})
    if (not isinstance(review, dict) or review.get('status') != 'verified' or not _text(review.get('rationale'))
            or not isinstance(review.get('evidence_refs'), list)
            or not review['evidence_refs'] or not all(map(_text, review['evidence_refs']))):
        raise ValueError('Matching requires a source-supported review record')
    if row['stratum'] != STRATA[2]:
        if (not _text(row.get('primary_capability')) or row.get('entry') not in ENTRIES
                or row.get('capability_change') not in TEMPORAL):
            raise ValueError('Harmful/legitimate candidates need primary capability, entry and temporal fields')


def _rank(harmful, control, legitimate):
    mismatches = tuple(int(harmful[key] != control[key])
                       for key in ('primary_capability', 'entry', 'capability_change')) if legitimate else ()
    return (*mismatches,
            abs(math.log2(harmful['paired_utf8_bytes']) - math.log2(control['paired_utf8_bytes'])),
            abs(math.log2(1 + harmful['changed_text_bytes']) - math.log2(1 + control['changed_text_bytes'])),
            control['selection_key'])


def contrast_fingerprint(row):
    """Bind pair review to versions, primary criterion and source-review pointers.

    This is a metadata revision guard, not authentication of cited source bytes.
    Gate progress, outcomes, sizes and grouping do not define pair suitability.
    """
    fields = ('candidate_id', 'package', 'base_version', 'head_version',
              'selection_key', 'primary_capability', 'entry', 'capability_change',
              'source_review_record', 'matching_alignment_record',
              'matching_review', 'incident_review_record')
    raw = json.dumps({k: row.get(k) for k in fields}, sort_keys=True,
                     separators=(',', ':'), ensure_ascii=False).encode()
    return hashlib.sha256(raw).hexdigest()


def _contrast_reviews(rows, reviews):
    if reviews is None:
        return {}
    if not isinstance(reviews, list):
        raise ValueError('Contrast reviews must be a list')
    by_id = {r['candidate_id']: r for r in rows}
    result = {}
    for review in reviews:
        if not isinstance(review, dict):
            raise ValueError('Malformed contrast review')
        ids = (review.get('harmful_id'), review.get('control_id'))
        if not all(_text(v) and v in by_id for v in ids) or ids in result:
            raise ValueError('Unknown or duplicate contrast pair')
        h, c = (by_id[v] for v in ids)
        if ((h.get('stratum') or h.get('proposed_stratum')) != STRATA[0]
                or (c.get('stratum') or c.get('proposed_stratum')) != STRATA[1]):
            raise ValueError('Contrast review requires harmful and legitimate-use roles')
        if any(review.get(k + '_fingerprint') != contrast_fingerprint(r)
               for k, r in [('harmful', h), ('control', c)]):
            raise ValueError('Stale contrast review: criterion or version changed')
        if (review.get('decision') not in ('suitable', 'unsuitable', 'pending')
                or not _text(review.get('rationale'))
                or not isinstance(review.get('evidence_refs'), list)
                or not review['evidence_refs'] or not all(map(_text, review['evidence_refs']))
                or not isinstance(review.get('limitations'), list)
                or not all(map(_text, review['limitations']))):
            raise ValueError('Contrast review needs a decision, rationale, evidence and limitations')
        result[ids] = review
    return result


def group_contrast_preview(rows, *, frame_closed=False, contrast_reviews=None):
    """Require a reviewed closed ledger; return a reproducible preview, not a freeze.

    Evidence references are mandatory audit pointers, not automatic verification
    of their contents. Campaign grouping must already account for overlapping
    dependencies/payloads. There is deliberately no inferred independence or cap.
    """
    ids, pairs = set(), set()
    eligible, pending = [], []
    exclusions = []
    for row in rows:
        cid = row['candidate_id']
        if not _text(cid) or cid in ids:
            raise ValueError('Missing or duplicate candidate ID')
        ids.add(cid)
        blockers(row)
        if row['decision'] == 'excluded':
            exclusions.append({'candidate_id': cid, 'reason': row['exclusion_reason']})
            continue
        pair = (row['package'], row['base_version'], row['head_version'])
        if pair in pairs:
            raise ValueError('Duplicate canonical package/version pair')
        pairs.add(pair)
        if row['decision'] == 'pending':
            pending.append(cid)
            continue
        if not _text(row.get('group_id')):
            raise ValueError('Missing reviewed group ID')
        _validate_matching(row)
        eligible.append(row)
    reviews = _contrast_reviews(rows, contrast_reviews)
    result = {'schema_version': 2, 'method': 'group_contrast_v2_reviewed_pairs', 'ready': False,
              'execution_authorized': False, 'protocol_frozen': False,
              'selected': [], 'contrasts': [], 'counts': None,
              'exclusions': sorted(exclusions, key=lambda x: x['candidate_id']),
              'pending': sorted(pending), 'not_selected': []}
    if pending:
        return dict(result, reason='candidate_review_incomplete')
    if frame_closed is not True:
        return dict(result, reason='candidate_frame_not_closed')
    by_group = defaultdict(list)
    package_group = {}
    for row in eligible:
        if row['stratum'] == STRATA[0]:
            group = package_group.setdefault(row['package'], row['group_id'])
            if group != row['group_id']:
                raise ValueError('One harmful package cannot count as multiple independent groups')
            by_group[row['group_id']].append(row)
    harmful = []
    for group, members in sorted(by_group.items()):
        members.sort(key=lambda x: x['selection_key'])
        harmful.append(members[0])
        for alternative in members[1:]:
            result['not_selected'].append({'candidate_id': alternative['candidate_id'],
                'reason': 'same_harmful_group', 'representative': members[0]['candidate_id']})
    harmful.sort(key=lambda x: x['selection_key'])
    if not harmful:
        return dict(result, reason='no_eligible_harmful_groups')
    used_packages = {r['package'] for r in harmful}
    used_groups = {r['group_id'] for r in harmful}
    # Review the whole potentially available pair pool before greedy allocation.
    # Do not allow earlier assignments to hide unresolved later pair reviews.
    incomplete = []
    rejected = []
    for harm in harmful:
        for control in eligible:
            if (control['stratum'] != STRATA[1] or control['package'] in used_packages
                    or control['group_id'] in used_groups):
                continue
            key = (harm['candidate_id'], control['candidate_id'])
            review = reviews.get(key)
            if review is None or review['decision'] == 'pending':
                incomplete.append({'harmful_id': key[0], 'control_id': key[1],
                                   'reason': 'missing_review' if review is None else 'pending_review'})
            elif review['decision'] == 'unsuitable':
                rejected.append(review)
    result['unsuitable_contrasts'] = sorted(rejected, key=lambda r: (r['harmful_id'], r['control_id']))
    if incomplete:
        return dict(result, reason='contrast_suitability_review_incomplete',
                    pending_contrasts=sorted(incomplete, key=lambda r: (r['harmful_id'], r['control_id'])))
    selected = list(harmful)
    contrasts = {r['candidate_id']: {'harmful': r['candidate_id'], 'group_id': r['group_id']} for r in harmful}
    # Complete legitimate-use matching before allocating any routine controls.
    for label, stratum in [('legitimate', STRATA[1]), ('routine', STRATA[2])]:
        for harm in harmful:
            available = [r for r in eligible if r['stratum'] == stratum
                         and r['package'] not in used_packages and r['group_id'] not in used_groups]
            if label == 'legitimate':
                available = [r for r in available if reviews[(harm['candidate_id'], r['candidate_id'])]['decision'] == 'suitable']
            if not available:
                contrasts[harm['candidate_id']][label] = {'candidate_id': None,
                    'reason': ('no_suitable_unused_eligible_control' if label == 'legitimate' else 'no_unused_eligible_control'), 'rank': None}
                continue
            chosen = min(available, key=lambda r: _rank(harm, r, label == 'legitimate'))
            rank = _rank(harm, chosen, label == 'legitimate')
            contrasts[harm['candidate_id']][label] = {'candidate_id': chosen['candidate_id'],
                'rank': list(rank), 'imperfect_capability_entry_or_temporal_match':
                bool(any(rank[:3])) if label == 'legitimate' else None,
                'rationale': chosen['matching_review']['rationale']}
            if label == 'legitimate':
                contrasts[harm['candidate_id']][label]['suitability_review'] = reviews[(harm['candidate_id'], chosen['candidate_id'])]
            selected.append(chosen)
            used_packages.add(chosen['package'])
            used_groups.add(chosen['group_id'])
    selected_ids = {r['candidate_id'] for r in selected}
    for row in eligible:
        if row['stratum'] != STRATA[0] and row['candidate_id'] not in selected_ids:
            reason = ('package_or_group_already_used' if row['package'] in used_packages or row['group_id'] in used_groups
                      else 'not_allocated_after_suitability_and_rank')
            result['not_selected'].append({'candidate_id': row['candidate_id'], 'reason': reason})
    counts = {name: sum(r['stratum'] == stratum for r in selected)
              for name, stratum in zip(('G', 'C', 'R'), STRATA)}
    counts['N'] = sum(counts.values())
    result.update(ready=True, reason=None, counts=counts,
        complete_matching=counts['G'] == counts['C'] == counts['R'],
        selected=[r['candidate_id'] for r in selected],
        contrasts=[contrasts[r['candidate_id']] for r in harmful])
    result['not_selected'].sort(key=lambda x: x['candidate_id'])
    return result


def unresolved_recent_reports(queue):
    """Keep missing-pair reports visible while honoring explicit access exclusions."""
    missing = queue.get('recent_report_rows_without_acquired_pairs', [])
    exclusions = queue.get('recent_report_exclusions', {})
    if (not isinstance(missing, list) or not all(map(_text, missing))
            or len(set(missing)) != len(missing) or not isinstance(exclusions, dict)):
        raise ValueError('Malformed recent-report closure records')
    if not set(exclusions) <= set(missing) or not all(map(_text, exclusions.values())):
        raise ValueError('Recent-report exclusions need known IDs and explicit reasons')
    unresolved = sorted(set(missing) - set(exclusions))
    if ('unresolved_recent_report_ids' in queue
            and queue['unresolved_recent_report_ids'] != unresolved):
        raise ValueError('Unresolved recent-report list disagrees with decisions')
    return unresolved


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--queue', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--contrast-reviews', type=Path, help='Saved pair-review JSON with a records list')
    args = parser.parse_args()
    raw = args.queue.read_bytes()
    queue = json.loads(raw)
    unresolved = unresolved_recent_reports(queue)
    if queue.get('frame_closed') is True and unresolved:
        raise ValueError('Resolve missing-pair report decisions before closing the frame')
    review_raw = args.contrast_reviews.read_bytes() if args.contrast_reviews else None
    reviews = json.loads(review_raw)['records'] if review_raw is not None else None
    preview = group_contrast_preview(queue['cases'], frame_closed=queue.get('frame_closed', False), contrast_reviews=reviews)
    preview['contrast_reviews_sha256'] = hashlib.sha256(review_raw).hexdigest() if review_raw is not None else None
    preview['unresolved_recent_report_ids'] = unresolved
    preview['queue_sha256'] = hashlib.sha256(raw).hexdigest()
    with args.output.open('x') as f:
        json.dump(preview, f, indent=2, sort_keys=True)
        f.write('\n')
    print(json.dumps({'ready': preview['ready'], 'reason': preview['reason'], 'counts': preview['counts']}))
