#!/usr/bin/env python3
"""Acquire an explicitly selected data member from the public RAID 2025 ZIP by range."""
import argparse,hashlib,json,struct,urllib.request,zlib
from pathlib import Path
from npm_review_corpus import save,sha
URL='https://osf.io/download/bt82y/?view_only=c667861f653b44339893032fbe40e285'
SIZE=220605173
ARCHIVE_SHA='8aea1255236fb4753f903a9af165c27f7c2c5723ddcb5610a0cfbdaa82f2150a'
PREFIX='replication_package_evaluating_llm_mal_update_detection/data/'
ALLOWED={'malicious_updates.txt','malicious_updates.zip','malicious_packages.zip','typical_updates_popular.txt','typical_updates_random.txt'}

def get_range(start,end):
 req=urllib.request.Request(URL,headers={'Range':f'bytes={start}-{end}','User-Agent':'npm-review-research/0.1'})
 with urllib.request.urlopen(req,timeout=90) as response:
  if response.status!=206 or response.headers.get('Content-Range')!=f'bytes {start}-{end}/{SIZE}':
   raise ValueError('Expected exact HTTP byte range')
  data=response.read(end-start+2)
  if len(data)!=end-start+1:raise ValueError('Range length mismatch')
  return data

def fetch(index,member,output):
 if member not in ALLOWED:raise ValueError('Only explicitly allowed corpus data members may be fetched')
 output=Path(output)
 if output.exists():raise FileExistsError(output)
 d=json.loads(Path(index).read_text());info=next(x for x in d['files'] if x['name']==PREFIX+member)
 if info['size']>50*1024*1024 or info['compressed_size']>50*1024*1024:raise ValueError('Member size limit')
 start=info['header_offset'];header=get_range(start,start+29)
 fields=struct.unpack('<IHHHHHIIIHH',header)
 if fields[0]!=0x04034b50 or fields[2]&1:raise ValueError('Invalid or encrypted ZIP member')
 name_length,extra_length=fields[-2:]
 name=get_range(start+30,start+29+name_length)
 if name.decode()!=info['name']:raise ValueError('ZIP member identity mismatch')
 payload_start=start+30+name_length+extra_length
 # Smaller independently bounded transfers avoid an unnecessary whole-archive read.
 chunks=[]
 for offset in range(0,info['compressed_size'],1024*1024):
  end=min(offset+1024*1024,info['compressed_size'])
  chunks.append(get_range(payload_start+offset,payload_start+end-1))
 raw=b''.join(chunks)
 if info['compression']==0:data=raw
 elif info['compression']==8:
  dec=zlib.decompressobj(-15);data=dec.decompress(raw,info['size']+1)
  if not dec.eof or dec.unconsumed_tail:raise ValueError('Unexpected compressed stream')
 else:raise ValueError('Unsupported ZIP compression')
 if len(data)!=info['size'] or zlib.crc32(data)!=info['crc32']:raise ValueError('ZIP member size/CRC mismatch')
 output.parent.mkdir(parents=True,exist_ok=True);output.write_bytes(data)
 receipt={'source_url':URL,'source_member':info['name'],'archive_sha256_declared_by_osf':ARCHIVE_SHA,
   'full_archive_sha256_verified':False,'member_crc32_verified':True,'member_sha256':sha(data),
   'member_bytes':len(data),'target_code_executed':False,'index_sha256':sha(Path(index).read_bytes())}
 save(output.with_suffix(output.suffix+'.receipt.json'),receipt)
 print(json.dumps({'member':member,'bytes':len(data),'sha256':sha(data)}))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--index',required=True);p.add_argument('--member',required=True);p.add_argument('--output',required=True)
 a=p.parse_args();fetch(a.index,a.member,a.output)
