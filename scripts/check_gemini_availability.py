"""One minimal Gemini availability request, separate from frozen study answers."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json
import os
import time
import urllib.parse
from ai_supply_chain_agent.gemini_client import GeminiClient, GeminiHTTPError

PROTOCOL_SHA='d0b5eaf4dfcbfc77132f49cc6fd81447391b8aacd22f9ce8ca0b2699da964e68'
MODEL='gemini-3.8-flash'
PAYLOAD={'contents':[{'role':'user','parts':[{'text':'Reply with exactly OK.'}]}],
         'generationConfig':{'maxOutputTokens':1024}}


def probe(protocol_path, parent_run_id):
    raw=protocol_path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=PROTOCOL_SHA:
        raise ValueError('Frozen protocol hash differs; no request sent')
    protocol=json.loads(raw)
    if protocol['providers']['gemini']['model']!=MODEL:
        raise ValueError('Selected study model differs; no request sent')
    key=os.environ.get('GEMINI_API_KEY','')
    if os.environ.get('GEMINI_PROJECT_TIER')!='free' or not key:
        raise ValueError('Confirmed Free tier and API key required; no request sent')
    client=GeminiClient(key,timeout=60,max_retries=0,retry_backoff=0,request_delay=0)
    result={'schema':'gemini-availability-diagnostic-v1','purpose':'availability_only_not_study_performance',
            'parent_run_id':parent_run_id,'protocol_sha256':PROTOCOL_SHA,'model':MODEL,
            'started_at':datetime.now(timezone.utc).isoformat(),
            'request_payload':PAYLOAD,'timeout_seconds':60,'max_retries':0,
            'study_artifacts_modified':False,'study_answers_added':0,'reply_text_saved':False}
    started=time.monotonic()
    url=f'{client.base_url}/models/{MODEL}:generateContent?key={urllib.parse.quote(key)}'
    try:
        body=client._post_generate_content(url,PAYLOAD)
        candidates=body.get('candidates') or []
        text=''.join(part.get('text','') for c in candidates for part in c.get('content',{}).get('parts',[]) if not part.get('thought'))
        complete=bool(candidates) and bool(text.strip()) and all(c.get('finishReason')=='STOP' for c in candidates)
        result.update(status='completed' if complete else 'response_incomplete',http_status=200,
                      finish_reasons=[c.get('finishReason') for c in candidates],
                      reply_matches_ok=text.strip()=='OK' if complete else None,
                      usage=body.get('usageMetadata',{}),model_version=body.get('modelVersion'))
    except GeminiHTTPError as exc:
        # Do not retain raw bodies or URLs, which might echo credentials or content.
        result.update(status='http_error',http_status=exc.status_code,error_type=type(exc).__name__,
                      classification='service_unavailable' if exc.status_code==503 else 'http_error')
    except (OSError,ValueError) as exc:
        result.update(status='transport_or_decode_error',error_type=type(exc).__name__)
    result['transport_attempts']=client._transport_attempts
    result['elapsed_seconds']=round(time.monotonic()-started,3)
    result['finished_at']=datetime.now(timezone.utc).isoformat()
    if result['transport_attempts']!=1:
        raise RuntimeError('Diagnostic must send exactly one request')
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--protocol',type=Path,required=True)
    parser.add_argument('--parent-run-id',type=int,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    if args.output.exists():raise ValueError('Existing diagnostic must not be overwritten')
    result=probe(args.protocol,args.parent_run_id)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
