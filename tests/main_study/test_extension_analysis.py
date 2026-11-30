import copy
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
import npm_review_extension_analysis as analysis

class ExtensionAnalysisTests(unittest.TestCase):
    def test_duplicate_case_rejected(self):
        with self.assertRaises(ValueError):
            analysis.validate_rows([{'case_id':'a'},{'case_id':'a'}],{'a'})

    def test_missing_case_rejected(self):
        with self.assertRaises(ValueError):
            analysis.validate_rows([{'case_id':'a'}],{'a','b'})

    def test_equal_totals_do_not_hide_changed_items(self):
        rows=analysis.transitions({'a':'captured','b':'missed'},
            {'a':'missed','b':'captured'},{'a':'context_item','b':'context_item'})
        self.assertEqual(len(rows),2)
        self.assertEqual(rows[0]['original'],'captured')
        self.assertEqual(rows[1]['supplementary'],'captured')

    def test_changed_criterion_set_rejected(self):
        with self.assertRaises(ValueError):
            analysis.transitions({'a':'captured'},{'b':'captured'},{'a':'risk_checkpoint'})

    def test_changed_baseline_rejected_before_scoring(self):
        packet={'original_annotation':{},'case_id':'a'}
        ann={'purpose':analysis.scoring.PURPOSE,'packet_sha256':'abc',
             'methods':{'guarddog-local-source':{'changed':True}}}
        with patch.object(analysis.ext,'read_pin',return_value={'methods':{'guarddog-local-source':{'changed':False}}}):
            with self.assertRaisesRegex(ValueError,'baseline'):
                analysis.report_for(Path('/tmp'),packet,ann,{'sha256':'abc'},{})

    def test_wrong_annotation_binding_rejected(self):
        with self.assertRaisesRegex(ValueError,'binding'):
            analysis.report_for(Path('/tmp'),{},
                {'purpose':analysis.scoring.PURPOSE,'packet_sha256':'different'},
                {'sha256':'expected'},{})

if __name__=='__main__':unittest.main()
