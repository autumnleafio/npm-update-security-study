#!/usr/bin/env python3
"""Single-pass aggregation and auditable annotation revisions; no API or target execution."""
import argparse
import copy
import json
from pathlib import Path
import tempfile

import npm_review_openai as artifacts
import npm_review_scoring as core
import npm_review_analysis as arithmetic
import npm_review_main_collection as collection
import npm_review_main_scoring as scoring
import npm_review_single_pass as single


def ref(path, root):
    path = Path(path)
    return dict(path=path.relative_to(root).as_posix(), sha256=collection.digest_file(path))


def pinned(root, reference):
    return arithmetic.pinned(Path(root), reference)


def directory(root, name):
    return single.binding.path_in(Path(root), name, directory=True)


def configuration(root, schedule_ref, contract_ref, policy_ref, criteria_ref):
    schedule = pinned(root, schedule_ref)
    single.verify(root, arithmetic.relative(root, schedule_ref), schedule_ref['sha256'])
    contract = collection.load_contract(arithmetic.relative(root, contract_ref), contract_ref['sha256'])
    core.require(contract.get('generation_design') == 'single_pass_per_case'
                 and contract['conditions'] == schedule['conditions']
                 and contract['settings'] == schedule['settings']
                 and contract['binding_sha256'] == schedule['binding_sha256'], 'Contract differs from single-pass schedule')
    core.require(contract['scoring_policy_sha256'] == policy_ref['sha256']
                 and contract['criteria_set_sha256'] == criteria_ref['sha256'], 'Policy or criteria set differs')
    policy, index = pinned(root, policy_ref), pinned(root, criteria_ref)
    core.require(policy.get('generation_design') == 'single_pass_per_case', 'Wrong scoring design')
    ids = {c['case_id'] for c in schedule['cases']}
    core.require(set(core.by_id(index['cases'], 'case_id')) == ids, 'Criterion roster differs')
    return schedule, contract, policy, index


def prepare(root, schedule_path, schedule_hash, contract_path, contract_hash,
            policy_path, policy_hash, criteria_path, criteria_hash, output):
    root = Path(root).resolve(strict=True)
    def reference(path, expected):
        result = ref(Path(path), root)
        core.require(result['sha256'] == expected, 'Preparation reference changed')
        return result
    refs = dict(schedule=reference(schedule_path, schedule_hash), contract=reference(contract_path, contract_hash),
                policy=reference(policy_path, policy_hash), criteria=reference(criteria_path, criteria_hash))
    schedule, contract, _, _ = configuration(root, *[refs[k] for k in ('schedule','contract','policy','criteria')])
    roster = dict(schema_version=1, purpose='single_pass_analysis_roster', generation_design='single_pass_per_case',
                  **refs, cases=[dict(case_id=c['case_id'], artifacts=None) for c in schedule['cases']])
    artifacts.write_json(output, roster)
    return dict(roster_sha256=collection.digest_file(output), cases=len(roster['cases']),
                main_results=contract['purpose']=='main_generation_contract', api_calls=0)


def validate_revisions(root, references, packet_path, packet_hash, annotation_hash):
    last = None
    for reference in references:
        record = pinned(root, reference)
        core.require(record.get('purpose')=='annotation_revision' and record['packet_sha256']==packet_hash
                     and record.get('independent_adjudication_claimed') is False, 'Wrong revision binding')
        before, after = pinned(root, record['parent_annotation']), pinned(root, record['annotation'])
        core.require(before['packet_sha256']==after['packet_sha256']==packet_hash
                     and before['purpose']==after['purpose'], 'Revision changed packet or purpose')
        if last is not None:
            core.require(record['parent_annotation']['sha256']==last, 'Disconnected revision chain')
        changed = sorted(m for m in core.METHODS if before['methods'][m]!=after['methods'][m])
        core.require(changed and set(record['reasons'])==set(changed)
                     and all(core.nonempty(x) for x in record['reasons'].values()), 'Incomplete revision rationale')
        core.require(record['changed_methods']==changed, 'Revision change inventory differs')
        with tempfile.TemporaryDirectory(prefix='npm-revision-check-') as tmp:
            tmp=Path(tmp).resolve()
            before_score=scoring.score(packet_path,packet_hash,arithmetic.relative(root,record['parent_annotation']),
                                       record['parent_annotation']['sha256'],tmp/'before.json')
            after_score=scoring.score(packet_path,packet_hash,arithmetic.relative(root,record['annotation']),
                                      record['annotation']['sha256'],tmp/'after.json')
        core.require(record['before_metrics']=={m:before_score['methods'][m]['metrics'] for m in changed}
                     and record['after_metrics']=={m:after_score['methods'][m]['metrics'] for m in changed},
                     'Revision metrics differ from annotations')
        last = record['annotation']['sha256']
    core.require(last is None or last==annotation_hash, 'Revision chain does not end at active annotation')


def revise(root, packet_path, packet_hash, parent_path, parent_hash, proposed_path, proposed_hash,
           reasons_path, output):
    root = Path(root).resolve(strict=True)
    before = core.load_pinned(parent_path, parent_hash)
    after = core.load_pinned(proposed_path, proposed_hash)
    reasons = artifacts.load(reasons_path)
    core.require(before['packet_sha256']==after['packet_sha256']==packet_hash
                 and before['purpose']==after['purpose'], 'Revision changed packet or purpose')
    changed = sorted(m for m in core.METHODS if before['methods'][m]!=after['methods'][m])
    core.require(changed and isinstance(reasons,dict) and set(reasons)==set(changed)
                 and all(core.nonempty(x) for x in reasons.values()), 'Reasons required for every changed method')
    with tempfile.TemporaryDirectory(prefix='npm-revision-') as temp:
        temp = Path(temp).resolve()
        old = scoring.score(packet_path,packet_hash,parent_path,parent_hash,temp/'before.json')
        new = scoring.score(packet_path,packet_hash,proposed_path,proposed_hash,temp/'after.json')
    out = Path(output)
    core.require(not any(p.is_symlink() for p in (out,*out.parents)), 'Symlink output')
    out.mkdir(parents=True,exist_ok=False)
    artifacts.write_json(out/'annotation.json',after)
    receipt = dict(schema_version=1,purpose='annotation_revision',packet_sha256=packet_hash,
                   parent_annotation=ref(Path(parent_path),root),annotation=ref(out/'annotation.json',root),
                   reasons=reasons,changed_methods=changed,
                   before_metrics={m:old['methods'][m]['metrics'] for m in changed},
                   after_metrics={m:new['methods'][m]['metrics'] for m in changed},
                   independent_adjudication_claimed=False,api_calls=0)
    artifacts.write_json(out/'revision.json',receipt)
    # The serialized annotation has a new byte identity; score that exact saved file.
    scoring.score(packet_path,packet_hash,out/'annotation.json',receipt['annotation']['sha256'],out/'report.json')
    return dict(revision_sha256=collection.digest_file(out/'revision.json'), changed_methods=changed,api_calls=0)


def aggregate(root, roster_path, roster_hash, output):
    root = Path(root).resolve(strict=True)
    roster = core.load_pinned(roster_path,roster_hash)
    core.require(roster.get('schema_version')==1 and roster.get('purpose')=='single_pass_analysis_roster'
                 and roster.get('generation_design')=='single_pass_per_case', 'Wrong analysis roster')
    schedule, contract, policy, index = configuration(root, *[roster[k] for k in ('schedule','contract','policy','criteria')])
    rows = core.by_id(roster['cases'],'case_id'); expected = core.by_id(schedule['cases'],'case_id')
    core.require(set(rows)==set(expected), 'Every scheduled case must be represented exactly once')
    criteria = core.by_id(index['cases'],'case_id'); cases=[]
    with tempfile.TemporaryDirectory(prefix='npm-main-analysis-') as temp:
        temp = Path(temp).resolve()
        for identity in sorted(rows):
            case = expected[identity]; row = rows[identity]
            result = dict(case_id=identity,stratum=case['stratum'],campaign_or_package_group=case['group_id'],
                          source_route=case['source_route'],canonical_package=case['canonical_package'],
                          base_version=case['base_version'],head_version=case['head_version'])
            core.require(set(row)=={'case_id','artifacts'},'Unexpected roster row')
            refs = row['artifacts']
            if refs is None:
                result.update(report_status='not_reported',report=None);cases.append(result);continue
            core.require(set(refs)=={'packet','annotation','report','llm_run','guarddog_run','guarddog_manifest_hash','revisions'},
                         'Incomplete artifact set')
            packet = pinned(root,refs['packet']); original_report = pinned(root,refs['report'])
            item = criteria[identity]
            # Reconstruct the packet from exact sources and actual saved method outputs.
            # Rehashed hand-edited scores or invented response text cannot bypass this.
            rebuilt = temp/identity
            scoring.prepare(directory(root,case['bundle']),case['bundle_sha256'],
                single.binding.path_in(root,item['criteria']),item['criteria_sha256'],
                arithmetic.relative(root,roster['policy']),roster['policy']['sha256'],
                arithmetic.relative(root,roster['contract']),roster['contract']['sha256'],
                directory(root,schedule['requests_directory']),identity+'-r0',rebuilt,
                arithmetic.relative(root,roster['criteria']),
                llm_run=directory(root,refs['llm_run']) if refs['llm_run'] else None,
                guarddog_run=directory(root,refs['guarddog_run']) if refs['guarddog_run'] else None,
                guarddog_manifest_hash=refs['guarddog_manifest_hash'])
            core.require(packet==artifacts.load(rebuilt/'packet.json'), 'Saved packet differs from collected evidence')
            actual = packet['criteria']['case']
            core.require(all(actual[k]==result[k] for k in arithmetic.IDENTITY), 'Case metadata differs from schedule')
            validate_revisions(root,refs['revisions'],arithmetic.relative(root,refs['packet']),refs['packet']['sha256'],refs['annotation']['sha256'])
            report = scoring.score(arithmetic.relative(root,refs['packet']),refs['packet']['sha256'],
                                   arithmetic.relative(root,refs['annotation']),refs['annotation']['sha256'],rebuilt/'recomputed.json')
            core.require(report==original_report,'Saved scores differ from annotations')
            # Adapt only the in-memory view for existing descriptive arithmetic.
            report = copy.deepcopy(report);report['paired_quality_available']=report['paired_common_risk_capture'] is not None
            result.update(report_status='verified',report=report,revision_count=len(refs['revisions']))
            cases.append(result)
    result = dict(schema_version=1,purpose='single_pass_main_analysis',
                  main_results=contract['purpose']=='main_generation_contract',
                  roster_sha256=roster_hash,schedule_sha256=roster['schedule']['sha256'],
                  cases=cases,overall=arithmetic.summarize(cases),
                  strata={s:arithmetic.summarize([c for c in cases if c['stratum']==s]) for s in sorted({c['stratum'] for c in cases})},
                  source_routes={s:arithmetic.summarize([c for c in cases if c['source_route']==s]) for s in sorted({c['source_route'] for c in cases})},
                  implementations={**scoring.implementations(),
                      'npm_review_main_analysis.py':collection.digest_file(Path(__file__)),
                      'npm_review_analysis.py':collection.digest_file(Path(arithmetic.__file__))},
                  response_stability_measured=False,actual_independence_established=False,
                  semantic_judgments='supplied_annotations_not_automatically_validated',
                  independent_adjudication_claimed=False,api_calls=0,target_execution=False)
    artifacts.write_json(output,result)
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__);sub=parser.add_subparsers(dest='action',required=True)
    p=sub.add_parser('prepare')
    for name in ('root','schedule-path','schedule-hash','contract-path','contract-hash','policy-path','policy-hash','criteria-path','criteria-hash','output'):
        p.add_argument('--'+name,required=True)
    p=sub.add_parser('aggregate')
    for name in ('root','roster-path','roster-hash','output'):p.add_argument('--'+name,required=True)
    p=sub.add_parser('revise')
    for name in ('root','packet-path','packet-hash','parent-path','parent-hash','proposed-path','proposed-hash','reasons-path','output'):
        p.add_argument('--'+name,required=True)
    args=vars(parser.parse_args());action=args.pop('action')
    result={'prepare':prepare,'aggregate':aggregate,'revise':revise}[action](**args)
    print(json.dumps({k:v for k,v in result.items() if k not in ('cases','overall','strata','source_routes','implementations')}))


if __name__=='__main__':main()
