#!/usr/bin/env python3
"""Journaled, explicit single-condition Responses collection from source-only requests.

A frozen execution contract is required for real calls. Development simulations
are explicitly marked and cannot be read as main results. No target is executed.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import time
import uuid

import npm_review_openai as artifacts
import npm_review_openai_transport as transport

IMPLEMENTATIONS=('npm_review_main_collection.py','npm_review_openai.py','npm_review_openai_transport.py')
RETRYABLE=('http_429','http_500','http_502','http_503','http_504','not_completed')
REQUEST_FIELDS={'model','reasoning','instructions','input','max_output_tokens','store','stream','background','truncation','tools'}


def require(ok,message):
    if not ok:raise ValueError(message)


def digest_file(path):
    path=Path(path)
    require(path.is_file() and not any(p.is_symlink() for p in (path,*path.parents)), 'Expected regular artifact path')
    return artifacts.digest(path.read_bytes())


def implementations():
    return {n:digest_file(Path(__file__).parent/n) for n in IMPLEMENTATIONS}


def load_contract(path,expected):
    require(digest_file(path)==expected,'Execution contract identity changed')
    c=artifacts.load(path)
    require(c.get('schema_version')==1 and c.get('purpose') in ('main_generation_contract','collection_development_contract'),
            'Unexpected collection contract')
    require(c.get('protocol_frozen') is True and c.get('validation_complete') is True,
            'Execution protocol or validation incomplete')
    require(c.get('implementations')==implementations(),'Collection implementation changed')
    for name in ('binding_sha256','criteria_set_sha256','scoring_policy_sha256','protocol_sha256','validation_sha256'):
        require(isinstance(c.get(name),str) and re.fullmatch('[0-9a-f]{64}',c[name]),'Missing frozen provenance: '+name)
    require(type(c.get('max_attempts')) is int and 1<=c['max_attempts']<=3,'Invalid attempt ceiling')
    require(type(c.get('timeout')) is int and 1<=c['timeout']<=600,'Invalid timeout')
    require(c.get('automatic_retry') is False and c.get('retryable_reasons')==list(RETRYABLE), 'Unexpected recovery policy')
    require(c.get('uncertain_retry_allowed') is False,'Uncertain submissions cannot be resent by this collector')
    conditions=c.get('conditions')
    require(isinstance(conditions,list) and conditions,'No scheduled conditions')
    ids=set(); case_requests={}; repetitions={}
    for item in conditions:
        identity=item.get('condition_id')
        require(isinstance(identity,str) and re.fullmatch('[A-Za-z0-9_-]{1,120}',identity) and identity not in ids,
                'Invalid or repeated condition')
        ids.add(identity)
        require(type(item.get('repetition')) is int and item['repetition'] in (0,1,2), 'Wrong repetition')
        require(isinstance(item.get('case_id'),str) and re.fullmatch('[A-Za-z0-9_-]{1,100}',item['case_id'])
                and identity==item['case_id']+'-r'+str(item['repetition']), 'Case/condition identity mismatch')
        require(isinstance(item.get('request_file'),str) and re.fullmatch('[A-Za-z0-9_-]+[.]json',item['request_file']),
                'Only source-request filenames are allowed')
        require(re.fullmatch('[0-9a-f]{64}',item.get('request_sha256','')) is not None,'Request hash absent')
        request_identity=(item['request_file'],item['request_sha256'])
        require(item['request_file']==item['case_id']+'.json', 'Request belongs to another case')
        require(item['case_id'] not in case_requests or case_requests[item['case_id']]==request_identity,
                'Repeated input changed')
        case_requests[item['case_id']]=request_identity
        repetitions.setdefault(item['case_id'],set()).add(item['repetition'])
    require(all(0 in reps for reps in repetitions.values()), 'Repeat without initial condition')
    if c['purpose']=='main_generation_contract':
        require(c.get('generation_design')=='single_pass_per_case'
                and all(reps=={0} for reps in repetitions.values()),
                'Main study permits only one initial condition per case')
    return c


def request_for(contract,requests,identity):
    selected=[x for x in contract['conditions'] if x['condition_id']==identity]
    require(len(selected)==1,'Condition is not in frozen schedule')
    item=selected[0];path=Path(requests)/item['request_file']
    require(digest_file(path)==item['request_sha256'],'Generation request changed')
    body=artifacts.load(path)
    require(set(body)==REQUEST_FIELDS and all(body[k] is False for k in ('store','stream','background'))
            and body['truncation']=='disabled' and body['tools']==[], 'Unexpected generation policy or private fields')
    require(isinstance(body['input'],str) and body['input'] and isinstance(body['instructions'],str)
            and body['instructions'], 'Empty input or instructions')
    settings={k:v for k,v in body.items() if k!='input'}
    require(settings==contract['settings'],'Settings differ from frozen contract')
    return item,body


def run_identity(contract_hash,identity,simulated):
    return dict(contract_sha256=contract_hash,condition_id=identity,simulated=simulated,
                purpose='collection_simulation' if simulated else 'main_collection')


def history(output,contract_hash,identity,item,simulated):
    output=Path(output)
    digest_file(output/'run.json')
    require(artifacts.load(output/'run.json')==run_identity(contract_hash,identity,simulated),'Run binding differs')
    allowed={'run.json'}
    if (output/'.lock').exists():allowed.add('.lock')
    attempts=sorted(output.glob('attempt-*'));rows=[]
    for n,path in enumerate(attempts,1):
        require(path.is_dir() and not path.is_symlink() and path.name==f'attempt-{n:04d}','Invalid attempt sequence')
        allowed.add(path.name)
        digest_file(path/'started.json')
        start=artifacts.load(path/'started.json')
        require(start.get('condition_id')==identity and start.get('request_sha256')==item['request_sha256']
                and start.get('attempt')==n and start.get('request_id'),'Attempt input binding differs')
        names={p.name for p in path.iterdir()}
        require(all(p.is_file() and not p.is_symlink() for p in path.iterdir()),'Unexpected attempt entry')
        if 'result.json' not in names:
            require(names <= {'started.json','response.json','answer.txt'},'Unknown interrupted files')
            rows.append(dict(attempt=n,status='unknown',reason='interrupted_attempt'));continue
        digest_file(path/'result.json')
        result=artifacts.load(path/'result.json')
        require(result.get('attempt')==n and result.get('request_id')==start['request_id']
                and result.get('status') in ('complete','unavailable','unknown'),'Result binding differs')
        expected={'started.json','result.json'}
        if result['status']=='complete':
            expected|={'response.json','answer.txt'}
            raw=(path/'response.json').read_bytes()
            status,reason,answer,_=artifacts.assess(raw)
            require(status=='complete' and reason is None and artifacts.digest(raw)==result.get('response_sha256')
                    and (path/'answer.txt').read_text()==answer
                    and digest_file(path/'answer.txt')==result.get('answer_sha256'),'Saved answer changed or incomplete')
        require(names==expected,'Partial text or unexpected saved artifacts')
        rows.append(result)
    require({p.name for p in output.iterdir()}==allowed,'Unexpected run artifacts')
    require(sum(x['status']=='complete' for x in rows)<=1,'Multiple completed retries')
    if any(x['status']=='complete' for x in rows):require(rows[-1]['status']=='complete','Attempt after completion')
    return rows


def collect(contract_path,expected,requests,condition_id,output,*,allow_api=False,retry_reason=None,_post=None):
    c=load_contract(contract_path,expected);item,body=request_for(c,requests,condition_id)
    simulated=_post is not None
    require((c['purpose']=='collection_development_contract')==simulated,
            'Development contracts require simulation; main calls cannot inject a mock transport')
    if not simulated:
        require(allow_api is True,'Explicit API execution required')
        transport.load_key()  # Validate privately before journaling; never log credential data.
    output=Path(output)
    require(not any(p.is_symlink() for p in (output,*output.parents)),'Symlink output rejected')
    require(output.resolve()!=Path(requests).resolve() and Path(requests).resolve() not in output.resolve().parents,
            'Output overlaps source requests')
    output.mkdir(parents=True,exist_ok=True)
    with artifacts.run_lock(output):
        if not (output/'run.json').exists():
            require({p.name for p in output.iterdir()}=={'.lock'},'Refusing unrecognized existing output')
            artifacts.write_json(output/'run.json',run_identity(expected,condition_id,simulated))
        previous=history(output,expected,condition_id,item,simulated)
        if previous and previous[-1]['status']=='complete':
            return dict(status='complete',resumed=True,attempts=len(previous),api_calls=0,simulated=simulated)
        require(len(previous)<c['max_attempts'],'Attempt limit reached')
        if previous:
            require(previous[-1]['status']=='unavailable' and previous[-1]['reason'] in c['retryable_reasons'],
                    'Prior result is uncertain or not retryable')
            require(isinstance(retry_reason,str) and retry_reason.strip(),'Explicit retry reason required')
        else:
            require(retry_reason is None,'Retry reason without a prior attempt')
        n=len(previous)+1;attempt=output/f'attempt-{n:04d}';attempt.mkdir()
        request_id=uuid.uuid4().hex
        artifacts.write_json(attempt/'started.json',dict(attempt=n,condition_id=condition_id,
                             request_sha256=item['request_sha256'],request_id=request_id,
                             created_at=datetime.now(timezone.utc).isoformat(),retry_reason=retry_reason))
        result=dict(attempt=n,request_id=request_id,status='unavailable',reason=None,simulated=simulated)
        started=time.monotonic()
        try:
            reply=(_post or transport.post)('/v1/responses',body,request_id=request_id,
                                           allow_api=True,timeout=c['timeout'])
        except transport.TransportFailure:
            result.update(status='unknown',reason='transport_outcome_unknown')
        except ValueError:
            result['reason']='credential_or_request_configuration_error'
        else:
            raw=reply['body'];result.update({k:reply[k] for k in ('http_status','provider_request_id','retry_after')})
            result.update(response_sha256=artifacts.digest(raw),response_bytes=len(raw))
            if reply['http_status']!=200:result['reason']='http_'+str(reply['http_status'])
            else:
                status,reason,answer,meta=artifacts.assess(raw)
                result.update(status=status,reason=reason,provider_metadata=meta)
                if status=='complete':
                    artifacts.write(attempt/'response.json',raw)
                    artifacts.write(attempt/'answer.txt',answer.encode('utf-8'))
                    result['answer_sha256']=artifacts.digest(answer.encode('utf-8'))
        result['elapsed_seconds']=time.monotonic()-started
        artifacts.write_json(attempt/'result.json',result)
        return dict(status=result['status'],reason=result['reason'],attempts=n,simulated=simulated,
                    api_calls=0 if simulated else 1,resumed=False)


def verify(contract_path,expected,requests,condition_id,output):
    c=load_contract(contract_path,expected);item,_=request_for(c,requests,condition_id)
    simulated=c['purpose']=='collection_development_contract';output=Path(output)
    require(not any(p.is_symlink() for p in (output,*output.parents)),'Symlink saved run rejected')
    require(not (output/'.lock').exists(),'Collection still locked')
    rows=history(output,expected,condition_id,item,simulated)
    require(len(rows)<=c['max_attempts'],'Recorded attempt ceiling exceeded')
    return dict(status=rows[-1]['status'] if rows else 'not_started',attempts=rows,simulated=simulated,
                main_results=not simulated,condition_id=condition_id)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=('collect','verify'))
    for k in ('contract-path','expected','requests','condition-id','output'):p.add_argument('--'+k,required=True)
    p.add_argument('--allow-api',action='store_true');p.add_argument('--retry-reason')
    args=vars(p.parse_args());action=args.pop('action')
    if action=='verify':args.pop('allow_api');args.pop('retry_reason')
    result={'collect':collect,'verify':verify}[action](**args)
    if action=='verify':result={k:v for k,v in result.items() if k!='attempts'}
    print(json.dumps(result))


if __name__=='__main__':main()
