#!/usr/bin/env python3
"""Verify static source inventories and prepare public-source read permissions."""
import argparse,json
from pathlib import Path
from npm_review_corpus import sha,save

def finalize(root):
 root=Path(root);main=json.loads((root/'inspection-audit.json').read_text())['records']
 extra=json.loads((root/'major-inspected/manifest.json').read_text())['records'];rows=[];files=0
 for row in main+extra:
  row=dict(row)
  if row['status']=='inspected':
   if 'extracted_path' not in row:row['extracted_path']='major-inspected/'+row['key']
   directory=root/row['extracted_path'];inventory_path=directory.parent/(row['key']+'.inventory.json')
   inventory=json.loads(inventory_path.read_text())
   if set(inventory['files'])!={str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file()}:
    raise ValueError('Unexpected source file set')
   for rel,record in inventory['files'].items():
    p=directory/rel
    if p.is_symlink() or sha(p.read_bytes())!=record['sha256']:raise ValueError('Source changed')
    p.chmod(0o644);files+=1
   row['inventory_path']=str(inventory_path.relative_to(root))
   row['inventory_sha256']=sha(inventory_path.read_bytes())
  rows.append(row)
 result={'schema_version':1,'purpose':'candidate_source_acquisition_not_selection',
  'target_code_executed':False,'model_calls':0,'detector_runs':0,
  'source_files_verified':files,'filesystem_mode':'0644_no_execute; original archive bytes unchanged',
  'ledger_sha256':sha((root/'registry/ledger-including-major.json').read_bytes()),'records':rows}
 save(root/'verified-source-inventory.json',result)
 print(json.dumps({'verified_snapshots':sum(r['status']=='inspected' for r in rows),'files':files}))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',required=True);a=p.parse_args();finalize(a.root)
