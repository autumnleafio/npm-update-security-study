#!/usr/bin/env python3
"""Read-only public npm acquisition and deterministic pre-outcome corpus screening."""
import argparse
import base64
import concurrent.futures
import datetime as dt
import hashlib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

SEED = 'npm-review-20261113'
START = dt.datetime(2025,11,13,tzinfo=dt.timezone.utc)
END = dt.datetime(2026,11,14,tzinfo=dt.timezone.utc)  # exclusive
NAME = re.compile(r'^(?:@[a-z0-9._~-]+/)?[a-z0-9._~-]+$')
VERSION = re.compile(r'^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$')

def sha(data):
    return hashlib.sha256(data).hexdigest()

def save(path, data):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')

def timestamp(value):
    return dt.datetime.fromisoformat(value.replace('Z','+00:00')).astimezone(dt.timezone.utc)

def package_key(name):
    if not NAME.fullmatch(name):
        raise ValueError('Invalid npm package name')
    return sha(name.encode())[:24]

def selection_key(name, base, head):
    return sha(f'{SEED}|{name}|{base}|{head}'.encode())

def select_pair(metadata):
    """Latest chronological stable head; preceding lower stable version, including major upgrades."""
    versions=[]
    for version, details in metadata.get('versions',{}).items():
        match=VERSION.fullmatch(version)
        published=metadata.get('time',{}).get(version)
        if not match or not published:
            continue
        try: when=timestamp(published)
        except (ValueError,AttributeError,TypeError): continue
        if when < END:
            versions.append((when, tuple(map(int,match.groups())),version,details))
    if not versions:
        return {'status':'excluded','reason':'no_dated_canonical_stable_release_before_cutoff'}
    head=max(versions,key=lambda x:(x[0],x[1],x[2]))
    if head[0] < START:
        return {'status':'excluded','reason':'latest_stable_head_outside_window'}
    earlier=[v for v in versions if v[1]<head[1] and v[0]<head[0]]
    if not earlier:
        return {'status':'excluded','reason':'no_prior_lower_stable_version'}
    base=max(earlier,key=lambda x:(x[1],x[0]))
    if base[0] < START:
        return {'status':'excluded','reason':'adjacent_base_outside_window', 'base_version':base[2],'head_version':head[2]}
    states={}
    for state,entry in [('base',base),('head',head)]:
        when,_,version,details=entry
        dist=details.get('dist',{})
        states[state]={'version':version,'published_at':when.isoformat(),
            'tarball':dist.get('tarball'),'integrity':dist.get('integrity'),
            'shasum':dist.get('shasum'),'unpacked_size_reported':dist.get('unpackedSize'),
            'license':details.get('license'),'repository':details.get('repository'),
            'git_head':details.get('gitHead')}
    return {'status':'source_review_pending','reason':None,**states}

class PublicRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        check_registry_url(newurl)
        return super().redirect_request(req,fp,code,msg,headers,newurl)

def check_registry_url(url):
    p=urllib.parse.urlsplit(url)
    if p.scheme!='https' or p.hostname!='registry.npmjs.org' or p.port not in (None,443) or p.username or p.password:
        raise ValueError('Only the public HTTPS npm registry is allowed')


def fetch_registry(url, max_bytes):
    check_registry_url(url)
    request=urllib.request.Request(url,headers={'User-Agent':'npm-review-research/0.1','Accept':'application/json'})
    with urllib.request.build_opener(PublicRedirect()).open(request,timeout=45) as response:
        data=response.read(max_bytes+1)
        if len(data)>max_bytes: raise ValueError('response_size_limit')
        return data,{'http_status':response.status,'url':url,'resolved_url':response.url,
            'retrieved_at':dt.datetime.now(dt.timezone.utc).isoformat(),
            'etag':response.headers.get('ETag'),'last_modified':response.headers.get('Last-Modified'),
            'sha256':sha(data),'bytes':len(data)}


def make_frame(rank_file, output, limit):
    raw=Path(rank_file).read_bytes();ranks=json.loads(raw)
    rows=[];seen=set()
    for pos,item in enumerate(ranks,1):
        name=item['name'];package_key(name)
        if name in seen:continue
        seen.add(name);rows.append({'package':name,'original_rank':pos,'key':package_key(name)})
        if len(rows)==limit:break
    if len(rows)!=limit:raise ValueError('Insufficient unique packages')
    if Path(output).exists():raise FileExistsError(output)
    save(output,{'schema_version':1,'purpose':'sampling_frame_not_final_cases',
        'ranking_sha256':sha(raw),'ranking_asset_id':209403661,
        'ranking_asset_updated_at':'2024-11-27T12:09:48Z',
        'ranking_source':'https://github.com/tristan-f-r/npm-rank/releases/download/latest/raw.json',
        'caveat':'Historical popularity frame, not current rankings or all npm.',
        'normal_release_window_start':START.isoformat(),'normal_release_window_end_exclusive':END.isoformat(),
        'selection_seed':SEED,'packages':rows})


def collect_metadata(frame_file, output):
    frame=json.loads(Path(frame_file).read_text());root=Path(output);root.mkdir(parents=True,exist_ok=True)
    def acquire(row):
        name=row['package'];key=package_key(name);path=root/(key+'.json');receipt=root/(key+'.receipt.json')
        if path.exists() or receipt.exists():
            if not (path.exists() and receipt.exists()):raise ValueError('Incomplete cache must be inspected')
            record=json.loads(receipt.read_text())
            if record['sha256']!=sha(path.read_bytes()) or record['package']!=name:raise ValueError('Cached metadata changed')
            return dict(row,metadata_file=path.name,receipt_file=receipt.name,acquisition='complete')
        url='https://registry.npmjs.org/'+urllib.parse.quote(name,safe='')
        attempts=[]
        for attempt in range(2):
            try:
                data,record=fetch_registry(url,32*1024*1024)
                parsed=json.loads(data)
                if parsed.get('name')!=name:raise ValueError('Registry package identity mismatch')
                record['package']=name;record['prior_failures']=attempts
                path.write_bytes(data);save(receipt,record)
                return dict(row,metadata_file=path.name,receipt_file=receipt.name,acquisition='complete')
            except (urllib.error.URLError,ValueError,TimeoutError) as exc:
                attempts.append({'attempt':attempt+1,'error_type':type(exc).__name__,'error':str(exc)})
                if isinstance(exc,urllib.error.HTTPError) and exc.code<500 and exc.code!=429:break
                if isinstance(exc,ValueError):break
                if attempt==0:time.sleep(1)
        return dict(row,acquisition='unavailable',attempts=attempts)
    records=[]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for row in pool.map(acquire,frame['packages']):
            records.append(row)
            if len(records)%25==0:print(f'metadata {len(records)}/{len(frame["packages"])}',flush=True)
    ledger=[]
    for row in records:
        if row['acquisition']=='complete':
            pair=select_pair(json.loads((root/row['metadata_file']).read_text()))
            row.update(pair)
            if pair['status']=='source_review_pending':
                row['selection_key']=selection_key(row['package'],pair['base']['version'],pair['head']['version'])
        else:row.update(status='acquisition_pending',reason='metadata_unavailable')
        row.update(stratum=None,ground_truth_status='unreviewed',selected=False)
        ledger.append(row)
    result={'schema_version':1,'purpose':'pre_outcome_candidate_ledger','frame_sha256':sha(Path(frame_file).read_bytes()),
        'pair_policy':'latest_chronological_stable_head_prior_lower_semver_predecessor_both_in_window',
        'model_calls':0,'detector_runs':0,'candidates':ledger}
    save(root/'ledger.json',result)
    print(json.dumps({'metadata_complete':sum(x['acquisition']=='complete' for x in ledger),
        'pairs_pending_source_review':sum(x['status']=='source_review_pending' for x in ledger),'total':len(ledger)}))


def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='action',required=True)
    f=sub.add_parser('frame');f.add_argument('--rank-file',required=True);f.add_argument('--output',required=True);f.add_argument('--limit',type=int,default=200)
    m=sub.add_parser('metadata');m.add_argument('--frame',required=True);m.add_argument('--output',required=True)
    args=p.parse_args()
    if args.action=='frame':make_frame(args.rank_file,args.output,args.limit)
    else:collect_metadata(args.frame,args.output)

if __name__=='__main__':main()
