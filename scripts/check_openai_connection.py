#!/usr/bin/env python3
"""Explicit, bounded API connection diagnostic; never accepts research sources."""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import platform
import time
import uuid

import npm_review_openai as artifacts
import npm_review_openai_transport as transport


def request_body():
    return dict(model='gpt-6.1-sol', instructions='Return only the word OK.',
                input='Connection check.', reasoning={'effort': 'medium'},
                max_output_tokens=512, store=False, stream=False, background=False,
                truncation='disabled', tools=[])


def check(output, *, allow_api=False, _post=None):
    if allow_api is not True:
        raise ValueError('Explicit --allow-api is required for the connection check')
    transport.load_key()  # Configuration failure before creating an attempt.
    post = _post if _post is not None else transport.post
    output = Path(output)
    if output.is_symlink():
        raise ValueError('Symlink output rejected')
    output.mkdir(parents=True, exist_ok=False)  # Never silently retry or overwrite.
    request = request_body()
    count_request = {k: request[k] for k in ('model', 'instructions', 'input', 'reasoning')}
    artifacts.write_json(output / 'request.json', request)
    artifacts.write_json(output / 'token-request.json', count_request)
    implementations = {name: artifacts.digest((Path(__file__).parent / name).read_bytes())
                       for name in ('check_openai_connection.py', 'npm_review_openai_transport.py', 'npm_review_openai.py')}
    artifacts.write_json(output / 'environment.json', dict(
        purpose='connection_diagnostic_only', python=platform.python_version(),
        system=platform.system(), machine=platform.machine(), implementations=implementations,
        max_requests=2, max_generation_requests=1, automatic_retry=False,
        target_code_execution=False, main_execution_authorized=False))
    result = dict(purpose='connection_diagnostic_only', status='unavailable',
                  requests_attempted=0, native_input_tokens=None,
                  generation_access_validated=False, main_input_fit_validated=False,
                  main_execution_authorized=False)
    for phase, endpoint, body in [('count', '/v1/responses/input_tokens', count_request),
                                  ('generation', '/v1/responses', request)]:
        request_id = uuid.uuid4().hex
        artifacts.write_json(output / (phase + '-started.json'), dict(
            endpoint=endpoint, request_id=request_id,
            request_sha256=artifacts.digest(artifacts.canonical(body)),
            created_at=datetime.now(timezone.utc).isoformat()))
        result['requests_attempted'] += 1
        start = time.monotonic()
        try:
            reply = post(endpoint, body, request_id=request_id, allow_api=True, timeout=120)
        except transport.TransportFailure as error:
            record = dict(status='unknown', reason=str(error))
        except ValueError:
            record = dict(status='unavailable', reason='credential_or_request_configuration_error')
        else:
            raw = reply['body']
            record = {k: reply[k] for k in ('http_status', 'request_id', 'provider_request_id', 'retry_after')}
            record.update(response_sha256=artifacts.digest(raw), response_bytes=len(raw))
            if reply['http_status'] != 200:
                record.update(status='unavailable', reason='http_' + str(reply['http_status']))
            elif phase == 'count':
                try:
                    count = transport.parse_input_count(raw)
                except ValueError:
                    record.update(status='unavailable', reason='invalid_count_response')
                else:
                    # Diagnostic guard, not a model context-limit claim.
                    result['native_input_tokens'] = count
                    record.update(status='complete' if count <= 1024 else 'unavailable',
                                  reason=None if count <= 1024 else 'diagnostic_count_guard', input_tokens=count)
                    artifacts.write(output / 'count-response.json', raw)
            else:
                status, reason, answer, metadata = artifacts.assess(raw)
                record.update(status=status, reason=reason, provider_metadata=metadata)
                if status == 'complete':
                    artifacts.write(output / 'response.json', raw)
                    artifacts.write(output / 'answer.txt', answer.encode())
                    record['answer_sha256'] = artifacts.digest(answer.encode())
                    result['generation_access_validated'] = True
                    result['exact_ok_answer'] = answer.strip() == 'OK'
        record['elapsed_seconds'] = time.monotonic() - start
        artifacts.write_json(output / (phase + '-result.json'), record)
        result['status'] = record['status']
        if record['status'] != 'complete':
            break
    artifacts.write_json(output / 'result.json', result)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--allow-api', action='store_true')
    args = parser.parse_args()
    try:
        result = check(args.output, allow_api=args.allow_api)
    except (ValueError, OSError) as error:
        raise SystemExit(str(error)) from None
    print(artifacts.canonical(result).decode())
    raise SystemExit(0 if result['status'] == 'complete' else 1)
