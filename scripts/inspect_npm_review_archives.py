#!/usr/bin/env python3
"""Bounded offline npm tar inspection; no imports, builds, install scripts or execution."""
import argparse
import hashlib
import json
import os
import tarfile
from pathlib import Path,PurePosixPath
from npm_review_corpus import save,sha

MAX_FILES=10000
MAX_FILE_BYTES=32*1024*1024
MAX_TOTAL_BYTES=96*1024*1024


def members_checked(tar):
    members=[];seen=set();total=0;spellings={};files=set();directories=set();root=None
    for member in tar:
        if len(members)>=MAX_FILES:raise ValueError('archive_member_limit')
        name=member.name.rstrip('/')
        parts=name.split('/')
        if not parts or any(p in ('','.', '..') for p in parts) or '\\' in name or ':' in name or len(name)>1024:
            raise ValueError('unsafe_or_noncanonical_archive_path')
        if root is None:root=parts[0]
        if parts[0]!=root:raise ValueError('multiple_archive_roots')
        for n in range(1,len(parts)+1):
            prefix='/'.join(parts[:n]);folded=prefix.casefold()
            if folded in spellings and spellings[folded]!=prefix:
                raise ValueError('case_colliding_path_component')
            spellings[folded]=prefix
            if n<len(parts):
                if folded in files:raise ValueError('file_directory_collision')
                directories.add(folded)
        folded=name.casefold()
        if member.isdir():
            if folded in files:raise ValueError('file_directory_collision')
            directories.add(folded);members.append(member);continue
        if folded in directories:raise ValueError('file_directory_collision')
        files.add(folded)
        if not member.isfile():raise ValueError('links_or_special_files_not_allowed')
        if len(parts)<2:raise ValueError('file_at_package_root')
        relative='/'.join(parts[1:]);fold=relative.casefold()
        if fold in seen:raise ValueError('duplicate_or_case_colliding_file')
        seen.add(fold)
        if member.size<0 or member.size>MAX_FILE_BYTES:raise ValueError('archive_file_size_limit')
        total+=member.size
        if total>MAX_TOTAL_BYTES:raise ValueError('archive_total_size_limit')
        members.append(member)
    return members


def inspect_one(archive,output,expected_package,expected_version,expected_sha):
    archive=Path(archive);output=Path(output)
    if sha(archive.read_bytes())!=expected_sha:raise ValueError('archive_digest_mismatch')
    if output.exists():raise FileExistsError('Output already exists')
    inventory={}
    with tarfile.open(archive,'r:gz') as tar:
        members=members_checked(tar)
        # Validation occurs before any archive-controlled output path is created.
        output.mkdir(parents=True)
        for member in members:
            if member.isdir():continue
            relative='/'.join(member.name.split('/')[1:])
            data=tar.extractfile(member).read(MAX_FILE_BYTES+1)
            if len(data)!=member.size:raise ValueError('archive_size_mismatch')
            target=output/relative;target.parent.mkdir(parents=True,exist_ok=True)
            flags=os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0)
            fd=os.open(target,flags,0o644)
            with os.fdopen(fd,'wb') as stream:stream.write(data)
            try:text=data.decode('utf-8');is_text='\x00' not in text
            except UnicodeDecodeError:is_text=False
            inventory[relative]={'sha256':sha(data),'bytes':len(data),'utf8_text':is_text}
    pkg=json.loads((output/'package.json').read_text())
    if pkg.get('name')!=expected_package or pkg.get('version')!=expected_version:
        raise ValueError('extracted_package_identity_mismatch')
    source_extensions={'.js','.mjs','.cjs','.ts','.tsx','.jsx'}
    return {'archive_root':members[0].name.split('/')[0] if members else None,'file_count':len(inventory),'total_bytes':sum(v['bytes'] for v in inventory.values()),
        'utf8_bytes':sum(v['bytes'] for v in inventory.values() if v['utf8_text']),
        'js_ts_bytes':sum(v['bytes'] for k,v in inventory.items() if Path(k).suffix in source_extensions),
        'license_declared':pkg.get('license'),'scripts_declared':pkg.get('scripts',{}),
        'dependencies_declared':pkg.get('dependencies',{}),
        'files':inventory}


def inspect_all(archives,output):
    archives=Path(archives);output=Path(output);output.mkdir(parents=True,exist_ok=False)
    records=json.loads((archives/'manifest.json').read_text())['archives'];results=[]
    for i,row in enumerate(records,1):
        key=row['metadata_key']+'-'+row['version']
        result={'package':row['package'],'version':row['version'],'state':row['state'],'key':key,'selected':False}
        if row['status']!='downloaded_integrity_verified':result.update(status='acquisition_pending',reason='archive_unavailable')
        else:
            try:
                inventory=inspect_one(archives/row['file'],output/key,row['package'],row['version'],row['sha256'])
                save(output/(key+'.inventory.json'),inventory)
                result.update(status='inspected',inventory_file=key+'.inventory.json',
                    files=inventory['file_count'],bytes=inventory['total_bytes'],js_ts_bytes=inventory['js_ts_bytes'])
            except (ValueError,OSError,tarfile.TarError) as e:
                result.update(status='inspection_pending',reason=str(e),error_type=type(e).__name__)
        results.append(result)
        if i%20==0:print(f'inspected {i}/{len(records)}',flush=True)
    save(output/'manifest.json',{'schema_version':1,'target_code_executed':False,'model_calls':0,'detector_runs':0,
      'source_manifest_sha256':sha((archives/'manifest.json').read_bytes()),'records':results})
    print(json.dumps({'total':len(records),'inspected':sum(r['status']=='inspected' for r in results)}))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--archives',required=True);p.add_argument('--output',required=True)
    a=p.parse_args();inspect_all(a.archives,a.output)
