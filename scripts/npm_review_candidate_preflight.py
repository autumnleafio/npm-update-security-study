#!/usr/bin/env python3
"""Count one verified candidate input; no generation, selection or automatic gate clearing."""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import platform
import time
import uuid

import npm_review_openai as artifacts
import npm_review_inputs as inputs
import npm_review_openai_transport as transport

PURPOSE = 'candidate_native_input_preflight'
ENDPOINT = '/v1/responses/input_tokens'
IMPLEMENTATIONS = ('npm_review_candidate_preflight.py', 'npm_review_inputs.py', 'npm_review_readiness.py',
                   'npm_review_openai.py', 'npm_review_openai_transport.py')
BASE_FILES = {'contract.json', 'environment.json', 'started.json'}


def contract_for(bundle, bundle_sha256, limits, limits_sha256):
    """Bind the count to the exact input and explicit, caller-supplied technical limits."""
    bundle, limits = Path(bundle), Path(limits)
    inputs.verify(bundle, bundle_sha256)
    manifest = artifacts.load(bundle / 'manifest.json')
    if limits.is_symlink() or not limits.is_file():
        raise ValueError('Expected a regular limits file')
    raw = limits.read_bytes()
    if artifacts.digest(raw) != limits_sha256:
        raise ValueError('Limits identity changed')
    policy = artifacts.load(limits)
    if (not isinstance(policy, dict) or set(policy) != {
            'schema_version', 'model', 'input_limit', 'context_limit', 'reference'}
            or type(policy['schema_version']) is not int or policy['schema_version'] != 1
            or not isinstance(policy['reference'], str) or not policy['reference'].strip()):
        raise ValueError('Invalid limits policy; a source reference is required')
    request = artifacts.load(bundle / 'request.json')
    body = artifacts.load(bundle / 'token-request.json')
    if policy['model'] != request['model']:
        raise ValueError('Limits model differs from the prepared request')
    reserve = request['max_output_tokens']
    artifacts.integer(reserve, 16, 128000)
    transport.input_fit(0, reserve, input_limit=policy['input_limit'],
                        context_limit=policy['context_limit'])
    if policy['input_limit'] > policy['context_limit'] or reserve > policy['context_limit']:
        raise ValueError('Inconsistent input/context/output limits')
    contract = dict(schema_version=1, purpose=PURPOSE, bundle_sha256=bundle_sha256,
                    case_alias=manifest['aliases']['case'], limits_sha256=limits_sha256,
                    limits=policy, limits_are_caller_supplied=True,
                    request_sha256=artifacts.digest(artifacts.canonical(body)),
                    generation_request_sha256=manifest['files']['request.json'],
                    model=request['model'], output_reserve=reserve,
                    endpoint=ENDPOINT, max_requests=1, generation_requests=0,
                    automatic_retry=False, main_execution_authorized=False,
                    main_input_fit_validated=False, protocol_frozen=False,
                    generation_access_validated=False, eligibility_gate_cleared=False)
    return contract, body


def environment():
    return dict(python=platform.python_version(), system=platform.system(),
                machine=platform.machine(), implementations={
                    name: artifacts.digest((Path(__file__).parent / name).read_bytes())
                    for name in IMPLEMENTATIONS})


def summary(contract, record, *, api_calls):
    return dict(purpose=PURPOSE, bundle_sha256=contract['bundle_sha256'],
                case_alias=contract['case_alias'], status=record['status'],
                reason=record.get('reason'), input_tokens=record.get('input_tokens'),
                fits_recorded_limits=record.get('fits_recorded_limits'),
                api_calls_this_operation=api_calls, generation_requests=0,
                main_input_fit_validated=False, main_execution_authorized=False,
                protocol_frozen=False, generation_access_validated=False,
                eligibility_gate_cleared=False)


def count(bundle, bundle_sha256, limits, limits_sha256, output, *,
          allow_api=False, timeout=120, _post=None):
    if allow_api is not True:
        raise ValueError('Explicit --allow-api is required to send the prepared input')
    artifacts.integer(timeout, 1, 600)
    contract, body = contract_for(bundle, bundle_sha256, limits, limits_sha256)
    transport.load_key()  # Configuration failure before creating any attempt.
    output = Path(output)
    if output.is_symlink():
        raise ValueError('Symlink output rejected')
    # Exclusive directory creation also prevents a concurrent count of this receipt.
    # Use verify to inspect existing outputs; never resend them on resume.
    output.mkdir(parents=True, exist_ok=False)
    artifacts.write_json(output / 'contract.json', contract)
    artifacts.write_json(output / 'environment.json', environment())
    request_id = uuid.uuid4().hex
    artifacts.write_json(output / 'started.json', dict(
        contract_sha256=artifacts.digest(artifacts.canonical(contract)),
        request_sha256=contract['request_sha256'], endpoint=ENDPOINT,
        request_id=request_id, created_at=datetime.now(timezone.utc).isoformat()))
    post = _post if _post is not None else transport.post
    start = time.monotonic()
    record = dict(status='unavailable', reason=None, request_id=request_id,
                  input_tokens=None, fits_recorded_limits=None)
    try:
        reply = post(ENDPOINT, body, request_id=request_id, allow_api=True, timeout=timeout)
    except transport.TransportFailure:
        record.update(status='unknown', reason='transport_outcome_unknown')
    except ValueError:
        record.update(reason='credential_or_request_configuration_error')
    else:
        raw = reply['body']
        record.update({k: reply[k] for k in ('http_status', 'provider_request_id', 'retry_after')})
        record.update(response_sha256=artifacts.digest(raw), response_bytes=len(raw))
        if reply['http_status'] != 200:
            record['reason'] = 'http_' + str(reply['http_status'])
        else:
            try:
                tokens = transport.parse_input_count(raw)
            except ValueError:
                record['reason'] = 'invalid_count_response'
            else:
                policy = contract['limits']
                fit = transport.input_fit(tokens, contract['output_reserve'],
                                          input_limit=policy['input_limit'],
                                          context_limit=policy['context_limit'])
                record.update(status='complete', input_tokens=tokens, fits_recorded_limits=fit)
                artifacts.write(output / 'count-response.json', raw)
    record['elapsed_seconds'] = time.monotonic() - start
    artifacts.write_json(output / 'result.json', record)
    return summary(contract, record, api_calls=1)


def verify_saved(bundle, bundle_sha256, limits, limits_sha256, output):
    """Verify a saved receipt offline. An interrupted attempt never initiates a request."""
    contract, _ = contract_for(bundle, bundle_sha256, limits, limits_sha256)
    output = Path(output)
    if output.is_symlink() or not output.is_dir():
        raise ValueError('Expected a real receipt directory')
    entries = list(output.iterdir())
    if any(p.is_symlink() or not p.is_file() for p in entries):
        raise ValueError('Unexpected receipt entry')
    names = {p.name for p in entries}
    if not names <= BASE_FILES | {'result.json', 'count-response.json'}:
        raise ValueError('Unexpected receipt files')
    if 'contract.json' not in names or artifacts.load(output / 'contract.json') != contract:
        raise ValueError('Receipt contract differs from the prepared input or limits')
    if 'environment.json' not in names:
        raise ValueError('Preparation interrupted before implementation receipt; do not resend automatically')
    env = artifacts.load(output / 'environment.json')
    if env.get('implementations') != environment()['implementations']:
        raise ValueError('Receipt implementation differs')
    if 'started.json' not in names:
        if names != {'contract.json', 'environment.json'}:
            raise ValueError('Result without a started receipt')
        return summary(contract, dict(status='not_started', reason='preparation_interrupted'), api_calls=0)
    started = artifacts.load(output / 'started.json')
    if (started.get('contract_sha256') != artifacts.digest(artifacts.canonical(contract))
            or started.get('request_sha256') != contract['request_sha256']
            or started.get('endpoint') != ENDPOINT or not started.get('request_id')):
        raise ValueError('Started receipt mismatch')
    if 'result.json' not in names:
        return summary(contract, dict(status='unknown', reason='attempt_interrupted'), api_calls=0)
    record = artifacts.load(output / 'result.json')
    if record.get('request_id') != started['request_id']:
        raise ValueError('Result request identity mismatch')
    status = record.get('status')
    if status == 'complete':
        if names != BASE_FILES | {'result.json', 'count-response.json'}:
            raise ValueError('Complete count response is missing')
        raw = (output / 'count-response.json').read_bytes()
        tokens = transport.parse_input_count(raw)
        policy = contract['limits']
        fit = transport.input_fit(tokens, contract['output_reserve'],
                                  input_limit=policy['input_limit'], context_limit=policy['context_limit'])
        if (record.get('response_sha256') != artifacts.digest(raw)
                or record.get('response_bytes') != len(raw) or record.get('http_status') != 200
                or type(record.get('input_tokens')) is not int or record['input_tokens'] != tokens
                or record.get('fits_recorded_limits') is not fit or record.get('reason') is not None):
            raise ValueError('Saved count/fit differs from its response or recorded limits')
    elif status in ('unavailable', 'unknown'):
        if (names != BASE_FILES | {'result.json'} or record.get('input_tokens') is not None
                or record.get('fits_recorded_limits') is not None or not record.get('reason')):
            raise ValueError('Failed/unknown count cannot contain a successful measurement')
    else:
        raise ValueError('Invalid count status')
    result = summary(contract, record, api_calls=0)
    result['result_receipt_sha256'] = artifacts.digest((output / 'result.json').read_bytes())
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('count', 'verify'))
    parser.add_argument('--bundle', type=Path, required=True)
    parser.add_argument('--bundle-sha256', required=True)
    parser.add_argument('--limits', type=Path, required=True)
    parser.add_argument('--limits-sha256', required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--allow-api', action='store_true')
    parser.add_argument('--timeout', type=int, default=120)
    args = parser.parse_args()
    positional = (args.bundle, args.bundle_sha256, args.limits, args.limits_sha256, args.output)
    try:
        if args.action == 'count':
            result = count(*positional, allow_api=args.allow_api, timeout=args.timeout)
        else:
            if args.allow_api:
                raise ValueError('verify is offline; --allow-api is not accepted')
            result = verify_saved(*positional)
    except (ValueError, OSError, KeyError, TypeError) as error:
        # Do not echo malformed artifact values or transport/credential contents.
        raise SystemExit('Preflight validation failed (' + type(error).__name__ + ')') from None
    print(artifacts.canonical(result).decode())
    raise SystemExit(0 if result['status'] == 'complete' and result['fits_recorded_limits'] else 1)


if __name__ == '__main__':
    main()
