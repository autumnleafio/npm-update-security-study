#!/usr/bin/env python3
"""Offline scoring adapter for validated main criteria and saved complete outputs.

Judgments are supplied annotations, never an automatic semantic oracle. Reuses
validated arithmetic from the development scorer without relabeling mock results.
"""
from pathlib import Path

import npm_review_openai as artifacts
import npm_review_scoring as scoring
import npm_review_main_criteria as criteria_schema
import npm_review_main_collection as collection


def prepare(bundle, bundle_hash, criteria_path, criteria_hash, policy_path, policy_hash,
            contract_path, contract_hash, requests, condition_id, output, criteria_index_path, *, llm_run=None,
            guarddog_run=None, guarddog_manifest_hash=None):
    import npm_review_inputs as inputs
    inputs.verify(bundle,bundle_hash)
    evidence=artifacts.load(Path(bundle)/'evidence.json')
    criteria=scoring.load_pinned(criteria_path,criteria_hash)
    policy=scoring.load_pinned(policy_path,policy_hash)
    criteria_schema.validate(criteria,evidence,policy)
    audit=artifacts.load(Path(bundle)/'audit.json')
    scoring.require(criteria['source_record_sha256']==artifacts.digest(artifacts.canonical(audit['criteria_record'])),
                    'Criteria source record differs from original review')
    scoring.require(criteria['bundle_sha256']==bundle_hash,'Criteria bundle differs')
    contract=collection.load_contract(contract_path,contract_hash)
    condition,_=collection.request_for(contract,requests,condition_id)
    scoring.require(condition['case_id']==criteria['case']['case_id'],'Scoring case differs from condition')
    index=scoring.load_pinned(criteria_index_path,contract['criteria_set_sha256'])
    entries=[x for x in index['cases'] if x['case_id']==condition['case_id']]
    scoring.require(len(entries)==1 and entries[0]['criteria_sha256']==criteria_hash
                    and entries[0]['evidence_sha256']==collection.digest_file(Path(bundle)/'evidence.json'),
                    'Criteria or evidence not in the frozen criterion set')
    scoring.require(condition['request_sha256']==collection.digest_file(Path(bundle)/'request.json'),
                    'Collection input differs from scored evidence')
    scoring.require(contract['scoring_policy_sha256']==policy_hash,'Scoring policy differs from collection contract')
    simulated=contract['purpose']=='collection_development_contract'
    llm=scoring.missing('not_collected')
    if llm_run is not None:
        verified=collection.verify(contract_path,contract_hash,requests,condition_id,llm_run)
        llm['attempts']=verified['attempts'];llm['reason']=verified['status']
        if verified['status']=='unknown':llm['status']='unknown'
        if verified['status']=='complete':
            attempt=Path(llm_run)/f"attempt-{len(verified['attempts']):04d}"
            llm.update(status='complete',reason=None,documents={'answer':(attempt/'answer.txt').read_text()},
                       provenance={'response_sha256':collection.digest_file(attempt/'response.json'),
                                   'answer_sha256':collection.digest_file(attempt/'answer.txt')})
    if guarddog_run is not None:
        gd_manifest=scoring.load_pinned(Path(guarddog_run)/'manifest.json',guarddog_manifest_hash)
        scoring.require({k:gd_manifest[k] for k in ('image_id','isolation','profile')}==contract['baseline'],
                        'Baseline configuration differs from frozen protocol')
    gd=scoring.guarddog_saved(evidence,guarddog_run,guarddog_manifest_hash)
    purpose='main_scoring_simulation' if simulated else 'main_saved_output_scoring'
    packet=dict(schema_version=1,purpose=purpose,main_results=not simulated,repetition=condition['repetition'],
                condition_id=condition_id,contract_sha256=contract_hash,bundle_sha256=bundle_hash,
                criteria_sha256=criteria_hash,policy_sha256=policy_hash,criteria=criteria,evidence=evidence,policy=policy,
                methods={'llm-source':llm,'guarddog-local-source':gd},
                implementation_hashes=implementations())
    out=Path(output)
    scoring.require(not any(p.is_symlink() for p in (out,*out.parents)), 'Symlink output path')
    out.mkdir(parents=True,exist_ok=False)
    artifacts.write_json(out/'packet.json',packet)
    packet_hash=collection.digest_file(out/'packet.json')
    annotation=dict(schema_version=1,purpose=purpose,packet_sha256=packet_hash,
                    methods={m:dict(review_status='pending',claims=[],findings=[],coverage=[],action=None)
                             for m in scoring.METHODS})
    artifacts.write_json(out/'annotation-template.json',annotation)
    return dict(packet_sha256=packet_hash,main_results=not simulated,scored=False)


def implementations():
    names=('npm_review_main_scoring.py','npm_review_main_criteria.py','npm_review_scoring.py','run_guarddog_pair.py')
    return {**collection.implementations(),**{n:collection.digest_file(Path(__file__).parent/n) for n in names}}


def score(packet_path,packet_hash,annotation_path,annotation_hash,output):
    packet=scoring.load_pinned(packet_path,packet_hash)
    scoring.require(packet.get('purpose') in ('main_saved_output_scoring','main_scoring_simulation'),
                    'Unexpected scoring packet')
    is_main=packet['purpose']=='main_saved_output_scoring'
    scoring.require(packet.get('main_results') is is_main and packet['implementation_hashes']==implementations(),
                    'Scoring implementation or result class changed')
    criteria,evidence,policy=(packet[k] for k in ('criteria','evidence','policy'))
    checkpoints=criteria_schema.validate(criteria,evidence,policy)
    annotation=scoring.load_pinned(annotation_path,annotation_hash)
    scoring.require(annotation.get('purpose')==packet['purpose'] and annotation.get('schema_version')==1
                    and annotation.get('packet_sha256')==packet_hash,'Annotation binding differs')
    scoring.require(set(annotation['methods'])==set(packet['methods'])==set(scoring.METHODS),'Methods differ')
    reports={m:scoring.score_method(m,packet['methods'][m],annotation['methods'][m],criteria,evidence,policy)
             for m in scoring.METHODS}
    for report in reports.values():report['main_results']=is_main
    common=[i for i,c in checkpoints.items() if c['kind']=='risk_checkpoint'
            and all(c['applicability'][m]['applicable'] for m in scoring.METHODS)]
    paired=all(x['acquisition_status']=='complete' and x['metrics'] is not None for x in reports.values())
    result=dict(schema_version=1,purpose=packet['purpose'],main_results=is_main,
                packet_sha256=packet_hash,annotation_sha256=annotation_hash,case_id=criteria['case']['case_id'],
                condition_id=packet['condition_id'],repetition=packet['repetition'],
                stratum=criteria['case']['stratum'],source_route=criteria['case'].get('source_route'),
                campaign_or_package_group=criteria['case']['campaign_or_package_group'],methods=reports,
                paired_common_risk_capture={m:scoring.coverage_metrics([reports[m]['checkpoint_statuses'][i] for i in common])
                                           for m in scoring.METHODS} if paired else None,
                semantic_judgments='supplied_annotations_not_automatically_validated',
                independent_adjudication_claimed=False,api_calls=0,target_execution=False)
    artifacts.write_json(output,result);return result


def main():
    import argparse,json
    p=argparse.ArgumentParser(description=__doc__);commands=p.add_subparsers(dest='action',required=True)
    prep=commands.add_parser('prepare')
    for field in ('bundle','bundle-hash','criteria-path','criteria-hash','policy-path','policy-hash',
                  'contract-path','contract-hash','requests','condition-id','output','criteria-index-path'):
        prep.add_argument('--'+field,required=True)
    for field in ('llm-run','guarddog-run','guarddog-manifest-hash'):prep.add_argument('--'+field)
    scores=commands.add_parser('score')
    for field in ('packet-path','packet-hash','annotation-path','annotation-hash','output'):
        scores.add_argument('--'+field,required=True)
    args=vars(p.parse_args());action=args.pop('action');result={'prepare':prepare,'score':score}[action](**args)
    print(json.dumps({k:v for k,v in result.items() if k not in ('methods',)}))


if __name__=='__main__':main()
