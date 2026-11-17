import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import npm_review_openai as artifacts
import npm_review_scoring as scoring
import npm_review_analysis as analysis
import test_scoring as fixtures


class AnalysisTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.manifest_path = self.root / 'roster.json'
        self.output = self.root / 'summary.json'
        self.manifest = dict(schema_version=1, purpose='development_only', repetition=0,
                             policy_sha256='0' * 64, llm_configuration_sha256='0' * 64,
                             guarddog_configuration_sha256='0' * 64, cases=[])

    def hash(self, path):
        return artifacts.digest(path.read_bytes())

    def write(self, path, value):
        path.write_text(json.dumps(value, indent=2) + '\n')
        return self.hash(path)

    def reference(self, directory, relative, *, bundle=False):
        path = directory / relative
        return dict(path=path.relative_to(self.root).as_posix(),
                    sha256=self.hash(path / 'manifest.json') if bundle else self.hash(path))

    def add_case(self, identity, *, stratum='development-a', state='complete', missing_baseline=False,
                 unresolved=False, no_common=False, duplicate_claims=0):
        fixture = fixtures.ScoringTests()
        fixture.setUp()
        try:
            package = 'synthetic-' + identity
            for source, version in ((fixture.base, '1.0.0'), (fixture.head, '1.0.1')):
                fixture.write_json(source / 'package.json', dict(name=package, version=version))
            fixture.bundle = fixture.root / 'analysis-bundle'
            fixture.bundle_hash = artifacts.prepare(fixture.base, fixture.head, fixture.bundle)['bundle_sha256']
            fixture.evidence = artifacts.load(fixture.bundle / 'evidence.json')
            fixture.criteria = fixture.make_criteria()
            fixture.criteria['case'].update(case_id=identity, canonical_package=package,
                                            stratum=stratum, campaign_or_package_group='group-' + identity)
            if no_common:
                fixture.criteria['checkpoints'][0]['applicability']['guarddog-local-source'] = dict(
                    applicable=False, rationale='Declared development-only scope boundary')
            fixture.criteria_hash = fixture.write_json(fixture.criteria_path, fixture.criteria)
            fixture.llm_run = fixture.root / 'analysis-llm'
            fixture.gd_run = fixture.root / 'analysis-guarddog'
            fixture.make_llm('timeout' if state == 'unknown' else 'complete')
            fixture.make_guarddog()
            fixture.prepare(guarddog=not missing_baseline)
            if state == 'complete' and not missing_baseline:
                fixture.complete_annotations()
                llm = fixture.annotations['methods']['llm-source']
                if unresolved:
                    llm['coverage'][0].update(status='unresolved', rationale='Synthetic unresolved mapping', element_claim_ids={})
                if no_common:
                    fixture.annotations['methods']['guarddog-local-source']['coverage'][0].update(
                        status='not_applicable', element_claim_ids={})
                for index in range(duplicate_claims):
                    claim = copy.deepcopy(llm['claims'][0])
                    claim.update(claim_id='additional-' + str(index), deduplication_group='additional-' + str(index))
                    llm['claims'].append(claim)
            fixture.score()
            directory = self.root / identity
            shutil.copytree(fixture.root, directory)
            row = {key: fixture.criteria['case'][key] for key in analysis.IDENTITY}
            row['artifacts'] = dict(
                bundle=self.reference(directory, 'analysis-bundle', bundle=True),
                packet=self.reference(directory, 'scoring/packet.json'),
                annotation=self.reference(directory, 'annotation.json'),
                report=self.reference(directory, 'report.json'),
                guarddog_manifest=None if missing_baseline else self.reference(directory, 'analysis-guarddog/manifest.json'))
            config = analysis.llm_configuration(fixture.bundle, artifacts.load(fixture.bundle / 'manifest.json'))
            baseline_config = analysis.guarddog_configuration(artifacts.load(fixture.gd_run / 'manifest.json'))
            hashes = dict(policy_sha256=fixture.policy_hash,
                          llm_configuration_sha256=artifacts.digest(artifacts.canonical(config)),
                          guarddog_configuration_sha256=artifacts.digest(artifacts.canonical(baseline_config)))
            if not self.manifest['cases']:
                self.manifest.update(hashes)
            else:
                self.assertTrue(all(self.manifest[k] == v for k, v in hashes.items()))
            self.manifest['cases'].append(row)
            return row
        finally:
            fixture.doCleanups()

    def add_unreported(self, identity='unreported', stratum='development-b'):
        self.manifest['cases'].append(dict(case_id=identity, stratum=stratum,
            campaign_or_package_group='group-' + identity, canonical_package='synthetic-' + identity,
            base_version='1.0.0', head_version='1.0.1', artifacts=None))

    def run_analysis(self):
        digest = self.write(self.manifest_path, self.manifest)
        return analysis.aggregate(self.manifest_path, digest, self.output)

    def test_roster_preserves_pending_unknown_and_unreported_cases(self):
        self.add_case('complete')
        self.add_case('pending', state='pending')
        self.add_case('unknown', state='unknown')
        self.add_unreported()
        result = self.run_analysis()
        self.assertEqual(result['overall']['scheduled_cases'], 4)
        llm = result['overall']['methods']['llm-source']
        self.assertEqual(llm['acquisition_counts'], dict(complete=2, unavailable=0, unknown=1, not_reported=1))
        self.assertEqual(llm['completed_fraction_of_scheduled'], 0.5)
        self.assertEqual(llm['fully_assessed_conditions'], 1)
        self.assertEqual(result['overall']['paired_common_risk_capture']['eligible_cases'], 1)
        self.assertEqual(result['strata']['development-b']['report_counts']['not_reported'], 1)
        self.assertEqual(len(result['cases']), 4)
        self.assertFalse(result['main_results'])

    def test_case_means_not_pooled_claim_ratio(self):
        self.add_case('a')
        self.add_case('b', duplicate_claims=20)
        result = self.run_analysis()
        metric = result['overall']['methods']['llm-source']['conditional_quality']['claim_support']
        self.assertAlmostEqual(metric['case_distributions']['rate']['mean'], (2 / 4 + 22 / 24) / 2)
        self.assertNotAlmostEqual(metric['case_distributions']['rate']['mean'], 24 / 28)
        self.assertEqual(metric['status_counts']['unresolved'], 2)
        self.assertEqual(metric['case_distributions']['rate']['n_defined'], 2)

    def test_paired_difference_uses_common_scope_and_uncertainty_bounds(self):
        self.add_case('a')
        self.add_case('b', unresolved=True)
        result = self.run_analysis()['overall']['paired_common_risk_capture']
        b = next(r for r in result['rows'] if r['case_id'] == 'b')
        self.assertEqual((b['llm_minus_guarddog'], b['lower'], b['upper']), (-1, -1, 0))
        self.assertEqual(result['differences']['llm_minus_guarddog']['mean'], -0.5)
        self.assertEqual(result['bounds_kind'], 'sensitivity_not_confidence_interval')
        self.assertFalse(result['statistical_superiority_test_performed'])

    def test_no_common_checkpoints_not_a_zero_difference(self):
        self.add_case('a', no_common=True)
        result = self.run_analysis()['overall']['paired_common_risk_capture']
        self.assertEqual(result['eligible_cases'], 0)
        self.assertEqual(result['rows'][0]['reason'], 'no_applicable_common_risk_checkpoint')
        self.assertIsNone(result['differences']['llm_minus_guarddog']['mean'])

    def test_missing_baseline_stays_unavailable(self):
        self.add_case('a', missing_baseline=True)
        result = self.run_analysis()['overall']
        self.assertEqual(result['methods']['guarddog-local-source']['acquisition_counts']['unavailable'], 1)
        self.assertEqual(result['paired_common_risk_capture']['eligible_cases'], 0)

    def test_empty_and_all_unreported_rosters_keep_undefined_denominators(self):
        result = self.run_analysis()['overall']
        self.assertEqual(result['scheduled_cases'], 0)
        self.assertIsNone(result['methods']['llm-source']['completed_fraction_of_scheduled'])
        self.add_unreported()
        self.output = self.root / 'unreported-summary.json'
        result = self.run_analysis()['overall']
        self.assertIsNone(result['methods']['llm-source']['conditional_quality']['risk_capture']['case_distributions']['rate']['mean'])
        self.assertEqual(result['report_counts']['not_reported'], 1)

    def test_duplicate_case_group_and_version_pair_are_rejected(self):
        a = self.add_case('a')
        b = self.add_case('b')
        for field in ('case_id', 'campaign_or_package_group', 'canonical_package'):
            original = b[field]
            b[field] = a[field]
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.run_analysis()
            b[field] = original
        self.assertFalse(self.output.exists())

    def test_changed_group_or_stratum_cannot_override_packet(self):
        a = self.add_case('a')
        a['stratum'] = 'different'
        with self.assertRaises(ValueError):
            self.run_analysis()

    def test_modified_report_recomputed_even_with_updated_hash(self):
        a = self.add_case('a')
        path = self.root / a['artifacts']['report']['path']
        report = artifacts.load(path)
        report['methods']['llm-source']['metrics']['risk_capture']['rate'] = 0.75
        a['artifacts']['report']['sha256'] = self.write(path, report)
        with self.assertRaises(ValueError):
            self.run_analysis()

    def test_packet_annotation_mismatch_is_rejected(self):
        a = self.add_case('a')
        path = self.root / a['artifacts']['annotation']['path']
        annotation = artifacts.load(path)
        annotation['packet_sha256'] = '0' * 64
        a['artifacts']['annotation']['sha256'] = self.write(path, annotation)
        with self.assertRaises(ValueError):
            self.run_analysis()

    def test_mixed_policy_or_llm_or_guarddog_settings_rejected(self):
        self.add_case('a')
        for field in ('policy_sha256', 'llm_configuration_sha256', 'guarddog_configuration_sha256'):
            original = self.manifest[field]
            self.manifest[field] = 'f' * 64
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.run_analysis()
            self.manifest[field] = original

    def test_missing_artifact_never_silently_skipped(self):
        a = self.add_case('a')
        (self.root / a['artifacts']['report']['path']).unlink()
        with self.assertRaises(ValueError):
            self.run_analysis()

    def test_path_traversal_and_symlink_rejected(self):
        a = self.add_case('a')
        ref = a['artifacts']['report']
        original = ref['path']
        for path in ('../report.json', '/tmp/report.json', 'a/../a/report.json'):
            ref['path'] = path
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.run_analysis()
        ref['path'] = original
        saved = self.root / original
        copy_path = self.root / 'copy-report.json'
        saved.rename(copy_path)
        saved.symlink_to(copy_path)
        with self.assertRaises(ValueError):
            self.run_analysis()

    def test_main_or_repetition_roster_rejected(self):
        for field, value in (('purpose', 'main'), ('repetition', 1)):
            original = self.manifest[field]
            self.manifest[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.run_analysis()
            self.manifest[field] = original

    def test_output_not_overwritten_and_order_deterministic(self):
        self.add_case('b')
        self.add_case('a')
        first = self.run_analysis()
        with self.assertRaises(FileExistsError):
            self.run_analysis()
        self.output = self.root / 'reordered.json'
        self.manifest['cases'].reverse()
        second = self.run_analysis()
        first.pop('manifest_sha256')
        second.pop('manifest_sha256')
        self.assertEqual(first, second)

    def test_offline_cli_reports_all_planned_cases(self):
        self.add_case('a')
        self.add_unreported()
        digest = self.write(self.manifest_path, self.manifest)
        result = subprocess.run([sys.executable, str(Path(analysis.__file__)),
            '--manifest', str(self.manifest_path), '--manifest-sha256', digest,
            '--output', str(self.output)], capture_output=True, text=True, check=True)
        summary = json.loads(result.stdout)
        self.assertEqual(summary['scheduled_cases'], 2)
        self.assertEqual(summary['report_counts'], dict(verified=1, not_reported=1))
        self.assertEqual(summary['api_calls'], 0)


if __name__ == '__main__':
    unittest.main()
