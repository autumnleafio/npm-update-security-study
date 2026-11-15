"""Development Responses transport; fixed origin, no automatic requests/retries.

The mock runner stays offline. Only the explicit connection check invokes this
adapter; main-study collection is not implemented by this module.
"""
import json
from http.client import HTTPException
import os
import stat
import re
import ssl
import urllib.error
import urllib.request

ORIGIN = 'https://api.openai.com'
ENDPOINTS = ('/v1/responses', '/v1/responses/input_tokens')
MAX_RESPONSE_BYTES = 8 * 1024 * 1024


def load_key():
    """Load an owner-only regular file, or an explicit environment credential.

    No key value, fingerprint or length is logged. File configuration never falls
    back to an environment key after an error. Both sources at once are rejected.
    """
    filename = os.environ.get('OPENAI_API_KEY_FILE', '')
    key = os.environ.get('OPENAI_API_KEY', '')
    if filename and key:
        raise ValueError('Configure exactly one API credential source')
    if filename:
        try:
            fd = os.open(filename, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
            with os.fdopen(fd, 'rb') as stream:
                info = os.fstat(stream.fileno())
                if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.geteuid()
                        or stat.S_IMODE(info.st_mode) & 0o077):
                    raise ValueError('API key file must be an owner-only regular file')
                raw = stream.read(4097)
                if len(raw) > 4096:
                    raise ValueError('API key file is invalid')
                key = raw.decode('ascii').removesuffix('\n').removesuffix('\r')
        except (OSError, UnicodeDecodeError):
            raise ValueError('API key file is unreadable or invalid') from None
    if not key or any(c.isspace() or ord(c) < 33 or ord(c) > 126 for c in key):
        raise ValueError('API credential is missing or malformed')
    return key


class TransportFailure(RuntimeError):
    """Safe diagnostic: never include credentials, remote text or exception repr."""


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _opener():
    # Do not inherit environment proxies or send Authorization through redirects.
    return urllib.request.build_opener(
        urllib.request.ProxyHandler({}), NoRedirect(),
        urllib.request.HTTPSHandler(context=ssl.create_default_context()))


def post(endpoint, body, *, request_id, allow_api=False, timeout=300, _http=None):
    """One request only. An uncertain failure must not trigger an implicit retry.

    _http is test injection, never a configurable endpoint. Result headers are
    allowlisted; non-2xx response bodies are discarded to avoid persisting secrets
    or echoing evidence in diagnostics. The caller must journal the attempt first.
    """
    if allow_api is not True:
        raise ValueError('Explicit API execution opt-in required')
    if endpoint not in ENDPOINTS:
        raise ValueError('Unsupported API endpoint')
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,128}', request_id):
        raise ValueError('Invalid client request ID')
    if type(timeout) is not int or not 1 <= timeout <= 600:
        raise ValueError('Invalid timeout')
    key = load_key()
    if not isinstance(body, dict):
        raise ValueError('JSON request object required')
    raw = json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
    request = urllib.request.Request(
        ORIGIN + endpoint, data=raw, method='POST',
        headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json',
                 'X-Client-Request-Id': request_id})
    http = _http if _http is not None else _opener()
    try:
        response = http.open(request, timeout=timeout)
    except urllib.error.HTTPError as error:
        # No redirects followed and no automatic retry for any status.
        with error:
            return dict(http_status=error.code, body=b'', request_id=request_id,
                        provider_request_id=_header(error.headers, 'x-request-id'),
                        retry_after=_header(error.headers, 'retry-after'))
    except (urllib.error.URLError, TimeoutError, OSError, HTTPException):
        raise TransportFailure('transport_outcome_unknown') from None
    try:
        with response:
            status = response.status
            raw = response.read(MAX_RESPONSE_BYTES + 1) if status == 200 else b''
            if len(raw) > MAX_RESPONSE_BYTES:
                raise TransportFailure('response_size_limit_outcome_unknown')
            return dict(http_status=status, body=raw, request_id=request_id,
                        provider_request_id=_header(response.headers, 'x-request-id'),
                        retry_after=_header(response.headers, 'retry-after'))
    except (urllib.error.URLError, TimeoutError, OSError, HTTPException):
        raise TransportFailure('transport_outcome_unknown') from None


def _header(headers, name):
    value = headers.get(name) if headers else None
    return value if isinstance(value, str) and len(value) <= 256 and all(32 <= ord(c) < 127 for c in value) else None


def parse_input_count(raw):
    """Read a provider count; do not substitute byte estimates or synthetic usage."""
    try:
        value = json.loads(raw)
    except (ValueError, UnicodeDecodeError):
        raise ValueError('Invalid native input-count response') from None
    if (not isinstance(value, dict) or value.get('object') != 'response.input_tokens'
            or type(value.get('input_tokens')) is not int or value['input_tokens'] < 0):
        raise ValueError('Invalid native input-count response')
    return value['input_tokens']


def input_fit(input_tokens, output_reserve, *, input_limit, context_limit):
    """Technical screen only; a successful count does not verify generation access."""
    values = (input_tokens, output_reserve, input_limit, context_limit)
    if any(type(v) is not int or v < 0 for v in values) or not output_reserve or not input_limit or not context_limit:
        raise ValueError('Invalid technical token limits')
    return input_tokens <= input_limit and input_tokens + output_reserve <= context_limit


if __name__ == '__main__':
    # This entry point validates credentials locally and has no HTTP call path.
    try:
        load_key()
    except ValueError as error:
        raise SystemExit(str(error)) from None
    print(json.dumps({'credential_readable': True, 'api_calls': 0,
                      'account_access_validated': False}))
