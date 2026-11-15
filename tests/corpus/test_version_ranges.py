import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
from npm_review_version_ranges import semver_key, compile_range, in_range, resolve_report

def interval(*events):
    return {'type':'SEMVER','events':list(events)}


class VersionRangeTests(unittest.TestCase):
    def test_semver_precedence_examples(self):
        ordered=['1.0.0-alpha','1.0.0-alpha.1','1.0.0-alpha.beta','1.0.0-beta',
                 '1.0.0-beta.2','1.0.0-beta.11','1.0.0-rc.1','1.0.0','1.0.1','2.0.0']
        self.assertEqual(sorted(reversed(ordered),key=semver_key),ordered)

    def test_numeric_components_and_build_metadata(self):
        self.assertLess(semver_key('1.2.9'),semver_key('1.2.10'))
        self.assertEqual(semver_key('1.2.3+001.foo'),semver_key('1.2.3+other'))
        self.assertEqual(semver_key('1.2.3-a+build'),semver_key('1.2.3-a'))

    def test_invalid_versions_not_coerced(self):
        for value in ['v1.2.3','1.2','01.2.3','1.2.3-01','1.2.3-a..b','1.2.3+',None,'１.2.3','1.2.3\n']:
            with self.subTest(value=value),self.assertRaises(ValueError):semver_key(value)

    def test_fixed_excludes_boundary_and_last_affected_includes_it(self):
        a=compile_range(interval({'introduced':'1.0.0'},{'fixed':'1.0.2'}))
        b=compile_range(interval({'introduced':'1.0.0'},{'last_affected':'1.0.2'}))
        self.assertTrue(in_range(semver_key('1.0.1'),a))
        self.assertFalse(in_range(semver_key('1.0.2'),a))
        self.assertTrue(in_range(semver_key('1.0.2'),b))
        self.assertFalse(in_range(semver_key('1.0.3'),b))

    def test_unordered_multiple_intervals(self):
        r=compile_range(interval({'fixed':'3.2.5'},{'introduced':'3.0.0'},
                                 {'fixed':'1.0.2'},{'introduced':'1.0.0'}))
        self.assertTrue(in_range(semver_key('3.0.1'),r))
        self.assertFalse(in_range(semver_key('2.0.0'),r))

    def test_zero_is_before_even_zero_prerelease(self):
        r=compile_range(interval({'introduced':'0'},{'fixed':'1.0.0'}))
        self.assertTrue(in_range(semver_key('0.0.0-0'),r))
        self.assertTrue(in_range(semver_key('1.0.0-beta'),r))
        self.assertFalse(in_range(semver_key('1.0.0'),r))

    def test_nonzero_introduction_excludes_earlier_prerelease(self):
        r=compile_range(interval({'introduced':'1.0.0'}))
        self.assertFalse(in_range(semver_key('1.0.0-rc.1'),r))

    def test_limit_is_exclusive_and_any_limit_can_allow_version(self):
        r=compile_range(interval({'introduced':'0'},{'limit':'1.0.0'},{'limit':'2.0.0'}))
        self.assertTrue(in_range(semver_key('1.5.0'),r))
        self.assertFalse(in_range(semver_key('2.0.0'),r))
        self.assertTrue(in_range(semver_key('99.0.0'),compile_range(interval({'introduced':'0'},{'limit':'*'}))))

    def test_invalid_ranges_remain_unresolved(self):
        invalid=[{'type':'GIT','events':[{'introduced':'0'}]},interval(),
                 interval({'fixed':'1.0.0'}),interval({'introduced':'0','fixed':'1.0.0'}),
                 interval({'introduced':'0'},{'fixed':'1.0.0'},{'last_affected':'2.0.0'}),
                 interval({'introduced':'1.0.0'},{'fixed':'1.0.0'})]
        for r in invalid:
            with self.subTest(r=r):
                result=resolve_report({'ranges':[r]}, {'0.1.0':{}})
                self.assertFalse(result['range_evaluation_complete_for_snapshot'])
                self.assertIsNone(result['no_reported_match_in_snapshot'])

    def test_union_preserves_explicit_match_outside_range(self):
        result=resolve_report({'versions':['0.2.0'],'ranges':[interval({'introduced':'1.0.0'},{'fixed':'1.0.2'})]},
                              {v:{} for v in ['0.2.0','1.0.1','1.0.2']})
        self.assertEqual(result['reported_union_retained'],['0.2.0','1.0.1'])

    def test_universal_range_flag_does_not_replace_literal_union(self):
        result=resolve_report({'ranges':[interval({'introduced':'2.0.0'},{'last_affected':'2.0.1'}),interval({'introduced':'0'})]},
                              {v:{} for v in ['1.0.0','2.0.1','3.0.0']})
        self.assertEqual(result['universal_range_indexes'],[1])
        self.assertEqual(result['nonzero_range_retained'],['2.0.1'])
        self.assertEqual(result['reported_union_retained'],['1.0.0','2.0.1','3.0.0'])
        self.assertFalse(result['clean_predecessor_verified'])

    def test_invalid_registry_version_prevents_absence_claim(self):
        result=resolve_report({'ranges':[interval({'introduced':'2.0.0'})]}, {'1.0.0':{},'bad':{}})
        self.assertIsNone(result['no_reported_match_in_snapshot'])
        self.assertEqual(result['unresolved_versions'],['bad'])

    def test_complete_empty_match_is_snapshot_scoped(self):
        result=resolve_report({'ranges':[interval({'introduced':'2.0.0'},{'fixed':'2.0.1'})]}, {'1.0.0':{}})
        self.assertTrue(result['no_reported_match_in_snapshot'])
        self.assertFalse(result['maliciousness_verified'])


if __name__=='__main__':unittest.main()
