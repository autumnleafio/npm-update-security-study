#!/usr/bin/env python3
"""Prepare a single-pass schedule from immutable, previously verified evidence.

The historical binding may contain repeat conditions. This prospective schedule
supersedes that execution plan without rewriting evidence or making API calls.
"""
import argparse
import json
from pathlib import Path

import npm_review_openai as artifacts
import npm_review_study_binding as binding

PURPOSE = 'selected_single_pass_schedule'


def build(root, directory, binding_hash):
    root = Path(root).resolve(strict=True)
    directory = Path(directory)
    binding.verify(root, directory, binding_hash)
    previous = artifacts.load(directory / 'binding.json')
    cases = previous['cases']
    conditions = [dict(case_id=c['case_id'], condition_id=c['case_id']+'-r0',
                       repetition=0, request_file=c['case_id']+'.json',
                       request_sha256=c['request_sha256']) for c in cases]
    original = [{**c, 'request_file': Path(c['request_file']).name}
                for c in previous['conditions'] if c['repetition'] == 0]
    binding.require(conditions == original, 'Initial requests changed')
    return dict(schema_version=1, purpose=PURPOSE, generation_design='single_pass_per_case',
                binding_directory=directory.relative_to(root).as_posix(), binding_sha256=binding_hash,
                selection=previous['selection'], counts=previous['counts'],
                requests_directory=(directory/'requests').relative_to(root).as_posix(),
                cases=cases, conditions=conditions, settings=previous['settings'],
                planned_llm_conditions=len(cases), additional_repeat_conditions=0,
                baseline_state_scans=2*len(cases), outcomes_used=False,
                response_stability_measured=False, protocol_frozen=False, executable=False,
                reason='User-approved removal of partial repetition experiment before main outcomes.',
                implementation_sha256=binding.sha(Path(__file__)),
                api_calls=0, detector_runs=0, target_code_executed=False)


def prepare(root, directory, binding_hash, output):
    schedule = build(root, directory, binding_hash)
    output = Path(output)
    binding.require(not any(p.is_symlink() for p in (output, *output.parents)), 'Symlink output rejected')
    artifacts.write_json(output, schedule)
    return dict(schedule_sha256=binding.sha(output), cases=len(schedule['cases']),
                planned_llm_conditions=len(schedule['conditions']), additional_repeat_conditions=0)


def verify(root, schedule_path, expected):
    schedule_path = Path(schedule_path)
    binding.require(binding.sha(schedule_path) == expected, 'Schedule identity changed')
    schedule = artifacts.load(schedule_path)
    directory = binding.path_in(Path(root), schedule['binding_directory'], directory=True)
    binding.require(schedule == build(root, directory, schedule['binding_sha256']), 'Schedule no longer reproducible')
    return dict(status='verified_single_pass_schedule', cases=len(schedule['cases']),
                planned_llm_conditions=len(schedule['conditions']), additional_repeat_conditions=0,
                response_stability_measured=False, api_calls=0, target_code_executed=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    p = sub.add_parser('prepare')
    for field in ('root', 'directory', 'binding-hash', 'output'): p.add_argument('--'+field, required=True)
    p = sub.add_parser('verify')
    for field in ('root', 'schedule-path', 'expected'): p.add_argument('--'+field, required=True)
    args = vars(parser.parse_args()); action = args.pop('action')
    print(json.dumps({'prepare': prepare, 'verify': verify}[action](**args)))


if __name__ == '__main__':
    main()
