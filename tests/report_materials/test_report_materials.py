import unittest
from render_npm_pr_results import capture, completion_bounds


class ReportTables(unittest.TestCase):
    def test_zero_denominator_is_undefined(self):
        self.assertIsNone(capture([], set(), 'source')['ratio'])
        self.assertIsNone(completion_bounds(0, 0, 0, 0)['maximum_ratio'])

    def test_capture_excludes_unmatched_and_other_methods(self):
        rows = [
            {'pr': 'paired', 'method': 'LLM', 'mode': 'source', 'category': 'review_target', 'verdict': 'supported'},
            {'pr': 'unmatched', 'method': 'LLM', 'mode': 'source', 'category': 'review_target', 'verdict': 'unsupported'},
            {'pr': 'paired', 'method': 'R0', 'mode': 'source', 'category': 'review_target', 'verdict': 'supported'},
            {'pr': 'paired', 'method': 'LLM', 'mode': 'observations', 'category': 'review_target', 'verdict': 'not_exposed'},
        ]
        self.assertEqual(capture(rows, {'paired'}, 'source'), {'captured': 1, 'source_items': 1, 'ratio': 1.0})
        self.assertEqual(capture(rows, {'paired'}, 'observations'), {'captured': 0, 'source_items': 1, 'ratio': 0.0})

    def test_missing_possible_successes_only_enter_upper_extreme(self):
        bounds = completion_bounds(2, 1, 3, 8)
        self.assertEqual(bounds['minimum_captured'], 2)
        self.assertEqual(bounds['maximum_captured'], 6)

    def test_impossible_counts_are_rejected(self):
        for counts in [(-1, 0, 0, 2), (2, 1, 2, 4)]:
            with self.assertRaises(ValueError):
                completion_bounds(*counts)


if __name__ == '__main__':
    unittest.main()
