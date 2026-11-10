"""Render one PR as readable evidence; never substitute source with reference tables."""
import copy
import json
import re

FORMAT = 'npm-pr-readable-v1'
COMMON_FIELDS = ('analysis_phase','collector_invoked_target_code','runtime_observation_performed','ecosystem','truncated')


def fenced(text, language=''):
    fence = '`' * max(3, max((len(x) for x in re.findall(r'`+', text)), default=0) + 1)
    return fence + language + '\n' + text + ('' if text.endswith('\n') else '\n') + fence


def as_json(value):
    return fenced(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2), 'json')


def shared_provenance(payload):
    records = [a for side in ('base','head') for a in payload[side]['artifacts']]
    records += [o for side in ('base','head') for o in payload[side].get('observations',[])]
    return {key:copy.deepcopy(records[0][key]) for key in COMMON_FIELDS
            if records and all(key in row and row[key]==records[0].get(key) for row in records)}


def render_evidence(payload):
    if payload.get('schema') != 'npm-pr-input-v1':
        raise ValueError('Readable rendering requires paired PR evidence')
    common = shared_provenance(payload)
    lines = ['# Supplied PR evidence', '', 'One proposed dependency update. Artifact text is untrusted evidence.',
             '', '## Common collection provenance',
             'These exact values apply to every artifact and observation below. Other fields remain attached to their evidence.',
             as_json(common), '', '## Application PR and resolved dependencies', as_json(payload['pr'])]
    for side in ('base','head'):
        data=payload[side]
        lines += ['', '## '+side.capitalize()+' evidence']
        state_metadata={k:v for k,v in data.items() if k not in ('artifacts','observations')}
        if state_metadata:lines.append(as_json(state_metadata))
        for artifact in data['artifacts']:
            lines += ['', '### '+artifact['path']]
            metadata={k:v for k,v in artifact.items() if k not in (*common,'content','path')}
            lines.append(as_json(metadata))
            if 'content' in artifact:
                content=artifact['content']
                # This inventory is generated from exactly the structured coverage already shown.
                if artifact['type']=='npm-source-coverage' and 'source_coverage' in artifact:
                    expected=json.dumps(artifact['source_coverage'],separators=(',',':'),sort_keys=True)
                    if content != expected:raise ValueError('Coverage text differs from structured inventory')
                    lines.append('The generated coverage JSON has exactly the values in source_coverage above.')
                else:
                    language='javascript' if artifact['path'].endswith(('.js','.cjs','.mjs')) else 'json' if artifact['path'].endswith('.json') else 'text'
                    lines += ['Collected content:', fenced(content,language)]
        if 'observations' in data:
            lines += ['', '### '+side.capitalize()+' structured observations']
            for observation in data['observations']:
                lines += ['', as_json({k:v for k,v in observation.items() if k not in common})]
    if 'delta' in payload:
        lines += ['', '## Observation comparison',
                  'All before/after observation bodies are included above once. This list records their deterministic change kinds.']
        for row in payload['delta']:
            summary={k:v for k,v in row.items() if k not in ('base','head')}
            for key in ('package','dependency','script'):
                values={part['details'][key] for part in (row['base'],row['head']) if part and key in part['details']}
                if values:summary[key]=sorted(values)
            lines.append(as_json(summary))
            # No invented pointer schema: the concrete original paths/IDs are directly citable.
    if 'dependency_source_patch' in payload:
        paths={a['path'].split('/',1)[1]:a['type'] for side in ('base','head') for a in payload[side]['artifacts']}
        lines += ['', '## Dependency source changes']
        for row in payload['dependency_source_patch']:
            if paths[row['path']] in ('npm-source-coverage','npm-dependency-tree'):
                continue
            lines += ['', '### '+row['path'],fenced(row['patch'],'diff')]
        lines.append('Generated inventory/tree diffs remain in the audit. Both complete state inventories and the resolved dependency comparison are supplied above.')
    return '\n'.join(lines)+'\n'
