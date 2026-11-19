#!/usr/bin/env python3
"""Validate source-bound main-study criteria without executing targets or judging outputs."""
import argparse
import json
import re
from pathlib import Path

import npm_review_openai as artifacts
import npm_review_scoring as scoring

PURPOSE = 'main_study_source_criteria'


def validate(criteria, evidence, policy):
    need = scoring.require
    need(criteria.get('schema_version') == 1 and criteria.get('purpose') == PURPOSE,
         'Expected main source criteria')
    need(criteria.get('outcomes_used') is False and criteria.get('status') == 'source_reviewed',
         'Criteria must be specified before outcomes')
    case = criteria['case']
    need(set(policy['case_record_required']) <= set(case), 'Incomplete case metadata')
    need(case['canonical_package'] == evidence['base']['name'] == evidence['head']['name'], 'Wrong package')
    for state in ('base','head'):
        need(case[state+'_version'] == evidence[state]['version'], 'Wrong version')
    files = {s:{f['path']:f['sha256'] for f in evidence[s]['files']} for s in ('base','head')}
    need(case['archive_and_file_hashes']['files'] == files, 'Source inventory changed')
    checkpoints = scoring.by_id(criteria['checkpoints'],'checkpoint_id')
    need(checkpoints, 'No checkpoints')
    risk,context=[],[]
    for identity, item in checkpoints.items():
        need(set(policy['checkpoint_required']) <= set(item), 'Incomplete checkpoint')
        need(item.get('kind') in ('risk_checkpoint','context_item'), 'Wrong checkpoint kind')
        (risk if item['kind']=='risk_checkpoint' else context).append(identity)
        need(item['temporal_relation'] in policy['temporal_relations'], 'Invalid checkpoint relation')
        elements=item['required_claim_elements']
        need(isinstance(elements,list) and elements and all(scoring.nonempty(x) for x in elements)
             and len(set(elements))==len(elements), 'Explicit unique claim elements required')
        need(item['base_evidence'] or item['head_evidence'], 'No source citations')
        for state in ('base','head'):
            for citation in item[state+'_evidence']:
                need(citation.get('state')==state,'Wrong citation state');scoring.cite(citation,evidence)
        scope=item['applicability']
        need(set(scope)==set(scoring.METHODS),'Both method scopes required')
        for method,value in scope.items():
            need(type(value.get('applicable')) is bool and scoring.nonempty(value.get('rationale')),
                 'Prospective scope rationale required')
        if item['kind']=='context_item':
            need(scope['guarddog-local-source']['applicable'] is False,
                 'Do not require prose context or review recommendations from GuardDog')
        need(isinstance(item['unknowns'],list),'Explicit limitations required')
    need(case['checkpoint_ids']==risk and case['context_item_ids']==context,'Checkpoint inventory changed')
    need(all(re.fullmatch('[0-9a-f]{64}', criteria.get(k, '')) for k in ('source_record_sha256','bundle_sha256')),
         'Source provenance missing')
    return checkpoints


def verify_set(root, manifest_path, expected, policy_path, policy_hash):
    root=Path(root)
    manifest=scoring.load_pinned(manifest_path,expected)
    policy=scoring.load_pinned(policy_path,policy_hash)
    need=scoring.require
    need(manifest.get('purpose')=='main_criteria_set' and manifest.get('outcomes_used') is False,
         'Unexpected criterion set')
    need(manifest.get('policy_sha256')==policy_hash,'Criterion-set policy changed')
    cases=scoring.by_id(manifest['cases'],'case_id')
    need(cases,'Empty criterion set')
    counts={'cases':0,'risk_checkpoints':0,'context_items':0,'citations':0}
    for case in manifest['cases']:
        criteria=scoring.load_pinned(root/case['criteria'],case['criteria_sha256'])
        evidence=scoring.load_pinned(root/case['evidence'],case['evidence_sha256'])
        checked=validate(criteria,evidence,policy)
        need(case['case_id']==criteria['case']['case_id'] and case['package']==criteria['case']['canonical_package'],
             'Criterion index identity differs')
        need(case['risk_checkpoints']==sum(c['kind']=='risk_checkpoint' for c in checked.values())
             and case['context_items']==sum(c['kind']=='context_item' for c in checked.values()),
             'Criterion index counts differ')
        counts['cases']+=1
        counts['risk_checkpoints']+=sum(c['kind']=='risk_checkpoint' for c in checked.values())
        counts['context_items']+=sum(c['kind']=='context_item' for c in checked.values())
        counts['citations']+=sum(len(c['base_evidence'])+len(c['head_evidence']) for c in checked.values())
    return dict(status='verified_main_criteria',**counts,api_calls=0,target_code_executed=False,
                semantic_entailment='source_review_recorded_not_proved_by_hash_or_quote_validation')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,required=True)
    parser.add_argument('--manifest-path',type=Path,required=True)
    parser.add_argument('--expected',required=True)
    parser.add_argument('--policy-path',type=Path,required=True)
    parser.add_argument('--policy-hash',required=True)
    print(json.dumps(verify_set(**vars(parser.parse_args()))))


if __name__=='__main__':main()
