#!/usr/bin/env python3
"""Inventory archived research samples as data, without extracting or executing code."""
import argparse,io,json,stat,zipfile
from pathlib import Path,PurePosixPath
from npm_review_corpus import save,sha

EXPECTED='c7735e185603fd90b8ed3298988a90734d012805cca0c425bfdac159a9e433a1'

def inspect(source,pairs,output):
 source=Path(source);raw=source.read_bytes()
 if sha(raw)!=EXPECTED:raise ValueError('Acquired archive digest changed')
 with zipfile.ZipFile(io.BytesIO(raw)) as outer:
  infos=outer.infolist()
  if len(infos)!=1 or infos[0].filename!='m_samples.zip' or infos[0].file_size>50*1024*1024:
   raise ValueError('Unexpected outer dataset archive')
  nested=outer.read('m_samples.zip')
 updates=[]
 for line in Path(pairs).read_text().splitlines():
  base,head=line.split(',');updates.append({'base':base,'head':head,'selected':False,'ground_truth_status':'source_and_incident_review_pending'})
 expected={x[s] for x in updates for s in ('base','head')};inventory={k:{} for k in expected};unassigned=[];identities={}
 with zipfile.ZipFile(io.BytesIO(nested)) as inner:
  infos=inner.infolist()
  if len(infos)>100000 or sum(x.file_size for x in infos)>2*1024*1024*1024:raise ValueError('Dataset inventory limit')
  print('members',len(infos),'bytes',sum(x.file_size for x in infos),flush=True)
  for item in infos:
   if item.is_dir():continue
   name=item.filename;p=PurePosixPath(name)
   if p.is_absolute() or '..' in p.parts or '\\' in name or stat.S_ISLNK(item.external_attr>>16):
    raise ValueError('Unsafe archive path or link')
   if item.file_size>32*1024*1024:raise ValueError('Dataset file size limit')
   matches=[key for key in expected if name.startswith(key+'/')]
   if len(matches)!=1:unassigned.append(name);continue
   key=matches[0];relative=name[len(key)+1:]
   if relative in inventory[key]:raise ValueError('Duplicate file')
   data=inner.read(item)
   inventory[key][relative]={'sha256':sha(data),'bytes':len(data),'crc32':item.CRC}
   if relative in ('package.json','package/package.json'):
    try:d=json.loads(data);identities.setdefault(key,{})[relative]={'name':d.get('name'),'version':d.get('version'),'license':d.get('license')}
    except (UnicodeDecodeError,json.JSONDecodeError):identities.setdefault(key,{})[relative]={'error':'invalid_package_json'}
 resolved={}
 for key, candidates in identities.items():
  if 'package.json' in candidates:resolved[key]=dict(candidates['package.json'],archive_prefix='')
  elif 'package/package.json' in candidates and all(p.startswith('package/') for p in inventory[key]):
   resolved[key]=dict(candidates['package/package.json'],archive_prefix='package/')
 for update in updates:
  update['states']={s:{'files':len(inventory[update[s]]),'bytes':sum(x['bytes'] for x in inventory[update[s]].values()),'package_json':resolved.get(update[s])} for s in ('base','head')}
  update['source_pair_present']=all(update['states'][s]['files'] for s in ('base','head'))
  update['identity_matches_paths']=all(update['states'][s]['package_json'] and update['states'][s]['package_json'].get('name')==update[s].split('/')[1] and update['states'][s]['package_json'].get('version')==update[s].rsplit('@',1)[1] for s in ('base','head'))
 result={'purpose':'artifact_inventory_not_ground_truth','archive_sha256':sha(raw),'nested_archive_sha256':sha(nested),'pairs_file_sha256':sha(Path(pairs).read_bytes()),'target_code_executed':False,'model_calls':0,'detector_runs':0,'updates':updates,'unassigned_files':unassigned,'inventory':inventory}
 save(output,result)
 print(json.dumps({'listed_pairs':len(updates),'both_states_present':sum(bool(x['source_pair_present']) for x in updates),'identities_match':sum(bool(x['identity_matches_paths']) for x in updates),'unassigned_files':len(unassigned)}))
 for x in updates[:3]:print(json.dumps(x))
 if unassigned:print('unassigned examples',unassigned[:8])

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',required=True);p.add_argument('--pairs',required=True);p.add_argument('--output',required=True)
 a=p.parse_args();inspect(a.source,a.pairs,a.output)
