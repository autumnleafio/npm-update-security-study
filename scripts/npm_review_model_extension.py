#!/usr/bin/env python3
"""Bounded supplementary model collection; preserves the original study artifacts.

Only the model field changes. Count, freeze and collection receipts are exclusive,
and resuming never resends a completed or uncertain attempt. Target code is data.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import time
import uuid

import npm_review_openai as a
import npm_review_main_collection as collection
import npm_review_openai_transport as transport

MODEL = 'gpt-6.2-sol'
CORPUS = Path('results/npm-review-v5-corpus-20261113')
DEFAULT_OUTPUT = CORPUS/'model-extension-20261130-gpt-6.2-sol'
PARENT_CONTRACT_SHA = '0e1a6b0e3bf1a0d17cd5cbcd3f0fc5e6d2637a5c0555988bac4c46bbfde00046'
LIMITS = {'model': MODEL, 'input_limit': 922000, 'context_limit': 1050000,
          'reference': 'https://developers.openai.com/api/docs/models/gpt-6.2-sol.md',
          'checked_date_jst': '2026-11-30'}

def pin(path, root):
    return {'path': str(Path(path).relative_to(root)), 'sha256': collection.digest_file(path)}

def read_pin(root, ref):
    path = root/ref['path']
    collection.require(collection.digest_file(path) == ref['sha256'], 'Pinned artifact changed')
    return a.load(path)

def now():
    return datetime.now(timezone.utc).isoformat()

def model_only(parent):
    collection.require(parent['model'] == 'gpt-6.1-sol', 'Unexpected parent model')
    return {**parent, 'model': MODEL}

def upper_cost(tokens, reserve=16384):
    # Conservative 30-minute cache-write rate for every input token, no cache hits.
    long = tokens > 272000
    return tokens*(5 if long else 2.5)/1_000_000 + reserve*(15 if long else 10)/1_000_000

def prepare(root, out):
    root = root.resolve(strict=True)
    old = root/CORPUS/'protocol-freeze-20261118'
    parent = collection.load_contract(old/'collection-contract.json', PARENT_CONTRACT_SHA)
    schedule = a.load(root/CORPUS/'single-pass-20261117/schedule.json')
    manifest = a.load(old/'criteria-manifest.json')
    collection.require(len(parent['conditions']) == 21 and len(manifest['cases']) == 21, 'Incomplete parent roster')
    for item in manifest['cases']:
        collection.require(collection.digest_file(root/item['criteria']) == item['criteria_sha256'], 'Criteria changed')
    out.mkdir(parents=True, exist_ok=False)
    (out/'requests').mkdir()
    rows = []
    for item in parent['conditions']:
        _, body = collection.request_for(parent, root/schedule['requests_directory'], item['condition_id'])
        new = model_only(body)
        dest = out/'requests'/item['request_file']; a.write_json(dest, new)
        rows.append({**item, 'request_sha256': collection.digest_file(dest),
                     'parent_request': pin(root/schedule['requests_directory']/item['request_file'], root),
                     'input_sha256': a.digest(body['input'].encode()),
                     'instructions_sha256': a.digest(body['instructions'].encode())})
    plan = dict(schema_version=1, purpose='supplementary_model_extension', created_at=now(),
        status='conditions_fixed_before_supplementary_outputs', model=MODEL, generation_design='single_pass_per_case',
        primary_results_already_known=True, supplementary_answers_at_plan=0,
        parent_contract=pin(old/'collection-contract.json', root),
        parent_protocol=pin(old/'protocol.json', root),
        parent_summary=pin(root/CORPUS/'main-scoring-20261118/summary-v4.json', root),
        criteria_manifest=pin(old/'criteria-manifest.json', root), scoring_policy=pin(old/'scoring-policy.json', root),
        selection=pin(root/'studies/npm-review-v5-selected-cases-v2.json', root),
        settings=model_only(parent['settings']), conditions=rows, limits=LIMITS,
        implementations={**collection.implementations(), 'npm_review_model_extension.py': collection.digest_file(__file__)},
        environment={'python': platform.python_version(), 'system': platform.system(), 'machine': platform.machine()},
        collector_contract_format='main_generation_contract is reused for real-call validation only; all new observations belong to this supplementary extension, not the original primary study.',
        recovery={'max_attempts_per_case':1, 'automatic_retry':False, 'unknown_outcome_retry':False,
                  'complete_answer_regeneration':False, 'timeout_seconds':600, 'concurrency':1},
        operational_budget={'ceiling_usd':25, 'maximum_reserved_output_tokens_per_case':16384,
             'input_usd_per_million_short':2.5, 'input_usd_per_million_long':5,
             'output_usd_per_million_short':10, 'output_usd_per_million_long':15,
             'long_input_threshold':272000, 'assumption':'Standard processing, conservative 30-minute cache writes for all input; no cache hits. No monetary analysis in the thesis. Billing balance is not inferred.',
             'reference':LIMITS['reference']},
        analysis={'unit':'Same 21 selected release pairs; no new independent incidents.',
             'primary_criteria_unchanged':True, 'original_risk_items':16, 'original_context_items':49,
             'baseline':'Reuse saved GuardDog scans and judgments; no new detector execution.',
             'comparison':'Case-paired differences in frozen checkpoint capture, context coverage, claim support and supported alerts; report improvements, regressions, missing and unresolved outputs.',
             'context_sensitivity':'Apply the already documented NG-T1/NG-C2 exclusion separately (47 items); retain 49-item primary definition.',
             'adjudication':'New quotations and source-grounded annotations required; never transfer old LLM judgments to new text.',
             'independent_annotation':False, 'response_stability_measured':False,
             'interpretation':'Descriptive outcome-aware extension. One answer per model cannot separate generation variation from model effects; same-family models do not establish general LLM performance.'},
        api_semantics={'reference':'https://developers.openai.com/api/docs/guides/latest-model.md',
             'limitation':'GPT-6.2 appends top-level instructions after input internally. Serialized instruction/input fields are preserved; provider-internal placement and execution date are not controlled. No pure weights-only causal effect is claimed.'},
        target_execution=False)
    a.write_json(out/'plan.json', plan)
    return {'status':'prepared', 'cases':21, 'plan_sha256':collection.digest_file(out/'plan.json')}

def validate(root, out):
    plan = a.load(out/'plan.json')
    collection.require(plan['purpose']=='supplementary_model_extension' and plan['model']==MODEL, 'Wrong extension')
    collection.require(plan['implementations']=={**collection.implementations(), 'npm_review_model_extension.py':collection.digest_file(__file__)}, 'Extension implementation changed')
    read_pin(root, plan['parent_contract']);read_pin(root,plan['selection']);read_pin(root,plan['parent_summary'])
    index=read_pin(root,plan['criteria_manifest']);read_pin(root,plan['scoring_policy'])
    for item in index['cases']:
        collection.require(collection.digest_file(root/item['criteria'])==item['criteria_sha256'],'Criteria changed')
    for item in plan['conditions']:
        old=read_pin(root,item['parent_request']);new=a.load(out/'requests'/item['request_file'])
        collection.require(new==model_only(old) and collection.digest_file(out/'requests'/item['request_file'])==item['request_sha256'], 'Extension input changed beyond model')
    return plan

def count_one(root, out, identity, allow_api):
    collection.require(allow_api, 'Explicit API authorization required')
    plan=validate(root,out);item=next(x for x in plan['conditions'] if x['case_id']==identity)
    request=a.load(out/'requests'/item['request_file'])
    body={k:request[k] for k in ('model','instructions','input','reasoning')}
    dest=out/'counts'/identity
    if dest.exists():
        return verify_count(out,item)
    transport.load_key()
    dest.mkdir(parents=True,exist_ok=False)
    rid=uuid.uuid4().hex
    a.write_json(dest/'started.json',{'request_id':rid,'created_at':now(),'plan_sha256':collection.digest_file(out/'plan.json'),'request_sha256':a.digest(a.canonical(body))})
    result={'status':'unknown','reason':'transport_outcome_unknown','request_id':rid}
    start=time.monotonic()
    try:
        reply=transport.post('/v1/responses/input_tokens',body,request_id=rid,allow_api=True,timeout=120)
    except transport.TransportFailure:
        pass
    else:
        result.update(http_status=reply['http_status'],provider_request_id=reply['provider_request_id'])
        if reply['http_status']!=200:
            result.update(status='unavailable',reason='http_'+str(reply['http_status']))
        else:
            try: tokens=transport.parse_input_count(reply['body'])
            except ValueError: result.update(status='unavailable',reason='invalid_count_response')
            else:
                a.write(dest/'response.json',reply['body'])
                result.update(status='complete',reason=None,input_tokens=tokens,response_sha256=a.digest(reply['body']),
                    fits=transport.input_fit(tokens,16384,input_limit=922000,context_limit=1050000))
    result['elapsed_seconds']=time.monotonic()-start
    a.write_json(dest/'result.json',result)
    return verify_count(out,item)

def verify_count(out,item):
    dest=out/'counts'/item['case_id']
    if not (dest/'result.json').exists():return {'status':'unknown','reason':'interrupted_count'}
    start=a.load(dest/'started.json');result=a.load(dest/'result.json')
    request=a.load(out/'requests'/item['request_file']);body={k:request[k] for k in ('model','instructions','input','reasoning')}
    collection.require(start['plan_sha256']==collection.digest_file(out/'plan.json') and start['request_sha256']==a.digest(a.canonical(body)) and start['request_id']==result['request_id'],'Count request binding changed')
    if result['status']=='complete':
        raw=(dest/'response.json').read_bytes();tokens=transport.parse_input_count(raw)
        collection.require(a.digest(raw)==result['response_sha256'] and tokens==result['input_tokens'] and result['fits']==transport.input_fit(tokens,16384,input_limit=922000,context_limit=1050000),'Count receipt mismatch')
    return result

def freeze(root,out):
    plan=validate(root,out);counts=[]
    for item in plan['conditions']:
        count=verify_count(out,item)
        collection.require(count['status']=='complete' and count['fits'],'All 21 exact new-model inputs must fit')
        counts.append({'case_id':item['case_id'],'input_tokens':count['input_tokens'],'receipt':pin(out/'counts'/item['case_id']/'result.json',root),'reserved_usd':upper_cost(count['input_tokens'])})
    total=sum(x['reserved_usd'] for x in counts)
    collection.require(total<=plan['operational_budget']['ceiling_usd'],'Planned worst-case output exceeds operational budget')
    validation={'purpose':'supplementary_input_validation','created_at':now(),'plan':pin(out/'plan.json',root),'counts':counts,'all_inputs_fit':True,'reserved_usd':total,'supplementary_answers_at_freeze':0}
    a.write_json(out/'fit-validation.json',validation)
    protocol={'purpose':'supplementary_model_extension_protocol','frozen_at':now(),'plan':pin(out/'plan.json',root),'validation':pin(out/'fit-validation.json',root),'supplementary_outputs_collected':0,'original_study_unchanged':True}
    a.write_json(out/'protocol.json',protocol)
    parent=read_pin(root,plan['parent_contract'])
    contract={**parent,'settings':plan['settings'],'conditions':[{k:v for k,v in x.items() if k in ('case_id','condition_id','repetition','request_file','request_sha256')} for x in plan['conditions']],
        'max_attempts':1,'binding_sha256':collection.digest_file(out/'plan.json'),'protocol_sha256':collection.digest_file(out/'protocol.json'),'validation_sha256':collection.digest_file(out/'fit-validation.json'),
        'study_role':'supplementary_model_extension','parent_contract_sha256':plan['parent_contract']['sha256']}
    a.write_json(out/'collection-contract.json',contract)
    collection.load_contract(out/'collection-contract.json',collection.digest_file(out/'collection-contract.json'))
    return {'status':'frozen','cases':21,'reserved_usd':total,'contract_sha256':collection.digest_file(out/'collection-contract.json')}

def collect_one(root,out,identity,allow_api):
    plan=validate(root,out)
    cpath=out/'collection-contract.json';contract=a.load(cpath)
    collection.require(contract['study_role']=='supplementary_model_extension' and contract['binding_sha256']==collection.digest_file(out/'plan.json') and contract['protocol_sha256']==collection.digest_file(out/'protocol.json') and contract['validation_sha256']==collection.digest_file(out/'fit-validation.json'),'Freeze binding changed')
    validation=a.load(out/'fit-validation.json')
    collection.require(validation['reserved_usd']<=plan['operational_budget']['ceiling_usd'],'Budget gate')
    for item in plan['conditions']:
        result=verify_count(out,item);collection.require(result['status']=='complete' and result['fits'],'Count no longer validates input')
    return collection.collect(cpath,collection.digest_file(cpath),out/'requests',identity+'-r0',out/'collection'/(identity+'-r0'),allow_api=allow_api)

def status(root,out):
    plan=validate(root,out);rows=[]
    for item in plan['conditions']:
        dest=out/'collection'/item['condition_id']
        result=collection.verify(out/'collection-contract.json',collection.digest_file(out/'collection-contract.json'),out/'requests',item['condition_id'],dest) if dest.exists() else {'status':'not_started'}
        rows.append({'case_id':item['case_id'],'status':result['status']})
    return {'purpose':'supplementary_model_extension_status','model':MODEL,'cases':rows,'complete':sum(x['status']=='complete' for x in rows),'total':len(rows),'primary_study_changed':False}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['prepare','count','freeze','collect','status'])
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--output',type=Path)
    p.add_argument('--case-id');p.add_argument('--allow-api',action='store_true')
    args=p.parse_args();root=args.root.resolve();out=args.output or root/DEFAULT_OUTPUT
    if args.action in ('count','collect'):
        result={'count':count_one,'collect':collect_one}[args.action](root,out,args.case_id,args.allow_api)
    else:result={'prepare':prepare,'freeze':freeze,'status':status}[args.action](root,out)
    print(json.dumps(result),flush=True)

if __name__=='__main__':main()
