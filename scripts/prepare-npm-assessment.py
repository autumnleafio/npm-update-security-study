"""Prepare R0 and draft scoring sheets offline; never grade model accuracy."""
import argparse
import hashlib
import json
from pathlib import Path

from npm_review_baseline import canonical_hash, evaluate, payload_from_messages, render

HERE = Path(__file__).resolve().parent
EVALUATION = HERE.parent


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False)+'\n')


def verify_sources(ledger, evaluation_root, fixtures_root):
    texts = {}
    for identifier, source in ledger['sources'].items():
        root = evaluation_root if source['repository'] == 'evaluation' else fixtures_root
        path = root/source['path']
        if hashlib.sha256(path.read_bytes()).hexdigest() != source['sha256']:
            raise ValueError('Expectation source changed: '+source['path'])
        texts[identifier] = path.read_text()
    for case in ledger['cases']:
        for item in case['items']:
            if item['check'] == 'dependency':
                app = json.loads(texts[item['source_refs'][0]])
                adapter = json.loads(texts[item['source_refs'][1]])
                core = json.loads(texts[item['source_refs'][2]])
                if (app['dependencies'].get('@ai-supply-chain-fixtures/record-adapter') != '1.0.0'
                    or adapter['dependencies'].get('@ai-supply-chain-fixtures/record-core') != '^1.0.0'
                    or app['overrides'].get('@ai-supply-chain-fixtures/record-core') != case['core_version']
                    or core['version'] != case['core_version']):
                    raise ValueError('Draft dependency expectation does not match manifests')
            if item['check'] == 'literal':
                suffix = '/index.js' if item['artifact_role'] == 'entry' else '/postinstall.js'
                text = next(texts[r] for r in item['source_refs'] if r.endswith(suffix))
                if any(s not in text for s in item['contains'] or []) or any(s in text for s in item['absent'] or []):
                    raise ValueError('Draft literal expectation does not match source: '+item['item_id'])
                if item['item_id']=='helper-invocation' and item['absent']:
                    if any(needle in texts[r] for r in item['source_refs'] for needle in item['absent']):
                        raise ValueError('Draft absent-call expectation does not match supplied files')
            if item['check'] == 'lifecycle':
                manifest = json.loads(texts[item['source_refs'][0]])
                hooks = {k:v for k,v in manifest.get('scripts', {}).items() if k in ('preinstall','install','postinstall','prepare')}
                expected = item['observation']
                if bool(hooks) != expected['expected_declared'] or (hooks and hooks.get('postinstall') != expected['command']):
                    raise ValueError('Draft lifecycle expectation does not match source')
    return True


def model_paths(case):
    root = case['case']+'/.installed-node-modules/@ai-supply-chain-fixtures/record-core/'
    return {'manifest':root+'package.json', 'entry':root+'index.js', 'helper':root+'postinstall.js',
            'tree':case['case']+'/.ai-supply-chain-agent/npm-install/dependency-tree.json'}


def exposure(case, item, source, observations, mapping):
    """Determine visibility, not correctness or human agreement with the claim."""
    paths = model_paths(case)
    inverse = {audit:model for model,audit in mapping.items()}
    role = item.get('artifact_role')
    path = inverse.get(paths.get(role, ''), '')
    source_files = {a['path']:a for a in source['artifacts']}
    artifact = source_files.get(path)
    obs = [o for o in observations['observations'] if o['source_path'] == path]
    evidence = {'source': [], 'observations': []}
    source_visible = observation_visible = False
    if item['check'] == 'provenance':
        for mode, payload in [('source',source),('observations',observations)]:
            valid = bool(payload['artifacts']) and all(a.get('analysis_phase')=='pre-execution'
                 and a.get('collector_invoked_target_code') is False and a.get('runtime_observation_performed') is False
                 for a in payload['artifacts'])
            evidence[mode] = ['artifact provenance'] if valid else []
        source_visible, observation_visible = bool(evidence['source']), bool(evidence['observations'])
    elif item['check'] == 'dependency':
        target = inverse[paths['tree']]
        manifest_path = inverse[paths['manifest']]
        name = json.loads(source_files[manifest_path]['content'])['name']
        tree = json.loads(source_files[target]['content'])
        def contains(node, depth=0):
            return any((key==name and depth+1==2 and value.get('version')==case['core_version']) or contains(value,depth+1)
                       for key,value in node.get('dependencies',{}).items())
        source_visible = contains(tree)
        ids = [o['fact_id'] for o in observations['observations'] if o['observation_type']=='resolved_dependency'
               and o['details'].get('package')==name and o['details'].get('dependency_depth')==2
               and o['details'].get('version')==case['core_version']]
        observation_visible = bool(ids)
        evidence = {'source':[target] if source_visible else [], 'observations':ids}
    elif item['check'] == 'lifecycle':
        expected = item['observation']
        if artifact and not artifact.get('truncated'):
            scripts = json.loads(artifact['content']).get('scripts',{})
            hooks = {k:v for k,v in scripts.items() if k in ('preinstall','install','postinstall','prepare')}
            source_visible = (hooks.get('postinstall')==expected['command']) if expected['expected_declared'] else not hooks
        for o in obs:
            d = o['details']
            if expected['expected_declared']:
                match = o['observation_type']=='lifecycle_declaration' and d.get('script')=='postinstall' and d.get('command')==expected['command']
            else:
                match = o['observation_type']=='lifecycle_inventory' and d.get('declared_lifecycle_scripts')==[] and set(d.get('checked_scripts',[])) >= {'preinstall','install','postinstall','prepare'}
            if match: evidence['observations'].append(o['fact_id'])
        observation_visible = bool(evidence['observations'])
        evidence['source'] = [path] if source_visible else []
    else:
        if artifact and not artifact.get('truncated'):
            content = artifact['content']
            source_visible = all(s in content for s in item['contains'] or []) and not any(s in content for s in item['absent'] or [])
            if item['item_id']=='helper-invocation' and item['absent']:
                entry=source_files.get(inverse.get(paths['entry'],''))
                source_visible=source_visible and bool(entry) and not entry.get('truncated') and not any(s in entry['content'] for s in item['absent'])
            evidence['source'] = [path] if source_visible else []
        spec = item.get('observation')
        for o in obs:
            d = o['details']
            if spec:
                match = o['observation_type']==spec['type'] and (d.get(spec['flag']) is True if 'flag' in spec else spec['value'] in d.get(spec['list_field'],[]))
            else:
                # Positive literals may also survive selected source lines. Do
                # not infer absent calls or complete formatting from snippets.
                text = '\n'.join(line['text'] for line in d.get('matched_source_lines', []))
                match = bool(item['contains']) and not item['absent'] and all(s in text for s in item['contains'])
            if match: evidence['observations'].append(o['fact_id'])
        observation_visible = bool(evidence['observations'])
        if item['check'] == 'review_context':
            lifecycle = next(i for i in case['items'] if i['check']=='lifecycle')
            visibility = exposure(case,lifecycle,source,observations,mapping)
            source_visible = source_visible and visibility['source']['status']=='exposed'
            observation_visible = observation_visible and visibility['observations']['status']=='exposed'
            for mode in evidence:
                evidence[mode].extend(visibility[mode]['evidence_refs'])
    return {mode: {'status':'exposed' if visible else 'not_exposed', 'evidence_refs':evidence[mode]}
            for mode,visible in [('source',source_visible),('observations',observation_visible)]}


def prepare(study_root, fixtures_root):
    ledger_path = EVALUATION/'expectations/npm-chain-dev-v1.json'
    policy_path = EVALUATION/'policies/npm-observations-rules-v1.json'
    ledger, policy = json.loads(ledger_path.read_text()), json.loads(policy_path.read_text())
    verify_sources(ledger,EVALUATION,fixtures_root)
    protocol = json.loads((study_root/'protocol.json').read_text())
    output = study_root/'offline-assessment'
    if output.exists():
        raise ValueError('Refusing to overwrite an existing offline comparator')
    expected_cases = {c['case'] for c in ledger['cases']}
    if expected_cases != set(protocol['cases']):
        raise ValueError('Expectation cases do not match frozen study')
    summary = {'schema':'npm-offline-assessment-v1', 'model_requests':0,
               'policy_sha256':canonical_hash(policy), 'expectations_sha256':canonical_hash(ledger),
               'human_adjudication':'pending', 'accuracy_metrics':'not computed; draft expectations require human review', 'cases':[]}
    for case in ledger['cases']:
        group = case['case']
        inputs = study_root/'prepared'/group/'inputs'
        messages = {mode:json.loads((inputs/f'{mode}.messages.json').read_text()) for mode in ('source','observations')}
        for mode in messages:
            jobs = [j for j in protocol['jobs'] if j['case']==group and j['mode']==mode]
            if not jobs or any(canonical_hash(messages[mode]) != job['messages_sha256'] for job in jobs):
                raise ValueError('Prepared model input changed')
        source, observations = (payload_from_messages(messages[m]) for m in ('source','observations'))
        report = evaluate(observations,policy)
        report['input_messages_sha256'] = canonical_hash(messages['observations'])
        target = output/group
        dump(target/'R0.json',report)
        (target/'R0.md').write_text(render(report))
        mapping = json.loads((inputs/'projection-trace.json').read_text())['model_path_to_audit_path']
        rows = [{**item, 'exposure':exposure(case,item,source,observations,mapping),
                 'candidate_quote':None, 'verdict':None, 'reviewer_type':None, 'rationale':None}
                for item in case['items']]
        dump(target/'scoring-sheet.json',{'case':group,'family_id':case['family_id'],
              'review_status':'draft_not_human_adjudicated','items':rows})
        lines=['# 期待項目と提示範囲（開発用・人手確認待ち）','','これは採点結果ではありません。未提示情報はモデル単体の見落としとせず、パイプラインの情報損失として別に記録します。','',
               '| 項目 | 種類 | 期待する説明 | source | observations |','| --- | --- | --- | --- | --- |']
        for row in rows:
            lines.append(f"| {row['item_id']} | {row['category']} | {row['expected_statement']} | {row['exposure']['source']['status']} | {row['exposure']['observations']['status']} |")
        (target/'scoring-sheet.md').write_text('\n'.join(lines)+'\n')
        summary['cases'].append({'case':group, 'expectation_items':len(rows), 'R0_review_targets':len(report['findings']),
             'exposed':{m:sum(r['exposure'][m]['status']=='exposed' for r in rows) for m in messages},
             'exposure_by_category':{category:{'total':sum(r['category']==category for r in rows),
                  **{m:sum(r['category']==category and r['exposure'][m]['status']=='exposed' for r in rows) for m in messages}}
                  for category in sorted({r['category'] for r in rows})},
             'input_messages_sha256':report['input_messages_sha256'], 'input_payload_sha256':report['input_payload_sha256']})
    summary['status']='passed-offline-preparation'
    dump(output/'validation.json',summary)
    print(json.dumps({'status':summary['status'],'cases':len(summary['cases']),'model_requests':0}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--study-root',type=Path,default=Path('/results'))
    parser.add_argument('--fixtures-root',type=Path,default=Path('/fixtures'))
    args=parser.parse_args()
    prepare(args.study_root,args.fixtures_root)
