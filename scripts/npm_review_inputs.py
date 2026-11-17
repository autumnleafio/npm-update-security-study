#!/usr/bin/env python3
"""Prepare non-executable candidate source inputs, bound to existing offline case evidence."""
import argparse
import difflib
import json
from pathlib import Path
import re

import npm_review_openai as artifacts
import npm_review_readiness as readiness

FILES = ('protocol.json', 'evidence.json', 'input.txt', 'request.json',
         'token-request.json', 'citation-map.json', 'audit.json')


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def read(path, expected=None):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), 'Expected regular input file')
    raw = path.read_bytes()
    require(expected is None or artifacts.digest(raw) == expected, 'Input artifact identity changed')
    return json.loads(raw)


def implementations():
    return {name: artifacts.digest((Path(__file__).parent / name).read_bytes()) for name in
            ('npm_review_inputs.py', 'npm_review_openai.py', 'npm_review_readiness.py')}


def protocol_valid(protocol):
    require(protocol.get('schema_version') == 1 and protocol.get('status') == 'candidate_not_frozen'
            and protocol.get('purpose') == 'source_input_preparation_not_generation', 'Expected candidate input protocol')
    require(isinstance(protocol.get('model'), str) and re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._-]{0,99}', protocol['model']),
            'Invalid model identifier')
    require(protocol.get('reasoning_effort') in ('low', 'medium', 'high', 'xhigh', 'max'), 'Invalid reasoning setting')
    artifacts.integer(protocol.get('max_output_tokens'), 16, 128000)
    require(isinstance(protocol.get('instructions'), str) and protocol['instructions'].strip(), 'Prompt required')
    require(protocol.get('scope') == 'all_collected_root_files_utf8_text_with_explicit_non_text_omissions'
            and protocol.get('identity_display') == 'neutral_wrapper_aliases_original_source_names_retained'
            and protocol.get('source_line_view') == 'numbered_splitlines_keepends_reversible_original_text',
            'Unsupported source presentation policy')


def pointer(value, address):
    require(isinstance(address, str) and (address == '' or address.startswith('/')), 'Invalid JSON pointer')
    if address:
        for token in address[1:].split('/'):
            token = token.replace('~1', '/').replace('~0', '~')
            value = value[int(token)] if isinstance(value, list) else value[token]
    return value


def aliases(row):
    return dict(case='case-' + row['selection_key'][:24],
                package='package-' + artifacts.digest(artifacts.canonical([readiness.SEED, row['package']]))[:24])


def render(evidence, labels):
    chunks, positions, offset = [], [], 0
    def append(text):
        nonlocal offset
        chunks.append(text)
        offset += len(text)
    append(f"CASE {labels['case']} PACKAGE {labels['package']}\n")
    append('Static package-root evidence. No target execution or runtime observation.\n')
    append('Wrapper aliases do not hide identities present in source. Uncollected dependencies remain unknown.\n')
    for state in ('base', 'head'):
        append(f'\nSTATE {state} VERSION {json.dumps(evidence[state]["version"])}\n')
        for file in evidence[state]['files']:
            append(f'\nFILE {state}/{json.dumps(file["path"])} SHA256 {file["sha256"]}\n')
            start = offset
            lines = [] if file['text'] is None else file['text'].splitlines(keepends=True)
            if file['text'] is None:
                append(f'CONTENT OMITTED: non-text ({file["bytes"]} bytes); behavior unknown.\n')
            else:
                for number, line in enumerate(lines, 1):
                    append(f'{number}: ' + line)
            end = offset
            append('\nEND FILE\n')
            positions.append(dict(state=state, path=file['path'], sha256=file['sha256'],
                                  bytes=file['bytes'], omission=file['omission'], source_lines=len(lines),
                                  input_character_start=start, input_character_end=end))
    append('\nSOURCE DIFF (ordinary context diff; non-text changes are explicit)\n')
    before, after = ({f['path']: f for f in evidence[state]['files']} for state in ('base', 'head'))
    for path in sorted(before.keys() | after.keys()):
        a, b = before.get(path), after.get(path)
        if a and b and a['sha256'] == b['sha256']:
            continue
        if any(f and f['text'] is None for f in (a, b)):
            append('NON-TEXT CHANGE ' + json.dumps(path) + '\n')
            continue
        for line in difflib.unified_diff((a['text'] if a else '').splitlines(keepends=True),
                                         (b['text'] if b else '').splitlines(keepends=True),
                                         fromfile='base/' + path, tofile='head/' + path, lineterm='\n'):
            append(line)
            if not line.endswith('\n'):
                append('\n\\ No newline at end of source/diff line\n')
    return ''.join(chunks), positions


def check_evidence(evidence):
    for state in ('base', 'head'):
        require(isinstance(evidence[state]['files'], list), 'Invalid evidence files')
        names = set()
        for file in evidence[state]['files']:
            require(file['path'] not in names, 'Duplicate evidence path')
            names.add(file['path'])
            if file['text'] is not None:
                raw = file['text'].encode('utf-8')
                require(artifacts.digest(raw) == file['sha256'] and len(raw) == file['bytes']
                        and file['omission'] is None, 'Original text integrity differs')
            else:
                require(file['omission'] == 'non_text_content', 'Missing explicit omission')


def make_request(protocol, text):
    return dict(model=protocol['model'], reasoning={'effort': protocol['reasoning_effort']},
                instructions=protocol['instructions'], input=text, max_output_tokens=protocol['max_output_tokens'],
                store=False, stream=False, background=False, truncation='disabled', tools=[])


def prepare(base, head, queue_path, queue_hash, candidate_id, bindings_path, bindings_hash,
            criteria_path, criteria_hash, protocol_path, protocol_hash, output):
    queue = read(queue_path, queue_hash)
    rows = [r for r in queue['cases'] if r['candidate_id'] == candidate_id]
    require(len(rows) == 1, 'Unknown or duplicate candidate')
    row = rows[0]
    require(row['decision'] == 'pending' and readiness.blockers(row) == ['native_input_fit'],
            'Offline case evidence is incomplete; do not bypass source holds')
    require(row.get('selected') is False, 'Candidate preparation does not select cases')
    bindings = read(bindings_path, bindings_hash)
    require(bindings['candidate_id'] == candidate_id and bindings['queue_sha256'] == queue_hash,
            'Source bindings belong to another candidate queue')
    criteria = read(criteria_path, criteria_hash)
    reference = bindings['criteria']
    require(reference['file_sha256'] == criteria_hash, 'Criteria file differs from source binding')
    criterion = pointer(criteria, reference['json_pointer'])
    require(isinstance(criterion, dict) and artifacts.digest(artifacts.canonical(criterion)) == reference['record_sha256'],
            'Criteria record differs')
    require(reference['package'] == row['package'], 'Criteria package differs')
    protocol = read(protocol_path, protocol_hash)
    protocol_valid(protocol)
    evidence = {state: artifacts.inventory(path) for state, path in (('base', base), ('head', head))}
    for state in ('base', 'head'):
        actual = {f['path']: {'sha256': f['sha256'], 'bytes': f['bytes']} for f in evidence[state]['files']}
        require(actual == bindings['states'][state]['files'], 'Source bytes or complete file inventory changed')
        require(evidence[state]['name'] == row['package'] and evidence[state]['version'] == row[state + '_version'],
                'Source package/version differs from queue')
    check_evidence(evidence)
    labels = aliases(row)
    text, positions = render(evidence, labels)
    request = make_request(protocol, text)
    token_request = {k: request[k] for k in ('model', 'instructions', 'input', 'reasoning')}
    audit = dict(candidate=row, queue_sha256=queue_hash, bindings_sha256=bindings_hash,
                 bindings=bindings, criteria_file_sha256=criteria_hash, criteria_record=criterion,
                 criteria_status='bounded_source_record_not_final_main_scoring_contract')
    values = {'protocol.json': protocol, 'evidence.json': evidence, 'request.json': request,
              'token-request.json': token_request, 'citation-map.json': dict(aliases=labels, files=positions),
              'audit.json': audit}
    blobs = {name: artifacts.canonical(value) + b'\n' for name, value in values.items()}
    blobs['input.txt'] = text.encode('utf-8')
    manifest = dict(schema_version=1, purpose='candidate_source_input', selected=False, executable=False,
                    protocol_frozen=False, native_input_fit_validated=False, main_execution_authorized=False,
                    aliases=labels, protocol_source_sha256=protocol_hash, implementations=implementations(),
                    files={name: artifacts.digest(blobs[name]) for name in FILES},
                    request_files=['request.json', 'token-request.json'],
                    private_audit_files=['audit.json', 'citation-map.json'],
                    input_utf8_bytes=len(blobs['input.txt']), source_files=len(positions),
                    original_text_bytes=sum(f['bytes'] for s in evidence.values() for f in s['files'] if f['text'] is not None),
                    non_text_files=sum(f['text'] is None for s in evidence.values() for f in s['files']))
    output = Path(output)
    require(not output.is_symlink(), 'Symlink output rejected')
    output.mkdir(parents=True, exist_ok=False)
    for name in FILES:
        artifacts.write(output / name, blobs[name])
    artifacts.write_json(output / 'manifest.json', manifest)
    return dict(bundle_sha256=artifacts.digest((output / 'manifest.json').read_bytes()),
                aliases=labels, input_utf8_bytes=manifest['input_utf8_bytes'],
                source_files=manifest['source_files'], non_text_files=manifest['non_text_files'],
                selected=False, native_input_fit_validated=False, main_execution_authorized=False)


def verify(bundle, expected_hash):
    bundle = Path(bundle)
    require(bundle.is_dir() and not bundle.is_symlink(), 'Expected candidate bundle directory')
    require({p.name for p in bundle.iterdir()} == {*FILES, 'manifest.json'}
            and all(p.is_file() and not p.is_symlink() for p in bundle.iterdir()), 'Unexpected candidate artifacts')
    manifest = read(bundle / 'manifest.json', expected_hash)
    require(manifest['purpose'] == 'candidate_source_input' and manifest['selected'] is False
            and manifest['executable'] is False and manifest['protocol_frozen'] is False
            and manifest['native_input_fit_validated'] is False and manifest['main_execution_authorized'] is False,
            'Candidate bundle cannot be promoted to a main run')
    require(manifest['implementations'] == implementations() and set(manifest['files']) == set(FILES),
            'Input implementation or artifact set changed')
    for name in FILES:
        require(artifacts.digest((bundle / name).read_bytes()) == manifest['files'][name], 'Saved candidate artifact changed')
    protocol, evidence, audit = (read(bundle / name) for name in ('protocol.json', 'evidence.json', 'audit.json'))
    protocol_valid(protocol)
    check_evidence(evidence)
    row, bindings = audit['candidate'], audit['bindings']
    require(row['decision'] == 'pending' and row['selected'] is False
            and readiness.blockers(row) == ['native_input_fit'], 'Saved source holds changed')
    require(bindings['candidate_id'] == row['candidate_id']
            and bindings['queue_sha256'] == audit['queue_sha256']
            and bindings['criteria']['file_sha256'] == audit['criteria_file_sha256']
            and bindings['criteria']['package'] == row['package']
            and bindings['criteria']['record_sha256'] == artifacts.digest(artifacts.canonical(audit['criteria_record'])),
            'Saved source/criteria binding changed')
    for state in ('base', 'head'):
        require({f['path']: {'sha256': f['sha256'], 'bytes': f['bytes']} for f in evidence[state]['files']}
                == bindings['states'][state]['files'], 'Saved evidence differs from source inventory')
        require(evidence[state]['name'] == row['package'] and evidence[state]['version'] == row[state + '_version'],
                'Saved source identity differs')
    labels = aliases(audit['candidate'])
    text, positions = render(evidence, labels)
    require((bundle / 'input.txt').read_bytes() == text.encode('utf-8'), 'Source-to-input rendering changed')
    require(read(bundle / 'citation-map.json') == dict(aliases=labels, files=positions), 'Citation map changed')
    request = make_request(protocol, text)
    require(read(bundle / 'request.json') == request and read(bundle / 'token-request.json') == {
        k: request[k] for k in ('model', 'instructions', 'input', 'reasoning')}, 'Request includes unexpected data or settings')
    require(manifest['aliases'] == labels and manifest['input_utf8_bytes'] == len(text.encode('utf-8')),
            'Saved input metadata differs')
    require(manifest['source_files'] == len(positions)
            and manifest['original_text_bytes'] == sum(f['bytes'] for s in evidence.values() for f in s['files'] if f['text'] is not None)
            and manifest['non_text_files'] == sum(f['text'] is None for s in evidence.values() for f in s['files']),
            'Saved source totals differ')
    return dict(status='verified_candidate_input', selected=False, native_input_fit_validated=False,
                main_execution_authorized=False, input_utf8_bytes=manifest['input_utf8_bytes'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    prep = commands.add_parser('prepare')
    for name in ('queue', 'bindings', 'criteria', 'protocol'):
        prep.add_argument('--' + name, type=Path, required=True)
        prep.add_argument('--' + name + '-sha256', required=True)
    for name in ('base', 'head', 'output'):
        prep.add_argument('--' + name, type=Path, required=True)
    prep.add_argument('--candidate-id', required=True)
    check = commands.add_parser('verify')
    check.add_argument('--bundle', type=Path, required=True)
    check.add_argument('--bundle-sha256', required=True)
    args = parser.parse_args()
    try:
        if args.action == 'prepare':
            result = prepare(args.base, args.head, args.queue, args.queue_sha256, args.candidate_id,
                             args.bindings, args.bindings_sha256, args.criteria, args.criteria_sha256,
                             args.protocol, args.protocol_sha256, args.output)
        else:
            result = verify(args.bundle, args.bundle_sha256)
    except (ValueError, OSError, KeyError, TypeError) as error:
        raise SystemExit('Candidate input validation failed (' + type(error).__name__ + ')') from None
    print(artifacts.canonical(result).decode())


if __name__ == '__main__':
    main()
