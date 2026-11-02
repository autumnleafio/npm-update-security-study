"""Source-checked PR expectations, conservative exposure and human-only scoring."""
from npm_main_scoring import score_sheet


def expectation_rows(items, payloads, mapping, definition):
    result = []
    for item in items:
        refs = {'source': [], 'observations': []}
        for check in item['source_checks']:
            side = check['side']
            audit = definition[side + '_case'] + '/' + check['path']
            paths = [p for p, a in mapping.items() if p.startswith(side + '/') and a == audit]
            if len(paths) != 1:
                raise ValueError('Required source is not collected: ' + audit)
            path = paths[0]
            artifact = next(a for a in payloads['source'][side]['artifacts'] if a['path'] == path)
            content = artifact.get('content', '')
            if artifact.get('truncated') or any(s not in content for s in check['contains']) or any(s in content for s in check.get('absent', [])):
                raise ValueError('Draft expectation differs from source: ' + item['item_id'])
            refs['source'].append(path)
        if item.get('check') == 'pr-context':
            refs = {mode: ['pr/application.patch'] for mode in refs}
        elif item.get('coarse_type'):
            # Only coarse pattern/declaration statements qualify for this route.
            for change in payloads['observations']['delta']:
                if change['change'] == 'unchanged' or change['observation_type'] != item['coarse_type']:
                    continue
                values = [v for v in (change['base'], change['head']) if v and v['source_path'] in refs['source']]
                if not values:
                    continue
                if not item.get('flags') or any(v['details'].get(flag) is True for v in values for flag in item['flags']):
                    if change['observation_type']=='lifecycle_declaration' and change['change'] in ('added','removed'):
                        absent_side='base' if change['change']=='added' else 'head'
                        inventory=[o for o in payloads['observations'][absent_side]['observations']
                            if o['observation_type']=='lifecycle_inventory' and o['source_path'].split('/',1)[1]==change['path']
                            and o['details'].get('declared_lifecycle_scripts')==[]
                            and set(o['details'].get('checked_scripts',[])) >= {'preinstall','install','postinstall','prepare'}]
                        if not inventory:
                            continue
                        refs['observations'] += [o['fact_id'] for o in inventory]
                    refs['observations'] += [v['fact_id'] for v in values]
        else:
            visible = True
            for check in item['source_checks']:
                side = check['side']
                path = next(p for p in refs['source'] if mapping[p] == definition[side + '_case'] + '/' + check['path'] and p.startswith(side + '/'))
                found = []
                if not check.get('absent'):
                    for row in payloads['observations'][side]['observations']:
                        if row['source_path'] != path:
                            continue
                        excerpts = '\n'.join(x['text'] for x in row['details'].get('matched_source_lines', []))
                        if check['contains'] and all(s in excerpts for s in check['contains']):
                            found.append(row['fact_id'])
                if not found:
                    visible = False
                refs['observations'] += found
            if not visible:
                refs['observations'] = []
        result.append({**item, 'exposure': {
            mode: {'status': 'exposed' if values else 'not_exposed', 'evidence_refs': sorted(set(values))}
            for mode, values in refs.items()}})
    return result


def grade(sheet, mode, rubric, candidate):
    for claim in sheet['claims']:
        temporal = claim.get('temporal_status')
        if temporal not in ('supported_change', 'unsupported_change', 'not_temporal', 'needs_review'):
            raise ValueError('Human temporal judgement is required for each claim')
        refs = claim.get('evidence_refs', [])
        if temporal == 'supported_change' and not all(any(r.startswith(side + '/') or r == 'pr/application.patch' for r in refs) for side in ('base', 'head')):
            raise ValueError('A temporal claim requires both states or the supplied PR patch')
        if temporal == 'unsupported_change' and claim['status'] == 'supported':
            raise ValueError('Unsupported temporal assertion cannot be a supported claim')
    result = score_sheet(sheet, mode, rubric, candidate)
    result['temporal_errors'] = sum(c['temporal_status'] == 'unsupported_change' for c in sheet['claims'])
    return result
