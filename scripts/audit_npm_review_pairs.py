#!/usr/bin/env python3
"""Audit candidate pairs without running packages, detectors, or model calls.

This is an out-of-band source inventory, not a risk extractor or model input.
Exact changed-file overlap creates review leads, never campaign assignments.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import zipfile


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def safe_relative(value):
    path = PurePosixPath(value)
    if (not value or path.is_absolute() or any(p in ('', '.', '..') for p in value.split('/'))
            or '\\' in value or ':' in value):
        raise ValueError('Unsafe relative path')
    return path


def verified(raw, record):
    if digest(raw) != record['sha256'] or len(raw) != record['bytes']:
        raise ValueError('Source bytes differ from inventory')
    return raw


def text_status(raw):
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError:
        return 'non_utf8'
    if '\x00' in text:
        return 'contains_nul'
    return 'utf8_text'


def compare_files(base, head):
    """Inputs are verified byte maps; preserve every file including binary data."""
    rows = []
    for path in sorted(set(base) | set(head)):
        safe_relative(path)
        before, after = base.get(path), head.get(path)
        change = ('added' if before is None else 'removed' if after is None
                  else 'unchanged' if before == after else 'modified')
        row = {'path': path, 'change': change}
        for state, raw in [('base', before), ('head', after)]:
            row[state] = None if raw is None else {
                'bytes': len(raw), 'sha256': digest(raw), 'text_status': text_status(raw)}
        rows.append(row)
    return rows


def summarize(files):
    states = {}
    for state in ('base', 'head'):
        records = [r[state] for r in files if r[state] is not None]
        states[state] = {
            'files': len(records), 'bytes': sum(r['bytes'] for r in records),
            'utf8_text_bytes': sum(r['bytes'] for r in records if r['text_status'] == 'utf8_text'),
            'non_text_files': sum(r['text_status'] != 'utf8_text' for r in records)}
    return {'states': states, 'changes': {k: sum(r['change'] == k for r in files)
            for k in ('added', 'removed', 'modified', 'unchanged')}}


def read_disk_state(root, record):
    inventory_path = root / safe_relative(record['inventory_path'])
    if inventory_path.is_symlink():
        raise ValueError('Symlink inventory')
    raw = inventory_path.read_bytes()
    if digest(raw) != record['inventory_sha256']:
        raise ValueError('Inventory changed')
    inventory = json.loads(raw)['files']
    directory = root / safe_relative(record['extracted_path'])
    if directory.is_symlink():
        raise ValueError('Symlink source directory')
    actual = set()
    for path in directory.rglob('*'):
        if path.is_symlink():
            raise ValueError('Symlink in source directory')
        if path.is_file():
            actual.add(path.relative_to(directory).as_posix())
    if actual != set(inventory):
        raise ValueError('Source file set changed')
    return {name: verified((directory / safe_relative(name)).read_bytes(), entry)
            for name, entry in inventory.items()}


def pair_record(frame, package, versions, files, identity_verified):
    return {'frame': frame, 'package': package, 'versions': versions,
            'identity_verified': identity_verified, 'selected': False,
            'stratum': None, 'campaign': None, 'criteria_status': 'pending',
            **summarize(files), 'files': files}


def exact_overlap_leads(pairs):
    by_hash = {}
    suffixes = {'.js', '.cjs', '.mjs', '.ts', '.sh', '.bat', '.ps1'}
    for pair in pairs:
        if pair['frame'] != 'raid2025_known_update':
            continue
        for row in pair['files']:
            head = row['head']
            if (row['change'] not in ('added', 'modified') or head is None
                    or head['bytes'] < 64 or PurePosixPath(row['path']).suffix not in suffixes):
                continue
            by_hash.setdefault(head['sha256'], []).append({
                'package': pair['package'], 'path': row['path'], 'bytes': head['bytes']})
    return [{'sha256': sha, 'occurrences': rows, 'campaign_inference': 'not_established'}
            for sha, rows in sorted(by_hash.items()) if len({r['package'] for r in rows}) > 1]


def audit(root):
    root = Path(root)
    normal_path = root / 'verified-source-inventory.json'
    raid_path = root / 'raid/source-inventory-v2.json'
    normal, raid = json.loads(normal_path.read_bytes()), json.loads(raid_path.read_bytes())
    by_package = {}
    for row in normal['records']:
        by_package.setdefault(row['package'], {})[row['state']] = row
    pairs, unavailable = [], []
    for name, states in sorted(by_package.items()):
        if set(states) != {'base', 'head'} or any(r['status'] != 'inspected' for r in states.values()):
            unavailable.append({'frame': 'popularity', 'package': name, 'reason': 'source_pair_incomplete'})
            continue
        base, head = (read_disk_state(root, states[s]) for s in ('base', 'head'))
        versions = {s: states[s]['version'] for s in ('base', 'head')}
        for state, content in [('base', base), ('head', head)]:
            pkg = json.loads(content['package.json'])
            if pkg.get('name') != name or pkg.get('version') != versions[state]:
                raise ValueError('Package identity changed')
        pairs.append(pair_record('popularity', name, versions, compare_files(base, head), True))
    archive = (root / 'raid/malicious_updates.zip').read_bytes()
    if digest(archive) != raid['archive_sha256']:
        raise ValueError('RAID archive changed')
    with zipfile.ZipFile(io.BytesIO(archive)) as outer:
        nested = outer.read('m_samples.zip')
    if digest(nested) != raid['nested_archive_sha256']:
        raise ValueError('Nested archive changed')
    with zipfile.ZipFile(io.BytesIO(nested)) as inner:
        for update in raid['updates']:
            name = update['base'].split('/')[1]
            if not update['source_pair_present']:
                unavailable.append({'frame': 'raid2025_known_update', 'package': name,
                                    'reason': 'source_pair_incomplete'})
                continue
            contents = {}
            for state in ('base', 'head'):
                key = update[state]
                prefix = update['states'][state]['package_json']['archive_prefix']
                content = {}
                for name_in_archive, record in raid['inventory'][key].items():
                    safe_relative(name_in_archive)
                    if not name_in_archive.startswith(prefix):
                        raise ValueError('Unexpected archive wrapper')
                    relative = name_in_archive[len(prefix):]
                    safe_relative(relative)
                    content[relative] = verified(inner.read(key + '/' + name_in_archive), record)
                contents[state] = content
            pairs.append(pair_record('raid2025_known_update', name,
                         {s: update[s].rsplit('@', 1)[1] for s in ('base', 'head')},
                         compare_files(contents['base'], contents['head']),
                         update['identity_matches_paths']))
    return {
        'schema_version': 1, 'purpose': 'out_of_band_candidate_coverage_audit',
        'target_code_executed': False, 'model_calls': 0, 'detector_runs': 0,
        'source_manifest_sha256': {normal_path.name: digest(normal_path.read_bytes()),
                                   raid_path.name: digest(raid_path.read_bytes())},
        'input_scope_frozen': False, 'token_screen_performed': False,
        'limitations': [
            'UTF-8 byte counts are not model token counts or account quota checks.',
            'No binary or non-UTF-8 content is silently counted as readable text.',
            'Exact changed-file overlap is a review lead, not campaign attribution.',
            'No base or head is labelled safe or harmful by this inventory.',
            'External dependency source and downloaded runtime payloads are not included.'],
        'pairs': pairs, 'unavailable': unavailable,
        'exact_changed_file_overlap_leads': exact_overlap_leads(pairs)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit('Output exists; do not overwrite prior audits')
    result = audit(args.root)
    with args.output.open('x') as stream:
        json.dump(result, stream, indent=2, sort_keys=True)
        stream.write('\n')
    print(json.dumps({'pairs_audited': len(result['pairs']),
                      'unavailable_pairs': len(result['unavailable']),
                      'overlap_leads': len(result['exact_changed_file_overlap_leads'])}))
