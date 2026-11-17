#!/usr/bin/env python3
"""Enumerate a pinned public report frame. No network, source execution or case selection."""
import argparse
from collections import Counter,defaultdict
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path
import re


def digest(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024),b''):h.update(block)
    return h.hexdigest()


def write(path,value):
    with Path(path).open('x') as stream:
        json.dump(value,stream,ensure_ascii=False,sort_keys=True,indent=2);stream.write('\n')


def date(value):
    if not isinstance(value,str) or not value:return None
    try:
        stamp=datetime.fromisoformat(value.replace('Z','+00:00'))
        if stamp.tzinfo is None:return None
        return stamp.astimezone(timezone.utc).date().isoformat()
    except ValueError:return None


def classify(row,start,end):
    stamp=date(row.get('published'))
    if stamp is None:return 'missing_or_invalid_report_date'
    if not start<=stamp<=end:return 'outside_report_date_window'
    if row.get('withdrawn'):return 'withdrawn_in_window'
    ranges=row.get('ranges',[])
    if not isinstance(ranges,list):raise ValueError('Invalid ranges')
    boundaries=sorted({e['introduced'] for r in ranges for e in r.get('events',[])
                       if isinstance(e.get('introduced'),str) and e['introduced'] not in ('','0')})
    versions=row.get('versions',[])
    if not isinstance(versions,list) or any(not isinstance(v,str) or not v for v in versions):
        raise ValueError('Invalid versions')
    if boundaries:return 'explicit_nonzero_boundary'
    if versions:return 'explicit_versions_only'
    return 'version_resolution_needed'


def version_hints(row):
    # Only literal strings: never interpret a range as proof that all versions exist.
    return sorted(set(row.get('versions',[]))|{
        e['introduced'] for r in row.get('ranges',[]) for e in r.get('events',[])
        if isinstance(e.get('introduced'),str) and e['introduced'] not in ('','0')})


def package_from_directory(value):
    return '@'+value[1:].replace('@','/',1) if value.startswith('@') else value


def catalogue_map(receipt):
    doc=json.loads(receipt['content'])
    if doc.get('truncated') is not False:raise ValueError('Incomplete archive catalogue')
    by_package=defaultdict(list)
    for item in doc['tree']:
        if item['type']!='blob':continue
        parts=item['path'].split('/')
        if len(parts)!=3 or not parts[2].endswith('.zip'):raise ValueError('Unexpected archive layout')
        by_package[package_from_directory(parts[0])].append(dict(version=parts[1],path=item['path'],git_blob_sha1=item['sha'],bytes=item['size']))
    return by_package


def build(index,index_hash,queue,queue_hash,catalogue,catalogue_hash,output,start='2024-01-01',end='2025-12-31'):
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}',start) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}',end) or start>end:
        raise ValueError('Invalid window')
    for d in (start,end):datetime.fromisoformat(d)
    for p,h in [(index,index_hash),(queue,queue_hash),(catalogue,catalogue_hash)]:
        if Path(p).is_symlink() or digest(p)!=h:raise ValueError('Pinned input differs')
    q=json.loads(Path(queue).read_bytes()); existing=defaultdict(list)
    for row in q['cases']:existing[row['package']].append(row)
    cat=catalogue_map(json.loads(Path(catalogue).read_bytes()))
    output=Path(output)
    if output.is_symlink():raise ValueError('Invalid output')
    output.mkdir(parents=True,exist_ok=False)
    counts=Counter(); packages=defaultdict(set); leads=[]; overlap=[]; seen=set(); aliases=defaultdict(set)
    raw_count=0; outside_targets=[]
    with (output/'screening-ledger.jsonl').open('x') as ledger, Path(index).open() as stream:
        for line in stream:
            row=json.loads(line);raw_count+=1
            key=(row['path'],row['package'])
            if key in seen:raise ValueError('Duplicate source row')
            seen.add(key)
            status=classify(row,start,end);counts[status]+=1
            in_window=status not in ('outside_report_date_window','missing_or_invalid_report_date')
            # Account for every source row, even those outside the declared date window.
            ledger.write(json.dumps(dict(report_id=row['report_id'],package=row['package'],path=row['path'],
                report_sha256=row['report_sha256'],published=row.get('published'),screen=status),sort_keys=True)+'\n')
            if not in_window:
                if any(n in row['package'] for n in ('rspack','solana')) or row['package']=='debug':outside_targets.append(row)
                continue
            packages[status].add(row['package'])
            if status not in ('explicit_nonzero_boundary','explicit_versions_only'):continue
            hints=version_hints(row)
            archives=cat.get(row['package'],[])
            exact=[x for x in archives if x['version'] in hints]
            known=existing.get(row['package'],[])
            same=[r['candidate_id'] for r in known if r.get('head_version') in hints]
            record=dict(report=row,screen=status,version_hints=hints,existing_package_candidates=[r['candidate_id'] for r in known],
                exact_existing_head_candidates=same,archive_copies_for_package=archives,
                literal_version_archive_matches=exact,range_semantics_evaluated=False,
                incident_group=None,selected=False,source_eligibility='unreviewed',
                source_standard='unchanged',selection_key=hashlib.sha256(('npm-public-frame-20261116|'+row['report_id']+'|'+row['package']).encode()).hexdigest())
            leads.append(record)
            for alias in {row['report_id'],*row.get('aliases',[])}:aliases[(row['package'],alias)].add(row['report_id'])
            if known:overlap.append(dict(report_id=row['report_id'],package=row['package'],same_package_candidates=record['existing_package_candidates'],exact_existing_heads=same))
    leads.sort(key=lambda x:x['selection_key'])
    links=[dict(package=p,shared_id=a,report_ids=sorted(ids)) for (p,a),ids in sorted(aliases.items()) if len(ids)>1]
    matched=[r for r in leads if r['literal_version_archive_matches']]
    package_matched=[r for r in leads if r['archive_copies_for_package']]
    write(output/'versioned-leads.json',dict(records=leads,selected=0,report_links_not_campaigns=links))
    write(output/'source-recovery-crosswalk.json',dict(records=package_matched,
        note='Archive availability is a follow-up route, not inclusion or evidence of original-release provenance. GuardDog discovery overlap remains.'))
    write(output/'existing-candidate-overlap.json',overlap)
    write(output/'outside-window-named-reports.json',outside_targets)
    summary=dict(schema_version=1,purpose='public_report_frame_not_eligible_sample',source_index_sha256=index_hash,
        queue_sha256=queue_hash,catalogue_sha256=catalogue_hash,report_window_inclusive=[start,end],
        date_axis='report_publication_utc_not_attack_or_release_date',source_rows=raw_count,
        screens=dict(counts),unique_packages_by_screen={k:len(v) for k,v in packages.items()},
        versioned_report_leads=len(leads),versioned_lead_packages=len({r['report']['package'] for r in leads}),
        reports_with_vendor_package_copies=len(package_matched),reports_with_literal_version_archive_matches=len(matched),
        same_package_as_existing_queue=len(overlap),exact_existing_head_report_overlaps=sum(bool(r['exact_existing_heads']) for r in overlap),
        shared_identifier_links=len(links),independent_harmful_groups=None,selected=0,main_queue_changed=False,
        model_calls=0,detector_runs=0,target_code_executed=False,
        missing_version_reports_excluded_from_versioned_worklist_not_declared_non_updates=True,
        per_case_release_identity_predecessor_criteria_scope_grouping_fit_still_required=True)
    write(output/'summary.json',summary)
    return summary


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('index','queue','catalogue'):
        p.add_argument('--'+name,type=Path,required=True);p.add_argument('--'+name+'-sha256',required=True)
    p.add_argument('--output',type=Path,required=True);p.add_argument('--start',default='2024-01-01');p.add_argument('--end',default='2025-12-31')
    a=p.parse_args();print(json.dumps(build(a.index,a.index_sha256,a.queue,a.queue_sha256,a.catalogue,a.catalogue_sha256,a.output,a.start,a.end),sort_keys=True))

if __name__=='__main__':main()
