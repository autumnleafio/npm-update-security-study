#!/usr/bin/env python3
"""One development-only source review with the proposed main output allowance.

Uses the retained six-file smoke pair as text. No selected main case is accepted,
no target code executes, and no automatic retry or overwrite is permitted.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import time
import uuid

import npm_review_openai as artifacts
import npm_review_inputs as inputs
import npm_review_main_collection as collection
import npm_review_openai_transport as transport


def prepare(root, schedule, expected, output):
    root=Path(root).resolve(strict=True)
    collection.require(collection.digest_file(schedule)==expected,'Schedule changed')
    settings=artifacts.load(schedule)['settings']
    source=root/'tests/data/guarddog-smoke'
    evidence={s:artifacts.inventory(source/s) for s in ('base','head')}
    collection.require(all(len(evidence[s]['files'])==3 for s in evidence),'Expected fixed development pair')
    text,_=inputs.render(evidence,dict(case='development-output-check',package='development-package'))
    body=dict(settings,input=text)
    collection.require(len(text.encode())<65536 and body['max_output_tokens']==16384,'Unexpected diagnostic size or output allowance')
    out=Path(output);out.mkdir(parents=True,exist_ok=False)
    artifacts.write_json(out/'request.json',body);artifacts.write_json(out/'evidence.json',evidence)
    plan=dict(schema_version=1,purpose='development_source_output_validation',main_results=False,
              schedule_sha256=expected,request_sha256=collection.digest_file(out/'request.json'),
              evidence_sha256=collection.digest_file(out/'evidence.json'),max_generation_requests=1,
              automatic_retry=False,timeout=300,main_inputs_used=False,target_execution=False)
    artifacts.write_json(out/'plan.json',plan)
    return dict(plan_sha256=collection.digest_file(out/'plan.json'),main_results=False,api_calls=0)


def run(prepared, expected, output, *, allow_api=False, _post=None):
    collection.require(allow_api is True,'Explicit API opt-in required')
    prepared=Path(prepared)
    collection.require(collection.digest_file(prepared/'plan.json')==expected,'Plan changed')
    plan=artifacts.load(prepared/'plan.json')
    collection.require(plan['purpose']=='development_source_output_validation' and plan['main_results'] is False
                       and plan['max_generation_requests']==1 and plan['automatic_retry'] is False,'Unexpected validation plan')
    collection.require(collection.digest_file(prepared/'request.json')==plan['request_sha256']
                       and collection.digest_file(prepared/'evidence.json')==plan['evidence_sha256'],'Diagnostic input changed')
    request=artifacts.load(prepared/'request.json')
    collection.require(set(request)==collection.REQUEST_FIELDS and request['max_output_tokens']==16384
                       and request['tools']==[] and request['truncation']=='disabled'
                       and all(request[k] is False for k in ('store','stream','background')),'Unexpected request settings')
    if _post is None:transport.load_key()
    output=Path(output)
    collection.require(not any(p.is_symlink() for p in (output,*output.parents)), 'Symlink output')
    output.mkdir(parents=True,exist_ok=False)
    request_id=uuid.uuid4().hex
    artifacts.write_json(output/'started.json',dict(plan_sha256=expected,request_sha256=plan['request_sha256'],
        request_id=request_id,created_at=datetime.now(timezone.utc).isoformat(),simulated=_post is not None,
        purpose=plan['purpose'],main_results=False))
    started=time.monotonic();result=dict(purpose=plan['purpose'],main_results=False,status='unavailable',
        reason=None,simulated=_post is not None,api_calls=0 if _post else 1,configured_output_tokens=16384)
    try:
        reply=(_post or transport.post)('/v1/responses',request,request_id=request_id,allow_api=True,timeout=plan['timeout'])
    except transport.TransportFailure:
        result.update(status='unknown',reason='transport_outcome_unknown')
    else:
        raw=reply['body'];result.update({k:reply[k] for k in ('http_status','provider_request_id','retry_after')})
        result.update(response_sha256=artifacts.digest(raw),response_bytes=len(raw))
        if reply['http_status']!=200:result['reason']='http_'+str(reply['http_status'])
        else:
            status,reason,answer,metadata=artifacts.assess(raw)
            result.update(status=status,reason=reason,provider_metadata=metadata)
            if status=='complete':
                artifacts.write(output/'response.json',raw);artifacts.write(output/'answer.txt',answer.encode())
                result['answer_sha256']=collection.digest_file(output/'answer.txt')
    result.update(elapsed_seconds=time.monotonic()-started,
                  output_setting_accepted=result.get('http_status')==200,
                  complete_development_answer=result['status']=='complete',
                  sufficient_output_for_every_main_case_proven=False)
    artifacts.write_json(output/'result.json',result)
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='action',required=True)
    prep=sub.add_parser('prepare')
    for k in ('root','schedule','expected','output'):prep.add_argument('--'+k,required=True)
    execute=sub.add_parser('run')
    for k in ('prepared','expected','output'):execute.add_argument('--'+k,required=True)
    execute.add_argument('--allow-api',action='store_true')
    args=vars(p.parse_args());action=args.pop('action');r={'prepare':prepare,'run':run}[action](**args)
    print(json.dumps({k:v for k,v in r.items() if k!='provider_metadata'}))


if __name__=='__main__':main()
