from pathlib import Path
import io,json,os,sys,tempfile,urllib.error,unittest
from unittest.mock import patch,MagicMock
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
import check_gemini_availability as check
PROTOCOL=Path('/parent/npm-pr-study/protocol.json')

class AvailabilityTest(unittest.TestCase):
    def request(self,body=None,error=None):
        response=MagicMock();response.__enter__.return_value.read.return_value=json.dumps(body or {}).encode()
        with patch.dict(os.environ,{'GEMINI_API_KEY':'unit-secret','GEMINI_PROJECT_TIER':'free'}),patch('urllib.request.urlopen',side_effect=error,return_value=response) as call:
            result=check.probe(PROTOCOL,43370676125)
        self.assertEqual(call.call_count,1);self.assertEqual(call.call_args.kwargs['timeout'],60)
        self.assertEqual(json.loads(call.call_args.args[0].data),check.PAYLOAD)
        self.assertNotIn('unit-secret',json.dumps(result))
        return result
    def test_complete_short_answer_is_not_study_answer(self):
        r=self.request({'candidates':[{'finishReason':'STOP','content':{'parts':[{'text':'OK'}]}}],'usageMetadata':{'promptTokenCount':4}})
        self.assertEqual(r['status'],'completed');self.assertTrue(r['reply_matches_ok']);self.assertEqual(r['study_answers_added'],0)
    def test_503_is_recorded_without_retry_or_raw_body(self):
        error=urllib.error.HTTPError('https://example.invalid/?key=unit-secret',503,'Unavailable',{},io.BytesIO(b'unit-secret'))
        r=self.request(error=error);self.assertEqual(r['http_status'],503);self.assertEqual(r['transport_attempts'],1)
    def test_incomplete_text_is_discarded(self):
        r=self.request({'candidates':[{'finishReason':'MAX_TOKENS','content':{'parts':[{'text':'partial-private-output'}]}}]})
        self.assertEqual(r['status'],'response_incomplete');self.assertNotIn('partial-private-output',json.dumps(r))
    def test_timeout_does_not_leak_error_url(self):
        r=self.request(error=TimeoutError('unit-secret'));self.assertEqual(r['status'],'transport_or_decode_error')
    def test_free_and_key_required(self):
        for env in [{'GEMINI_PROJECT_TIER':'paid','GEMINI_API_KEY':'unit-secret'},{'GEMINI_PROJECT_TIER':'free','GEMINI_API_KEY':''}]:
            with patch.dict(os.environ,env),patch('urllib.request.urlopen') as call:
                with self.assertRaisesRegex(ValueError,'Free tier'):check.probe(PROTOCOL,43370676125)
            call.assert_not_called()
    def test_changed_protocol_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'protocol.json';p.write_text('{}')
            with patch('urllib.request.urlopen') as call:
                with self.assertRaisesRegex(ValueError,'hash differs'):check.probe(p,43370676125)
            call.assert_not_called()
