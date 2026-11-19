#!/usr/bin/env python3
"""Freeze the validated single-pass protocol without collecting main outcomes."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess

import npm_review_openai as a
import npm_review_main_collection as collection
import npm_review_main_criteria as criteria
import npm_review_main_analysis as analysis
import npm_review_single_pass as single

PYTHON_IMAGE='sha256:233de06753d30d120b1a3ce359d8d3be8bda78524cd8f520c99883bfe33964cf'
BASELINE_IMAGE='sha256:c3a5a9139dbb6bb1d1cb5ed4d32eabf90a2ea3420f04b29138ee62d9ba82ee3e'


def freeze(root, output):
    root=Path(root).resolve(strict=True);out=Path(output);sha=collection.digest_file
    c=root/'results/npm-review-v5-corpus-20261113';prior=c/'single-pass-20261117'
    sv=a.load(prior/'validation.json');schedule=a.load(prior/'schedule.json')
    single.verify(root,prior/'schedule.json',sv['schedule_sha256'])
    av=a.load(c/'main-analysis-20261118/validation.json')
    for name,digest in av['implementations'].items():
        collection.require(sha(root/name)==digest,'Analysis implementation changed')
    dv=a.load(c/'output-validation-20261118/validation.json')
    for name,digest in dv['receipts'].items():
        collection.require(sha(c/'output-validation-20261118'/name)==digest,'Development receipt changed')
    collection.require(dv['complete_answers']==1 and dv['output_setting_accepted'] and dv['annotation_claims']==14
                       and dv['host_tests_passed']==dv['docker_tests_passed']==60,'Development validation incomplete')
    pilot=a.load(c/'output-validation-20261118/prepared/request.json')
    collection.require({k:v for k,v in pilot.items() if k!='input'}==schedule['settings'],'Pilot settings differ')
    collection.require(len(schedule['conditions'])==21 and all(x['repetition']==0 for x in schedule['conditions']),
                       'Expected 21 single-pass conditions')
    environment={}
    for name,image in [('python',PYTHON_IMAGE),('guarddog',BASELINE_IMAGE)]:
        p=subprocess.run(['docker','image','inspect',image,'--format','{{.Id}} {{.Os}}/{{.Architecture}}'],
                         capture_output=True,check=True,text=True,timeout=30)
        collection.require(p.stdout.strip()==image+' linux/arm64','Execution image identity/platform differs')
        environment[name]=dict(image_id=image,platform='linux/arm64')
    policy_path=root/'policies/npm-review-scoring-v5-single-pass.json'
    criteria.verify_set(root,prior/'criteria-manifest.json',sv['criteria_manifest_sha256'],policy_path,sv['scoring_policy_sha256'])
    collection.require(not any(p.is_symlink() for p in (out,*out.parents)),'Symlink output')
    out.mkdir(parents=True,exist_ok=False)
    policy=a.load(policy_path);policy.update(status='frozen_before_main_outcomes',policy_id='npm-review-scoring-v5-single-pass-frozen',
        source_policy_sha256=sha(policy_path))
    a.write_json(out/'scoring-policy.json',policy)
    index=a.load(prior/'criteria-manifest.json');index.update(policy_sha256=sha(out/'scoring-policy.json'),full_protocol_frozen=True,
        supersedes=dict(path=str((prior/'criteria-manifest.json').relative_to(root)),sha256=sha(prior/'criteria-manifest.json')))
    a.write_json(out/'criteria-manifest.json',index)
    baseline=dict(image_id=BASELINE_IMAGE,isolation='docker',profile='upstream_local_source_only_no_registry_metadata')
    protocol=dict(schema_version=1,status='frozen_before_main_outcomes',frozen_at=datetime.now(timezone.utc).isoformat(),
        generation_design='single_pass_per_case',schedule_sha256=sha(prior/'schedule.json'),
        selected_manifest_sha256=schedule['selection']['sha256'],criteria_manifest_sha256=sha(out/'criteria-manifest.json'),
        scoring_policy_sha256=sha(out/'scoring-policy.json'),settings=schedule['settings'],environment=environment,baseline=baseline,
        baseline_upstream=dict(commit='e5271b716a8e2d1fa80a9b24ae9932b91d4ae51f',version='3.2.0',unchanged_rules=55,
            scope_receipt_sha256=sha(c/'semantic-controls-20261115/guarddog-prospective-scope.json'),
            path_receipt_sha256=sha(c/'continuous-review-20261115/guarddog-path-contract.json')),
        llm_recovery=dict(max_attempts_per_case=2,timeout_seconds=600,concurrency=1,automatic_retry=False,
            eligible_reasons=list(collection.RETRYABLE),explicit_reason_required=True,unknown_outcome_retry=False,
            completed_answer_regeneration=False,partial_answer_scoring=False,partial_answer_storage=False),
        baseline_execution=dict(state_scans=42,timeout_per_state_seconds=300,max_attempts_per_case=1,network='none',
            root_scope='Original package directory; unchanged upstream path filtering.',target_execution=False),
        scoring=dict(checkpoints='Source-grounded frozen elements; annotations include exact quotations and reasons.',
            common_risk_checkpoints=16,llm_context_items=49,annotation_revision='Append-only reasons and before/after recomputation.',
            independent_adjudication_claimed=False,reviewer_capacity_estimated=False,
            workload='Retain all 21 cases. The timed small-pair exercise does not define a sample cap or human labor estimate.'),
        analysis=dict(unit='One selected base/head pair',case_weighting='Equal weight for defined case ratios',
            missingness='Unavailable, unknown, unreported and pending remain separate; quality ratios stay undefined.',
            paired='Both methods completely assessed; only common applicable risk checkpoints.',
            response_stability=False,population_generalization=False,statistical_superiority_test=False,
            source_routes='Report vendor-assisted, historical and recent-screen routes without assuming discovery independence.'),
        output_validation_sha256=sha(c/'output-validation-20261118/validation.json'),
        analysis_validation_sha256=sha(c/'main-analysis-20261118/validation.json'),
        limitations=['A small development response does not guarantee completion for every large input.',
            'No human annotation throughput or independent rater agreement is established.',
            'Known public incidents, discovery overlap, availability and root-source limits constrain inference.'],
        main_answers_at_freeze=0,main_detector_runs_at_freeze=0,
        change_control='Do not tune prompts, source scope, criteria, case selection or output allowance after outcomes. Record any necessary prospective protocol amendment separately.',
        implementations={**analysis.scoring.implementations(),'npm_review_main_analysis.py':sha(Path(analysis.__file__)),
                         'freeze_npm_review_protocol.py':sha(Path(__file__))})
    a.write_json(out/'protocol.json',protocol)
    contract=dict(schema_version=1,purpose='main_generation_contract',generation_design='single_pass_per_case',
        protocol_frozen=True,validation_complete=True,implementations=collection.implementations(),
        binding_sha256=schedule['binding_sha256'],criteria_set_sha256=sha(out/'criteria-manifest.json'),
        scoring_policy_sha256=sha(out/'scoring-policy.json'),protocol_sha256=sha(out/'protocol.json'),
        validation_sha256=sha(c/'output-validation-20261118/validation.json'),max_attempts=2,timeout=600,
        automatic_retry=False,uncertain_retry_allowed=False,retryable_reasons=list(collection.RETRYABLE),
        settings=schedule['settings'],conditions=schedule['conditions'],baseline=baseline)
    a.write_json(out/'collection-contract.json',contract)
    loaded=collection.load_contract(out/'collection-contract.json',sha(out/'collection-contract.json'))
    for condition in schedule['conditions']:
        collection.request_for(loaded,root/schedule['requests_directory'],condition['condition_id'])
    criteria.verify_set(root,out/'criteria-manifest.json',sha(out/'criteria-manifest.json'),out/'scoring-policy.json',sha(out/'scoring-policy.json'))
    analysis.prepare(root,prior/'schedule.json',sha(prior/'schedule.json'),out/'collection-contract.json',sha(out/'collection-contract.json'),
        out/'scoring-policy.json',sha(out/'scoring-policy.json'),out/'criteria-manifest.json',sha(out/'criteria-manifest.json'),out/'analysis-roster-template.json')
    result=dict(status='single_pass_protocol_frozen_before_main_outcomes',protocol_frozen=True,planned_llm_conditions=21,
        additional_repeat_conditions=0,requests_verified=21,criteria_verified=21,baseline_state_scans=42,
        main_answers=0,main_detector_runs=0,api_calls=0,target_execution=False,
        files={p.name:sha(p) for p in sorted(out.iterdir()) if p.is_file()})
    a.write_json(out/'freeze-validation.json',result)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',required=True);p.add_argument('--output',required=True)
    print(json.dumps(freeze(**vars(p.parse_args()))))
