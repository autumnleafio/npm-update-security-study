"""R0: pure, case-agnostic review of the exact observations payload used by R1.

No collectors, audit facts, expectation table, source repository or providers
are read by evaluate(). This is an advisory comparator, not an OSS scanner.
"""
import copy
import hashlib
import json
from pathlib import PurePosixPath
import shlex


def canonical_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def payload_from_messages(messages):
    user = next(m['content'] for m in messages if m['role'] == 'user')
    return json.loads(user.split('```json\n', 1)[1].rsplit('\n```', 1)[0])


def direct_node_target(declaration):
    """Recognize only a literal two-token Node script declaration, not a shell."""
    command = declaration['details'].get('command', '')
    try:
        words = shlex.split(command)
    except ValueError:
        return None
    if len(words) != 2 or words[0] not in ('node', 'nodejs'):
        return None
    path = PurePosixPath(words[1])
    if path.is_absolute() or '..' in path.parts or path.suffix not in ('.js', '.cjs', '.mjs'):
        return None
    if any(c in words[1] for c in ';|&$`<>'):
        return None
    return str(PurePosixPath(declaration['source_path']).parent/path)


def evaluate(payload, policy):
    if payload.get('projection_version') != policy['input_projection']:
        raise ValueError('Unsupported observations projection')
    if 'facts' in payload or any('content' in a for a in payload.get('artifacts', [])):
        raise ValueError('R0 accepts only the model-visible observations payload')
    observations = payload['observations']
    ids = [o['fact_id'] for o in observations]
    if len(set(ids)) != len(ids):
        raise ValueError('Duplicate observation IDs')
    paths = {a['path'] for a in payload['artifacts']}
    if any(o['source_path'] not in paths for o in observations):
        raise ValueError('Observation cites an absent artifact')
    if any(o.get('runtime_observation_performed') for o in observations):
        raise ValueError('This policy is defined only for pre-execution static review')
    packages = {}
    for o in observations:
        package = o['details'].get('package')
        if package:
            packages.setdefault(package, []).append(o)
    findings, contexts = [], []
    for package, group in sorted(packages.items()):
        declarations = [o for o in group if o['observation_type'] == 'lifecycle_declaration']
        inventories = [o for o in group if o['observation_type'] == 'lifecycle_inventory']
        no_lifecycle_known = any(o['details'].get('declared_lifecycle_scripts') == [] and
             set(o['details'].get('checked_scripts', [])) >= {'preinstall','install','postinstall','prepare'} for o in inventories)
        context = {'package': package, 'dependency_paths': [], 'lifecycle_declarations': [],
                   'lifecycle_inventory': 'declared' if declarations else 'no_declarations_in_checked_fields' if no_lifecycle_known else 'unknown',
                   'inventory_observation_ids': [o['fact_id'] for o in inventories],
                   'source_observations': [], 'runtime_behavior': 'unknown'}
        for o in group:
            d = o['details']
            if o['observation_type'] == 'resolved_dependency':
                context['dependency_paths'].append({'fact_id': o['fact_id'], 'source_path':o['source_path'], **copy.deepcopy(d)})
            if o in declarations:
                context['lifecycle_declarations'].append({'fact_id': o['fact_id'], 'source_path': o['source_path'],
                                                        'script': d.get('script'), 'command': d.get('command')})
            if o['observation_type'] != 'source_pattern_observations':
                continue
            linked = [h for h in declarations if direct_node_target(h) == o['source_path']]
            relevance = ('direct_literal_lifecycle_target' if linked else
                         'lifecycle_declared_but_source_link_unknown' if declarations else
                         'no_declared_lifecycle_in_checked_fields' if no_lifecycle_known else 'unknown')
            context['source_observations'].append({'fact_id': o['fact_id'], 'source_path': o['source_path'],
                'execution_relevance': relevance, 'observation_method': d.get('observation_method'),
                'context_flags': {k: copy.deepcopy(d[k]) for k in policy['context_fields'] if k in d},
                'matched_source_lines': copy.deepcopy(d.get('matched_source_lines', [])),
                'reachability': d.get('npm_source_context', {}).get('reachability', 'not_assessed')})
            for rule in policy['rules']:
                flag = d.get(rule['flag'], False)
                if not isinstance(flag, bool):
                    raise ValueError('Pattern flags must be booleans')
                if not flag or d.get(rule.get('suppress_if', ''), False):
                    continue
                related = linked or declarations or (inventories if no_lifecycle_known else [])
                findings.append({'rule_id': rule['id'], 'item_type': 'review_target', 'package': package,
                    'source_path': o['source_path'], 'statement': rule['statement'],
                    'execution_relevance': relevance, 'runtime_behavior': 'unknown',
                    'supporting_observation_ids': [o['fact_id'], *[h['fact_id'] for h in related]],
                    'supporting_paths': sorted({o['source_path'], *[h['source_path'] for h in related]}),
                    'follow_up': rule['follow_up'], 'risk_level': None})
        contexts.append(context)
    coverage = []
    for o in observations:
        if o['observation_type'] == 'source_collection_coverage':
            d = o['details']
            gaps = {k: d[k] for k in ('omitted_count','omitted_manifests','truncated_source_count',
                                    'unresolved_entries','unresolved_relative_references','collection_error') if d.get(k)}
            if gaps or d.get('discovery_complete') is not True:
                coverage.append({'observation_id': o['fact_id'], 'source_path': o['source_path'], 'gaps': gaps,
                                 'discovery_complete': d.get('discovery_complete', 'unknown')})
    return {'schema': 'npm-rule-review-v1', 'method': 'R0', 'policy_version': policy['version'],
            'policy_sha256': canonical_hash(policy), 'input_payload_sha256': canonical_hash(payload),
            'findings': findings, 'package_context': contexts, 'coverage_limitations': coverage,
            'assessment_scope': 'Static observations only; review targets are not malware or runtime findings.',
            'human_adjudication': 'pending'}


def render(report):
    lines = ['# Evidence review', '', report['assessment_scope'], '', '## Review targets', '']
    if not report['findings']:
        lines.append('No configured review-target pattern matched. This does not establish safety.')
    for index,f in enumerate(report['findings'],1):
        lines.extend([f"- Review target {index} at `{f['source_path']}`: {f['statement']}",
                      f"  Execution relevance: {f['execution_relevance']}; runtime unknown.",
                      f"  Evidence: {', '.join(f['supporting_observation_ids'])}. Follow-up: {f['follow_up']}"])
    lines.extend(['', '## Package context', '', '```json', json.dumps(report['package_context'], indent=2), '```'])
    return '\n'.join(lines)+'\n'
