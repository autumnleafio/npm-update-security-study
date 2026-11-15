#!/usr/bin/env python3
"""Verify prior inventories under the current path checks and recover failed inspections."""
import argparse
import json
import tarfile
from pathlib import Path
from npm_review_corpus import save,sha
from inspect_npm_review_archives import members_checked,inspect_one

def audit(root):
 root=Path(root)
 old=json.loads((root/'inspected/manifest.json').read_text())
 archives=json.loads((root/'archives/manifest.json').read_text())
 by_key={x['metadata_key']+'-'+x['version']:x for x in archives['archives']}
 records=[]
 for row in old['records']:
  row=dict(row);key=row['key'];a=by_key[key]
  if a['status']!='downloaded_integrity_verified':records.append(row);continue
  archive=root/'archives'/a['file']
  if sha(archive.read_bytes())!=a['sha256']:raise ValueError('Archive changed')
  with tarfile.open(archive,'r:gz') as tar:members_checked(tar)
  if row['status']=='inspected':
   inventory=json.loads((root/'inspected'/row['inventory_file']).read_text())
   directory=root/'inspected'/key
   actual={str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file()}
   if actual!=set(inventory['files']):raise ValueError('Inventory file set mismatch')
   for rel,record in inventory['files'].items():
    p=directory/rel
    if p.is_symlink() or sha(p.read_bytes())!=record['sha256']:raise ValueError('Inspected file changed')
   row['extracted_path']='inspected/'+key
  else:
   inventory=inspect_one(archive,root/'inspection-recovery'/key,row['package'],row['version'],a['sha256'])
   save(root/'inspection-recovery'/(key+'.inventory.json'),inventory)
   row.update(status='inspected',previous_reason=row.get('reason'),reason=None,
       inventory_file=key+'.inventory.json',files=inventory['file_count'],bytes=inventory['total_bytes'],
       js_ts_bytes=inventory['js_ts_bytes'],extracted_path='inspection-recovery/'+key)
  row['archive_sha256']=a['sha256'];records.append(row)
 result={'schema_version':1,'target_code_executed':False,'model_calls':0,'detector_runs':0,
   'prior_manifest_sha256':sha((root/'inspected/manifest.json').read_bytes()),
   'inspector_sha256':sha(Path(__file__).with_name('inspect_npm_review_archives.py').read_bytes()),'records':records}
 save(root/'inspection-audit.json',result)
 print(json.dumps({'verified_snapshots':sum(r['status']=='inspected' for r in records),'total_snapshots':len(records)}))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',required=True);args=p.parse_args();audit(args.root)
