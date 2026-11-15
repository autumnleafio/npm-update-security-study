"""Strict SemVer/OSV metadata screening, not a maliciousness verdict or scanner.

References: https://semver.org/ and https://ossf.github.io/osv-schema/
Unknown syntax is unresolved, never silently interpreted as unaffected.
"""
import re

VERSION = re.compile(r'(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)'
                     r'(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?'
                     r'(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?')
ZERO = (-1,)


def semver_key(version):
    if not isinstance(version, str) or not (match := VERSION.fullmatch(version)):
        raise ValueError('Not a strict SemVer version')
    pre = match[4]
    parts = []
    for identifier in pre.split('.') if pre is not None else ():
        if identifier.isdigit():
            if len(identifier) > 1 and identifier[0] == '0':
                raise ValueError('Numeric prerelease identifier has a leading zero')
            parts.append((0, int(identifier)))
        else:
            parts.append((1, identifier))
    return (*map(int, match.groups()[:3]), int(pre is None), tuple(parts))


def compile_range(record):
    if record.get('type') != 'SEMVER':
        raise ValueError('Unsupported range type')
    events = record.get('events')
    if not isinstance(events, list) or not events:
        raise ValueError('Missing range events')
    timeline, limits, kinds = [], [], set()
    for event in events:
        if not isinstance(event, dict) or len(event) != 1:
            raise ValueError('Each range event must have one field')
        kind, version = next(iter(event.items()))
        if kind not in {'introduced', 'fixed', 'last_affected', 'limit'}:
            raise ValueError('Unsupported range event')
        key = None if kind == 'limit' and version == '*' else (
            ZERO if kind == 'introduced' and version == '0' else semver_key(version))
        kinds.add(kind)
        if kind == 'limit':
            limits.append(key)
        else:
            timeline.append((key, kind))
    if 'introduced' not in kinds or {'fixed', 'last_affected'} <= kinds:
        raise ValueError('Invalid introduction/end event combination')
    by_key = {}
    for key, kind in timeline:
        if key in by_key and by_key[key] != kind:
            raise ValueError('Ambiguous coincident status events')
        by_key[key] = kind
    return sorted(set(timeline)), limits


def in_range(key, compiled):
    timeline, limits = compiled
    if limits and not any(limit is None or key < limit for limit in limits):
        return False
    affected = False
    for boundary, kind in timeline:
        if kind == 'introduced' and key >= boundary:
            affected = True
        elif kind == 'fixed' and key >= boundary:
            affected = False
        elif kind == 'last_affected' and key > boundary:
            affected = False
    return affected


def resolve_report(report, published_versions):
    """Resolve the union literally; retain narrower and universal matches separately."""
    if not isinstance(published_versions, dict):
        raise ValueError('Registry versions must be a mapping')
    parsed, unresolved_versions = {}, []
    for version in published_versions:
        try:
            parsed[version] = semver_key(version)
        except ValueError:
            unresolved_versions.append(version)
    explicit = set(report.get('versions', ())) & published_versions.keys()
    matched, nonzero, range_records, errors = set(), set(), [], []
    universal = []
    for index, record in enumerate(report.get('ranges', ())):
        try:
            compiled = compile_range(record)
        except (ValueError, AttributeError, TypeError) as exc:
            errors.append({'range_index': index, 'error': str(exc)})
            continue
        hits = {version for version, key in parsed.items() if in_range(key, compiled)}
        matched.update(hits)
        has_nonzero = any(e.get('introduced') not in (None, '0') for e in record['events'])
        if has_nonzero:
            nonzero.update(hits)
        timeline, limits = compiled
        is_universal = timeline == [(ZERO, 'introduced')] and (not limits or None in limits)
        if is_universal:
            universal.append(index)
        range_records.append({'range_index': index, 'retained_matches': sorted(hits),
                              'nonzero_introduction': has_nonzero, 'all_versions_range': is_universal})
    union = matched | explicit
    # Explicit matches are exact strings; non-SemVer versions cannot silently be
    # ruled out of an otherwise supplied SEMVER range.
    complete = not errors and not unresolved_versions
    return {'explicit_versions_retained': sorted(explicit), 'range_union_retained': sorted(matched),
            'reported_union_retained': sorted(union), 'nonzero_range_retained': sorted(nonzero),
            'universal_range_indexes': universal, 'range_records': range_records,
            'unresolved_versions': sorted(unresolved_versions), 'range_errors': errors,
            'range_evaluation_complete_for_snapshot': complete,
            'no_reported_match_in_snapshot': not union if complete else None,
            'maliciousness_verified': False, 'clean_predecessor_verified': False}
