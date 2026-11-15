import io
from http.client import IncompleteRead
import json
from pathlib import Path
import sys
import unittest
from unittest import mock
import urllib.error

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import npm_review_openai_transport as transport


class Response(io.BytesIO):
    status = 200
    headers = {'x-request-id': 'req-test', 'set-cookie': 'do-not-save'}


class TransportTests(unittest.TestCase):
    def setUp(self):
        self.environment = mock.patch.dict('os.environ', {'OPENAI_API_KEY': 'not-a-real-key'}, clear=True)
        self.environment.start()
        self.addCleanup(self.environment.stop)
        self.http = mock.Mock()
        self.http.open.return_value = Response(b'{"test":true}')

    def send(self, **options):
        return transport.post('/v1/responses', {'input': 'development'},
                              request_id='test-id', _http=self.http, **options)

    def test_explicit_opt_in_before_any_transport(self):
        with self.assertRaises(ValueError):
            self.send()
        self.http.open.assert_not_called()

    def test_missing_key_fails_without_request(self):
        with mock.patch.dict('os.environ', {}, clear=True):
            with self.assertRaises(ValueError):
                self.send(allow_api=True)
        self.http.open.assert_not_called()

    def test_key_with_newline_not_echoed(self):
        with mock.patch.dict('os.environ', {'OPENAI_API_KEY': 'secret\nvalue'}):
            with self.assertRaises(ValueError) as caught:
                self.send(allow_api=True)
        self.assertNotIn('secret', str(caught.exception))
        self.http.open.assert_not_called()

    def test_fixed_origin_body_and_allowlisted_receipt(self):
        result = self.send(allow_api=True)
        req = self.http.open.call_args.args[0]
        self.assertEqual(req.full_url, 'https://api.openai.com/v1/responses')
        self.assertEqual(req.get_method(), 'POST')
        self.assertEqual(json.loads(req.data), {'input': 'development'})
        self.assertEqual(req.get_header('Authorization'), 'Bearer not-a-real-key')
        self.assertEqual(result['body'], b'{"test":true}')
        self.assertEqual(result['provider_request_id'], 'req-test')
        self.assertNotIn('not-a-real-key', str(result))
        self.assertNotIn('set-cookie', str(result))
        self.assertTrue(self.http.open.return_value.closed)
        self.http.open.assert_called_once()

    def test_endpoint_override_and_bad_request_id_rejected(self):
        for endpoint, request_id in [('https://example.com', 'test'), ('/v1/responses', 'bad\nheader')]:
            with self.assertRaises(ValueError):
                transport.post(endpoint, {}, request_id=request_id, allow_api=True, _http=self.http)
        self.http.open.assert_not_called()

    def test_http_errors_and_redirects_not_retried(self):
        for status in (301, 302, 401, 403, 413, 429, 500, 503):
            with self.subTest(status=status):
                self.http.reset_mock()
                body = io.BytesIO(b'error reflecting sensitive data')
                self.http.open.side_effect = urllib.error.HTTPError(
                    'https://api.openai.com', status, 'ignored', {'retry-after': '60'}, body)
                result = self.send(allow_api=True)
                self.assertEqual(result['http_status'], status)
                self.assertEqual(result['body'], b'')
                self.assertEqual(result['retry_after'], '60')
                self.assertTrue(body.closed)
                self.http.open.assert_called_once()

    def test_transport_failure_is_uncertain_and_does_not_expose_exception(self):
        for error in (TimeoutError('secret'), urllib.error.URLError('secret'), OSError('secret'), IncompleteRead(b'secret')):
            self.http.reset_mock()
            self.http.open.side_effect = error
            with self.assertRaises(transport.TransportFailure) as caught:
                self.send(allow_api=True)
            self.assertEqual(str(caught.exception), 'transport_outcome_unknown')
            self.http.open.assert_called_once()

    def test_response_read_failure_is_uncertain(self):
        response = mock.MagicMock()
        response.status = 200
        response.read.side_effect = TimeoutError('secret')
        self.http.open.return_value = response
        with self.assertRaises(transport.TransportFailure) as caught:
            self.send(allow_api=True)
        self.assertNotIn('secret', str(caught.exception))
        response.__exit__.assert_called_once()

    def test_response_size_limit(self):
        self.http.open.return_value = Response(b'x' * 11)
        with mock.patch.object(transport, 'MAX_RESPONSE_BYTES', 10):
            with self.assertRaises(transport.TransportFailure):
                self.send(allow_api=True)
        self.assertTrue(self.http.open.return_value.closed)

    def test_no_redirect_policy_and_proxy_disabled(self):
        self.assertIsNone(transport.NoRedirect().redirect_request(None, None, 302, '', {}, 'https://elsewhere'))
        with mock.patch.object(transport.urllib.request, 'build_opener') as build:
            transport._opener()
        handlers = build.call_args.args
        proxy = next(x for x in handlers if isinstance(x, transport.urllib.request.ProxyHandler))
        self.assertEqual(proxy.proxies, {})
        self.assertTrue(any(isinstance(x, transport.NoRedirect) for x in handlers))

    def test_native_count_validates_schema_and_integers(self):
        self.assertEqual(transport.parse_input_count(b'{"object":"response.input_tokens","input_tokens":42}'), 42)
        for value in (True, -1, 3.5, '42', None):
            with self.assertRaises(ValueError):
                transport.parse_input_count(json.dumps({'object': 'response.input_tokens', 'input_tokens': value}))
        for raw in (b'bad-json', b'[]', b'{"input_tokens":42}'):
            with self.assertRaises(ValueError):
                transport.parse_input_count(raw)

    def test_input_and_context_limits_are_separate(self):
        self.assertTrue(transport.input_fit(80, 20, input_limit=80, context_limit=100))
        self.assertFalse(transport.input_fit(81, 10, input_limit=80, context_limit=100))
        self.assertFalse(transport.input_fit(80, 21, input_limit=80, context_limit=100))
        with self.assertRaises(ValueError):
            transport.input_fit(True, 20, input_limit=80, context_limit=100)


if __name__ == '__main__':
    unittest.main()
