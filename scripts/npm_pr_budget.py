"""Offline request screening. No provider calls, trimming or automatic model fallback."""
import json
import tiktoken

LIMITS = {'gemini': {'request_budget':65536,'model_input_limit':1048576},
          'groq': {'request_budget':8000,'model_input_limit':131072},
          'wrapper_reserve':512}
ENCODING='o200k_harmony'


def screen(messages, provider, generation, limits=None):
    limits = limits or LIMITS
    if provider not in ('gemini','groq') or limits != LIMITS:
        raise ValueError('Unsupported provider/input-limit condition')
    content_tokens=sum(len(tiktoken.get_encoding(ENCODING).encode(m['content'],disallowed_special=())) for m in messages)
    content_bytes=sum(len(m['content'].encode('utf-8')) for m in messages)
    output=generation['maxOutputTokens'] if provider=='gemini' else generation['max_completion_tokens']
    # GPT-OSS has a known tokenizer; Gemini uses a deliberately conservative text byte bound.
    bound=content_bytes if provider=='gemini' else content_tokens
    reserve=limits['wrapper_reserve'];required=bound+output+reserve
    return {'provider':provider,'gpt_oss_content_tokens':content_tokens,'input_utf8_bytes':content_bytes,
        'input_bound':bound,'bound_method':'utf8_text_byte_upper_bound' if provider=='gemini' else ENCODING,
        'reserved_output_tokens':output,'wrapper_reserve':reserve,'request_bound':required,
        'request_budget':limits[provider]['request_budget'],
        'fits':required<=limits[provider]['request_budget'] and bound+reserve<=limits[provider]['model_input_limit'],
        'native_gemini_tokens_measured':False,
        'scope':'Offline size screening, not verification of account-specific rate/day quotas or live access.'}


def require_fit(messages, provider, generation, limits=None):
    result=screen(messages,provider,generation,limits)
    if not result['fits']:
        raise ValueError('Input/output budget exceeded before provider access: '+provider)
    return result
