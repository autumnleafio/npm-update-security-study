#!/usr/bin/env python3
"""Offline development exercise; creates only inert synthetic text artifacts."""
import argparse
from pathlib import Path
import platform

import npm_review_openai as runner


def check(output):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    for state, version, value in [('base', '1.0.0', 1), ('head', '1.0.1', 2)]:
        source = output / 'sources' / state
        source.mkdir(parents=True)
        runner.write_json(source / 'package.json', {'name': 'example-component', 'version': version})
        runner.write(source / 'index.js', f'module.exports = {value};\n'.encode())
    bundle = output / 'bundle'
    prepared = runner.prepare(output / 'sources/base', output / 'sources/head', bundle)
    anchor = prepared['bundle_sha256']
    runner.verify(bundle, anchor)
    run = output / 'run'
    failure = runner.collect_mock(bundle, anchor, run, 'incomplete')
    complete = runner.collect_mock(bundle, anchor, run, 'complete',
                                   retry_reason='Synthetic recovery exercise')
    resume = runner.collect_mock(bundle, anchor, run, 'timeout')
    summary = runner.summarize(bundle, anchor, run)
    if (failure['status'] != 'unavailable' or complete['status'] != 'complete'
            or resume != {'status': 'already_complete', 'calls': 0}
            or summary['attempts'] != 2 or summary['complete'] != 1):
        raise ValueError('Development lifecycle verification failed')
    if (run / 'attempt-0001/answer.txt').exists() or (run / 'attempt-0001/response.json').exists():
        raise ValueError('Partial response was incorrectly retained')
    duplicate = runner.prepare(output / 'sources/base', output / 'sources/head', output / 'reprepared')
    if duplicate != prepared:
        raise ValueError('Development preparation is not deterministic')
    receipt = dict(status='passed', purpose='development_only', api_calls=0,
                   target_code_execution=False, native_input_fit_validated=False,
                   account_access_validated=False, main_execution_authorized=False,
                   prepared=prepared, summary=summary, resume=resume,
                   python=platform.python_version(), machine=platform.machine(),
                   implementation_sha256=runner.implementation_hash())
    runner.write_json(output / 'development-check.json', receipt)
    return receipt


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    print(runner.canonical(check(parser.parse_args().output)).decode())
