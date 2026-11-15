#!/usr/bin/env python3
"""Index a pinned OpenSSF report archive without extracting or executing files."""
import argparse
import collections
import hashlib
import json
import tarfile
from pathlib import Path

PIN='5c309cf52570f6dba9adfff9e98c5ad07c617546'

def index(archive,output):
 out=Path(output);out.mkdir(parents=True,exist_ok=False)
 counts=collections.Counter();leads=[]
 with tarfile.open(archive,'r|gz') as tar, (out/'npm-reports.jsonl').open('w') as ledger:
  for member in tar:
   if member.isdir():continue
   if '/osv/malicious/npm/' not in member.name or not member.name.endswith('.json'):continue
   if not member.isfile() or member.size>4*1024*1024:raise ValueError('Unexpected report member')
   raw=tar.extractfile(member).read();d=json.loads(raw);counts['npm_report_files']+=1
   for affected in d.get('affected',[]):
    if affected.get('package',{}).get('ecosystem')!='npm':continue
    events=[e for r in affected.get('ranges',[]) for e in r.get('events',[])]
    boundary=any(e.get('introduced') not in (None,'0') for e in events)
    versions=affected.get('versions',[])
    row={'report_id':d['id'],'package':affected['package']['name'],'path':member.name.split('/',1)[1],
       'report_sha256':hashlib.sha256(raw).hexdigest(),'published':d.get('published'),
       'withdrawn':d.get('withdrawn'),'versions':versions,'ranges':affected.get('ranges',[]),
       'references':d.get('references',[]),'aliases':d.get('aliases',[]),
       'nonzero_introduction_boundary':boundary,'selected':False,'source_review':'pending',
       'screen':'explicit_nonzero_boundary' if boundary else ('explicit_versions' if versions else 'version_resolution_needed')}
    if d.get('published','')[:10]>'2026-11-13':row['screen']='after_cutoff'
    if d.get('withdrawn'):row['screen']='withdrawn'
    counts[row['screen']]+=1;ledger.write(json.dumps(row,sort_keys=True)+'\n')
    if row['screen']=='explicit_nonzero_boundary':
     row['details']=d.get('details','');leads.append(row)
 digest=hashlib.sha256()
 with open(archive,'rb') as f:
  for chunk in iter(lambda:f.read(1024*1024),b''):digest.update(chunk)
 checksum=digest.hexdigest()
 (out/'boundary-leads.json').write_text(json.dumps(leads,indent=2)+'\n')
 summary={'schema_version':1,'commit':PIN,'archive_sha256':checksum,'counts':dict(counts),
   'selection_status':'No cases selected. Boundary screening is a triage aid, not proof of an uncompromised predecessor.',
   'index_sha256':hashlib.sha256((out/'npm-reports.jsonl').read_bytes()).hexdigest(),
   'model_calls':0,'detector_runs':0}
 (out/'manifest.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--archive',required=True);p.add_argument('--output',required=True)
 a=p.parse_args();index(a.archive,a.output)
