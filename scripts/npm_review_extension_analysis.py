#!/usr/bin/env python3
"""Reconstruct source-linked supplementary scores and a paired model comparison.

Offline only. Never generates responses, runs package code or changes the primary
study. The original analysis is pinned; response-specific claims are descriptive
and are not an equal set of independent observations across models.
"""
import argparse
import copy
from collections import Counter
from pathlib import Path
import json

import npm_review_model_extension as ext
import npm_review_extension_scoring as scoring
import npm_review_analysis as arithmetic
import npm_review_scoring as core

PURPOSE = 'supplementary_model_extension_analysis'

def report_for(root, packet, annotation, packet_pin, annotation_pin):
    core.require(annotation['purpose'] == scoring.PURPOSE and
                 annotation['packet_sha256'] == packet_pin['sha256'], 'Annotation packet binding differs')
    old = ext.read_pin(root, packet['original_annotation'])
    core.require(annotation['methods']['guarddog-local-source'] == old['methods']['guarddog-local-source'],
                 'Reused baseline annotation changed')
    reports = {method: core.score_method(method, packet['methods'][method], annotation['methods'][method],
                packet['criteria'], packet['evidence'], packet['policy']) for method in core.METHODS}
    return dict(schema_version=1, purpose=scoring.PURPOSE, case_id=packet['case_id'], model=ext.MODEL,
                supplementary_results=True, primary_results=False, packet=packet_pin, annotation=annotation_pin,
                methods=reports, independent_adjudication=False, api_calls=0, target_execution=False)

def validate_rows(rows, expected):
    actual = core.by_id(rows, 'case_id')
    core.require(set(actual) == set(expected), 'Missing, extra or duplicate supplementary case')
    return actual

def transitions(before, after, kinds):
    core.require(set(before) == set(after) == set(kinds), 'Checkpoint identity differs')
    return [dict(checkpoint_id=k, kind=kinds[k], original=before[k], supplementary=after[k])
            for k in before if before[k] != after[k]]

def build(root, out, roster):
    plan = ext.validate(root, out)
    core.require(roster['purpose'] == PURPOSE and roster['model'] == ext.MODEL, 'Wrong extension roster')
    core.require(ext.read_pin(root, roster['plan']) == plan, 'Plan pin differs')
    core.require(roster['original_summary'] == plan['parent_summary'], 'Original summary is not the frozen parent')
    original = ext.read_pin(root, roster['original_summary'])
    old_cases = core.by_id(original['cases'], 'case_id')
    expected = {x['case_id'] for x in plan['conditions']}
    core.require(set(old_cases) == expected, 'Original/extension case sets differ')
    rows = validate_rows(roster['cases'], expected)
    cases=[]; paired=[]; changes=[]
    for identity in sorted(rows):
        row=rows[identity]; packet, _ = scoring.packet_for(root, out, identity)
        saved=ext.read_pin(root,row['packet'])
        core.require(saved == packet, 'Packet does not reconstruct from original source and new response')
        parent=ext.pin(out/'scoring'/identity/'annotation.json',root)
        for ref in row['revisions']:
            revision=ext.read_pin(root,ref)
            core.require(revision['parent_annotation'] == parent and
                         revision['packet_sha256'] == row['packet']['sha256'] and
                         revision['reason'].strip(), 'Broken annotation revision chain')
            before=ext.read_pin(root,parent); after=ext.read_pin(root,revision['annotation'])
            core.require(before['methods']['guarddog-local-source'] == after['methods']['guarddog-local-source'],
                         'Revision changes reused baseline')
            parent=revision['annotation']
        core.require(parent == row['annotation'], 'Active annotation differs from revision chain')
        annotation=ext.read_pin(root,row['annotation'])
        computed=report_for(root,packet,annotation,row['packet'],row['annotation'])
        core.require(computed == ext.read_pin(root,row['report']), 'Report does not reconstruct from annotations')
        old=old_cases[identity];old_report=old['report'];old_llm=old_report['methods']['llm-source']
        old_baseline=copy.deepcopy(old_report['methods']['guarddog-local-source'])
        old_baseline['main_results']=False  # only the experiment role changes
        core.require(computed['methods']['guarddog-local-source'] == old_baseline,
                     'Baseline scores differ from original analysis')
        record={k:old[k] for k in arithmetic.IDENTITY}
        record.update(report_status='verified',report=computed)
        cases.append(record)
        new=computed['methods']['llm-source']; kinds={c['checkpoint_id']:c['kind'] for c in packet['criteria']['checkpoints']}
        changed=transitions(old_llm['checkpoint_statuses'],new['checkpoint_statuses'],kinds)
        changes.extend(dict(case_id=identity,canonical_package=old['canonical_package'],**x) for x in changed)
        paired.append(dict(case_id=identity,canonical_package=old['canonical_package'],stratum=old['stratum'],
            original_metrics=old_llm['metrics'],supplementary_metrics=new['metrics'],
            changed_checkpoints=changed,
            original_supported_adverse_alert_present=old_llm['metrics']['supported_alert_precision']['counts']['supported']>0,
            supplementary_supported_adverse_alert_present=new['metrics']['supported_alert_precision']['counts']['supported']>0,
            original_claim_groups=old_llm['metrics']['unique_claims'],supplementary_claim_groups=new['metrics']['unique_claims']))
    groups=sorted({c['stratum'] for c in cases})
    sensitivity={}
    for label,items in [('gpt-6.1-sol',original['cases']), (ext.MODEL,cases)]:
        values=[]
        for case in items:
            statuses=case['report']['methods']['llm-source']['checkpoint_statuses']
            packet=ext.a.load(out/'scoring'/case['case_id']/'packet.json')
            for cp in packet['criteria']['checkpoints']:
                if cp['kind']=='context_item' and cp['checkpoint_id'] not in ('NG-T1','NG-C2'):
                    values.append(statuses[cp['checkpoint_id']])
        sensitivity[label]={'captured':values.count('captured'),'applicable':len(values),
                            'excluded':['NG-T1','NG-C2'],'status':'previously_defined_input_availability_sensitivity'}
    return dict(schema_version=1,purpose=PURPOSE,model=ext.MODEL,primary_results=False,supplementary_results=True,
        plan=roster['plan'],original_summary=roster['original_summary'],cases=cases,paired_cases=paired,
        methods={m:arithmetic.method_summary(cases,m) for m in core.METHODS},
        strata={s:{m:arithmetic.method_summary([c for c in cases if c['stratum']==s],m) for m in core.METHODS} for s in groups},
        checkpoint_transitions=changes,context_availability_sensitivity=sensitivity,
        interpretation={'same_21_pairs':True,'new_independent_cases':0,'one_response_per_model_per_case':True,
          'primary_outcomes_known_before_extension':True,'pure_model_weight_effect_identified':False,
          'response_stability_measured':False,'independent_annotation':False,
          'fixed_item_pairing':'16 risk checkpoints and 49 context items; retain compound definitions.',
          'claim_group_pairing':'Response-specific groups differ in scope/count; compare errors qualitatively and case distributions descriptively, never as matched independent claim trials.',
          'instruction_placement':plan['api_semantics']['limitation']},
        implementations={name:ext.collection.digest_file(Path(__file__).parent/name) for name in
                        ('npm_review_extension_analysis.py','npm_review_extension_scoring.py','npm_review_scoring.py','npm_review_analysis.py')},
        semantic_judgments='source_linked_single_annotation_set_not_proved_by_integrity_checks',api_calls=0,target_execution=False)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--roster',type=Path);p.add_argument('--roster-sha256',required=True)
    p.add_argument('--output',type=Path,required=True)
    args=p.parse_args();root=args.root.resolve();out=root/ext.DEFAULT_OUTPUT
    path=args.roster or out/'analysis-roster.json'
    roster=core.load_pinned(path,args.roster_sha256)
    result=build(root,out,roster);ext.a.write_json(args.output,result)
    print(json.dumps({'cases':len(result['cases']),'changed_checkpoints':result['checkpoint_transitions'],
                      'claim_counts':result['methods']['llm-source']['conditional_quality']['claim_support']['status_counts']}))

if __name__=='__main__':main()
