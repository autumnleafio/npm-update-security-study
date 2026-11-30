#!/usr/bin/env python3
"""Offline preparation and scoring for the separately frozen model extension.

Reconstructs each packet from pinned original evidence and verified new responses.
Only unchanged GuardDog annotations may be carried over. LLM annotations are new.
"""
import argparse
import copy
import json
from pathlib import Path

import npm_review_model_extension as extension
import npm_review_openai as a
import npm_review_main_collection as collection
import npm_review_scoring as core
import npm_review_main_criteria as criteria_schema

PURPOSE='supplementary_model_extension_scoring'

def implementations():
    return {name:collection.digest_file(Path(__file__).parent/name) for name in
            ('npm_review_extension_scoring.py','npm_review_scoring.py','npm_review_main_criteria.py')}

def packet_for(root,out,identity):
    plan=extension.validate(root,out)
    contract=out/'collection-contract.json';contract_hash=collection.digest_file(contract)
    run=out/'collection'/(identity+'-r0')
    verified=collection.verify(contract,contract_hash,out/'requests',identity+'-r0',run)
    roster_path=root/extension.CORPUS/'main-scoring-20261118/analysis-roster-v4.json'
    roster=a.load(roster_path)
    original=next(x for x in roster['cases'] if x['case_id']==identity)['artifacts']
    old_packet=extension.read_pin(root,original['packet'])
    old_annotation=extension.read_pin(root,original['annotation'])
    index=extension.read_pin(root,plan['criteria_manifest'])
    criterion=next(x for x in index['cases'] if x['case_id']==identity)
    core.require(old_packet['criteria']==a.load(root/criterion['criteria']) and
                 a.digest(a.canonical(old_packet['evidence'])+b'\n')==criterion['evidence_sha256'],
                 'Original source or criterion differs from frozen set')
    policy=extension.read_pin(root,plan['scoring_policy'])
    core.require(old_packet['policy']==policy,'Scoring policy changed')
    criteria_schema.validate(old_packet['criteria'],old_packet['evidence'],policy)
    llm=core.missing('not_collected')
    llm['attempts']=verified['attempts'];llm['reason']=verified['status']
    if verified['status']=='complete':
        attempt=run/f"attempt-{len(verified['attempts']):04d}"
        result=a.load(attempt/'result.json')
        core.require(result['provider_metadata']['model']==extension.MODEL,'Provider model differs')
        llm.update(status='complete',reason=None,documents={'answer':(attempt/'answer.txt').read_text()},
                   provenance={'answer_sha256':collection.digest_file(attempt/'answer.txt'),
                               'response_sha256':collection.digest_file(attempt/'response.json')})
    elif verified['status']=='unknown':llm['status']='unknown'
    packet={'schema_version':1,'purpose':PURPOSE,'supplementary_results':True,'primary_results':False,
            'case_id':identity,'model':extension.MODEL,'contract_sha256':contract_hash,
            'original_packet':original['packet'],'original_annotation':original['annotation'],
            'original_roster':extension.pin(roster_path,root),'criteria':old_packet['criteria'],
            'evidence':old_packet['evidence'],'policy':policy,
            'methods':{'llm-source':llm,'guarddog-local-source':old_packet['methods']['guarddog-local-source']},
            'implementations':implementations()}
    return packet,old_annotation['methods']['guarddog-local-source']

def prepare(root,out,identity):
    packet,gd=packet_for(root,out,identity);dest=out/'scoring'/identity
    dest.mkdir(parents=True,exist_ok=False)
    a.write_json(dest/'packet.json',packet)
    annotation={'schema_version':1,'purpose':PURPOSE,'packet_sha256':collection.digest_file(dest/'packet.json'),
                'methods':{'llm-source':{'review_status':'pending','claims':[],'findings':[],
                                       'coverage':[],'action':None},'guarddog-local-source':gd}}
    a.write_json(dest/'annotation-template.json',annotation)
    return {'case_id':identity,'status':'prepared','llm_review_status':'pending','baseline_judgments_reused':True}

def score(root,out,identity):
    packet,gd=packet_for(root,out,identity);dest=out/'scoring'/identity
    core.require(a.load(dest/'packet.json')==packet,'Saved packet differs from original evidence/new output')
    annotation=a.load(dest/'annotation.json')
    core.require(annotation['purpose']==PURPOSE and annotation['packet_sha256']==collection.digest_file(dest/'packet.json'),'Annotation binding differs')
    core.require(annotation['methods']['guarddog-local-source']==gd,'Existing baseline judgments changed')
    reports={method:core.score_method(method,packet['methods'][method],annotation['methods'][method],
              packet['criteria'],packet['evidence'],packet['policy']) for method in core.METHODS}
    report={'schema_version':1,'purpose':PURPOSE,'case_id':identity,'model':extension.MODEL,
            'supplementary_results':True,'primary_results':False,'packet':extension.pin(dest/'packet.json',root),
            'annotation':extension.pin(dest/'annotation.json',root),'methods':reports,
            'independent_adjudication':False,'api_calls':0,'target_execution':False}
    a.write_json(dest/'report.json',report)
    return {'case_id':identity,'status':reports['llm-source']['review_status'],'metrics':reports['llm-source']['metrics']}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('action',choices=['prepare','score'])
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent.parent);p.add_argument('--case-id',required=True)
    args=p.parse_args();r=args.root.resolve();print(json.dumps({'prepare':prepare,'score':score}[args.action](r,r/extension.DEFAULT_OUTPUT,args.case_id)))

if __name__=='__main__':main()
