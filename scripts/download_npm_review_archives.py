#!/usr/bin/env python3
"""Acquire registry archives as inert bytes; never install or extract them here."""
import argparse
import base64
import concurrent.futures
import hashlib
import json
from pathlib import Path
from npm_review_corpus import fetch_registry,save,sha


def verify_integrity(data,integrity,shasum):
    if integrity:
        values={}
        for token in integrity.split():
            algorithm,sep,value=token.partition('-')
            if sep and algorithm in ('sha512','sha384','sha256','sha1'):
                try: decoded=base64.b64decode(value,validate=True)
                except ValueError:raise ValueError('Invalid SRI encoding')
                values.setdefault(algorithm,[]).append(decoded)
        if not values:raise ValueError('No supported SRI algorithm')
        strongest=next(a for a in ('sha512','sha384','sha256','sha1') if a in values)
        if hashlib.new(strongest,data).digest() not in values[strongest]:raise ValueError('Registry SRI mismatch')
        return strongest
    if shasum and len(shasum)==40 and hashlib.sha1(data).hexdigest()==shasum:
        return 'sha1_legacy'
    raise ValueError('No verified registry integrity')


def collect(ledger_file,output):
    ledger=json.loads(Path(ledger_file).read_text());root=Path(output);root.mkdir(parents=True,exist_ok=True)
    todo=[(row,state) for row in ledger['candidates'] if row['status']=='source_review_pending' for state in ('base','head')]
    def acquire(item):
        row,state=item;entry=row[state];key=row['key']+'-'+entry['version'];path=root/(key+'.tgz');receipt=root/(key+'.receipt.json')
        if path.exists() and receipt.exists():
            r=json.loads(receipt.read_text())
            if sha(path.read_bytes())!=r['sha256']:raise ValueError('Cached archive changed')
            return r
        if path.exists() or receipt.exists():raise ValueError('Incomplete cache requires inspection')
        r={'package':row['package'],'state':state,'version':entry['version'],'file':path.name,'metadata_key':row['key']}
        try:
            data,source=fetch_registry(entry['tarball'],32*1024*1024)
            algorithm=verify_integrity(data,entry.get('integrity'),entry.get('shasum'))
            r.update(source,status='downloaded_integrity_verified',integrity_algorithm=algorithm)
            path.write_bytes(data);save(receipt,r)
        except Exception as e:
            r.update(status='unavailable',error_type=type(e).__name__,error=str(e))
        return r
    results=[]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for result in pool.map(acquire,todo):
            results.append(result)
            if len(results)%20==0:print(f'archives {len(results)}/{len(todo)}',flush=True)
    manifest={'schema_version':1,'purpose':'acquisition_not_selection','ledger_sha256':sha(Path(ledger_file).read_bytes()),
      'target_code_executed':False,'model_calls':0,'detector_runs':0,'archives':results}
    save(root/'manifest.json',manifest)
    print(json.dumps({'total':len(results),'verified':sum(x['status']=='downloaded_integrity_verified' for x in results)}))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--ledger',required=True);p.add_argument('--output',required=True)
    a=p.parse_args();collect(a.ledger,a.output)
