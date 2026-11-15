#!/usr/bin/env python3
"""Probe report-linked package metadata availability, without classifying behavior."""
import argparse,concurrent.futures,json,urllib.parse
from pathlib import Path
from npm_review_corpus import fetch_registry,package_key,save,sha

def probe(frame,output):
 raw=Path(frame).read_bytes();reports=json.loads(raw)['reports'];out=Path(output);out.mkdir(parents=True,exist_ok=False)
 def one(report):
  name=report['package'];row={'package':name,'report_id':report['report_id'],'report_sha256':report['report_sha256'],'selected':False}
  try:
   key=package_key(name);data,receipt=fetch_registry('https://registry.npmjs.org/'+urllib.parse.quote(name,safe=''),32*1024*1024)
   d=json.loads(data)
   if d.get('name')!=name:raise ValueError('Package identity mismatch')
   (out/(key+'.json')).write_bytes(data);save(out/(key+'.receipt.json'),receipt)
   named=set(report['versions'])
   named.update(e['introduced'] for r in report['ranges'] for e in r.get('events',[]) if e.get('introduced') not in (None,'0'))
   versions=d.get('versions',{})
   row.update(metadata_status='available',metadata_file=key+'.json',named_report_versions=sorted(named),
      report_versions_in_current_metadata=sorted(v for v in named if v in versions),
      remaining_published_version_count=len(versions),artifact_availability='not_probed')
  except Exception as exc:row.update(metadata_status='unavailable',error_type=type(exc).__name__,error=str(exc))
  return row
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:rows=list(pool.map(one,reports))
 result={'purpose':'metadata_availability_only_not_case_eligibility','frame_sha256':sha(raw),'reports':rows,
   'model_calls':0,'detector_runs':0,'target_code_executed':False}
 save(out/'manifest.json',result)
 print(json.dumps({'reports':len(rows),'metadata_available':sum(r['metadata_status']=='available' for r in rows),
    'at_least_one_report_version_still_listed':sum(bool(r.get('report_versions_in_current_metadata')) for r in rows)}))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--frame',required=True);p.add_argument('--output',required=True)
 a=p.parse_args();probe(a.frame,a.output)
