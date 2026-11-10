"""Test size limits without provider access or evidence rewriting."""
import copy
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
from npm_pr_budget import LIMITS, require_fit, screen


class BudgetTest(unittest.TestCase):
    def test_output_reservation_can_exceed_limit_when_input_alone_fits(self):
        messages=[{'role':'user','content':'x '*4000}]
        result=screen(messages,'groq',{'max_completion_tokens':4096})
        self.assertLess(result['input_bound'],8000)
        self.assertFalse(result['fits'])
        with self.assertRaisesRegex(ValueError,'budget exceeded'):
            require_fit(messages,'groq',{'max_completion_tokens':4096})

    def test_gemini_byte_bound_is_explicit_and_rejects_large_input(self):
        messages=[{'role':'user','content':'x'*70000}]
        result=screen(messages,'gemini',{'maxOutputTokens':4096})
        self.assertEqual(result['input_bound'],70000)
        self.assertEqual(result['bound_method'],'utf8_text_byte_upper_bound')
        self.assertFalse(result['native_gemini_tokens_measured'])
        self.assertFalse(result['fits'])

    def test_limits_cannot_be_raised_without_new_frozen_policy(self):
        changed=copy.deepcopy(LIMITS);changed['groq']['request_budget']=1000000
        with self.assertRaisesRegex(ValueError,'input-limit condition'):
            screen([{'role':'user','content':'short'}],'groq',{'max_completion_tokens':4096},changed)
