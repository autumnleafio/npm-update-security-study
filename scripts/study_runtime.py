"""Shared provider settings, durable receipts and human-review validation."""
from __future__ import annotations
import hashlib
import json
from datetime import datetime, timezone
from ai_supply_chain_agent.gemini_client import GeminiClient
from ai_supply_chain_agent.openai_compatible_client import OpenAICompatibleClient

MODELS = {
    'gemini': {'model': 'gemini-3.8-flash',
               'generation': {'maxOutputTokens': 16384},
               'thinking_settings': 'provider default; not pinned; deprecated sampling controls omitted'},
    'groq': {'model': 'openai/gpt-oss-120b',
             'generation': {'temperature': 0, 'max_completion_tokens': 4096,
                            'reasoning_effort': 'medium', 'include_reasoning': False},
             'thinking_settings': 'medium; returned reasoning excluded'},
}
GROQ_BASE_URL = 'https://api.groq.com/openai/v1'

def report_model_name(model):
    return model.replace('/', '-')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')
    temporary.replace(path)


def messages_hash(messages):
    return digest(json.dumps(messages, sort_keys=True, separators=(',', ':')).encode())


def completion_started(client, payload, wire_messages):
    number = len(client.response_metadata) + 1
    actual_hash = messages_hash(wire_messages)
    if number == 1 and actual_hash != client.job['transport_messages_sha256']:
        raise ValueError('Transport prompt differs from frozen input; no provider call made')
    dump(client.job_output/'requests'/f'completion-{number:02}.json', {
         'started_at': datetime.now(timezone.utc).isoformat(),
         'provider': client.job['provider'], 'model': client.job['model'],
         'transport_messages_sha256': actual_hash, 'payload_sha256': messages_hash(payload),
         'generation': client.generation_settings})
    print(json.dumps({'event': 'completion_started', 'job': client.job['id'],
                      'provider': client.job['provider'], 'mode': client.job['mode']}), flush=True)


def completion_received(client, text, metadata, complete=True):
    client.response_metadata.append(metadata)
    dump(client.job_output/'received'/f'completion-{len(client.response_metadata):02}.json', {
         'received_at': datetime.now(timezone.utc).isoformat(),
         'metadata': metadata,
         **({'visible_provider_text': text} if complete else {'text_discarded': True})})
    dump(client.job_output/'response-metadata.json', client.response_metadata)
    print(json.dumps({'event': 'completion_returned', 'job': client.job['id'],
                      'provider': client.job['provider']}), flush=True)
    if not complete:
        raise ValueError('Provider response incomplete or blocked; text discarded; inspect saved finish reason')
    if not text.strip():
        raise ValueError('Empty provider response; not a successful assessment')


class RecordedGeminiClient(GeminiClient):
    def _post_generate_content(self, url, payload):
        payload = {**payload, 'generationConfig': dict(self.generation_settings)}
        wire = [{'role': 'system', 'content': ''.join(p.get('text','') for p in payload['systemInstruction']['parts'])},
                {'role': 'user', 'content': ''.join(p.get('text','') for p in payload['contents'][0]['parts'])}]
        completion_started(self, payload, wire)
        body = super()._post_generate_content(url, payload)
        metadata = {k: body[k] for k in ('usageMetadata', 'modelVersion', 'responseId', 'promptFeedback') if k in body}
        metadata['candidates'] = [{k: c[k] for k in ('finishReason', 'safetyRatings', 'index') if k in c}
                                  for c in body.get('candidates', [])]
        visible = ''.join(p.get('text', '') for c in body.get('candidates', [])
                          for p in c.get('content', {}).get('parts', []) if not p.get('thought'))
        complete = bool(body.get('candidates')) and all(c.get('finishReason') == 'STOP' for c in body['candidates'])
        completion_received(self, visible, metadata, complete=complete)
        body = json.loads(json.dumps(body))
        for candidate in body.get('candidates', []):
            content = candidate.get('content', {})
            content['parts'] = [p for p in content.get('parts', []) if not p.get('thought')]
        return body


class RecordedGroqClient(OpenAICompatibleClient):
    def __init__(self, api_key, **reliability):
        super().__init__(api_key, GROQ_BASE_URL, 'Groq', **reliability)

    def _post_chat_completions(self, payload):
        payload = {**payload, **self.generation_settings}
        completion_started(self, payload, payload['messages'])
        body = super()._post_chat_completions(payload)
        metadata = {k: body[k] for k in ('usage', 'model', 'id', 'created', 'system_fingerprint') if k in body}
        metadata['choices'] = [{k: c[k] for k in ('finish_reason', 'index') if k in c}
                               for c in body.get('choices', [])]
        visible = ''.join(str(c.get('message', {}).get('content') or '') for c in body.get('choices', [])[:1])
        complete = bool(body.get('choices')) and all(c.get('finish_reason') == 'stop' for c in body['choices'])
        completion_received(self, visible, metadata, complete=complete)
        return body


def redact_error(error, keys):
    message = str(error)
    for key in keys:
        if key:
            message = message.replace(key, '[redacted]')
    return message


def verify_review(path,root):
    review=json.loads(path.read_text())
    if review.get('schema')!='npm-study-review-v1' or review.get('status')!='approved' or review.get('reviewer_type')!='human' or not isinstance(review.get('reviewer'),str) or not review['reviewer'].strip() or not review.get('reviewed_at'):
        raise ValueError('Human review of criteria, sources and case selection is pending')
    if review.get('protocol_sha256')!=(root/'protocol.sha256').read_text().strip() or any(review.get(k) is not True for k in ('rubric_checked','expectations_checked_against_source','policy_and_case_selection_checked')):
        raise ValueError('Human review is for another protocol or incomplete')
    datetime.fromisoformat(review['reviewed_at'].replace('Z','+00:00'))
    return review
