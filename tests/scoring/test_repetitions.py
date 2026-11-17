import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import npm_review_openai as artifacts
import npm_review_repetitions as repeats
import npm_review_readiness as readiness
import test_analysis as initial_fixtures
import test_scoring as fixtures


class RepetitionTests(unittest.TestCase):
    def setUp(self):
        self.initial = initial_fixtures.AnalysisTests()
        self.initial.setUp()
        self.addCleanup(self.initial.doCleanups)
        self.root = self.initial.root
        self.row = self.initial.add_case('a')
        self.roster = self.initial.manifest_path
        self.roster_hash = self.initial.write(self.roster, self.initial.manifest)
        self.plan_path = self.root / 'plan.json'
        result = repeats.make_plan(self.roster, self.roster_hash, readiness.SEED,
                                   ['development-a', 'development-b'], self.plan_path)
        self.plan_hash = result['plan_sha256']
        self.index_path, self.output = self.root / 'index.json', self.root / 'repeat-summary.json'
        self.index = dict(purpose='development_only', plan_sha256=self.plan_hash,
                          records=[dict(case_id='a', repetition=r, artifacts=None) for r in (1, 2)])

    def ref(self, path, bundle=False):
        return dict(path=path.relative_to(self.root).as_posix(),
                    sha256=self.initial.hash(path / 'manifest.json') if bundle else self.initial.hash(path))

    def add_repeat(self, repetition, *, scenario='complete', missed=False, unresolved=False, retry=False,
                   max_output_tokens=4096, pending=False):
        bundle = self.root / f'bundle-r{repetition}'
        bundle_hash = artifacts.prepare(self.root / 'a/base', self.root / 'a/head', bundle,
                                        repetition=repetition, max_output_tokens=max_output_tokens)['bundle_sha256']
        run = self.root / f'run-r{repetition}'
        if retry:
            artifacts.collect_mock(bundle, bundle_hash, run, 'rate_limit')
        answer = 'The supplied source requires further inspection.' if missed else fixtures.ANSWER
        response = dict(status='completed', error=None, incomplete_details=None,
                        output=[dict(type='message', role='assistant', status='completed',
                                     content=[dict(type='output_text', text=answer)])])
        if scenario == 'complete':
            with mock.patch.object(artifacts, 'mock_response', return_value=(200, artifacts.canonical(response))):
                artifacts.collect_mock(bundle, bundle_hash, run, retry_reason='Synthetic retry' if retry else None)
        else:
            artifacts.collect_mock(bundle, bundle_hash, run, scenario)
        directory = self.root / f'scoring-r{repetition}'
        initial_packet = self.root / self.row['artifacts']['packet']['path']
        initial_bundle = self.root / self.row['artifacts']['bundle']['path']
        prepared = repeats.prepare_repeat(self.plan_path, self.plan_hash, initial_packet,
            self.row['artifacts']['packet']['sha256'], initial_bundle, self.row['artifacts']['bundle']['sha256'],
            bundle, bundle_hash, directory, run=run)
        annotation_path = directory / 'annotation.json'
        annotation = artifacts.load(directory / 'annotation-template.json')
        if scenario == 'complete' and not pending:
            annotation['method'] = artifacts.load(self.root / self.row['artifacts']['annotation']['path'])['methods']['llm-source']
            if missed:
                annotation['method'].update(claims=[], findings=[])
                for item in annotation['method']['coverage']:
                    item.update(status='missed', element_claim_ids={}, rationale='Mechanism absent from synthetic answer')
            if unresolved:
                annotation['method']['coverage'][0].update(status='unresolved', element_claim_ids={},
                                                          rationale='Synthetic undecided mapping')
        annotation_hash = self.initial.write(annotation_path, annotation)
        report = directory / 'report.json'
        repeats.score_repeat(directory / 'packet.json', prepared['packet_sha256'], annotation_path, annotation_hash, report)
        refs = dict(bundle=self.ref(bundle, True), packet=self.ref(directory / 'packet.json'),
                    annotation=self.ref(annotation_path), report=self.ref(report))
        self.index['records'][repetition - 1]['artifacts'] = refs
        return refs

    def analyze(self):
        index_hash = self.initial.write(self.index_path, self.index)
        return repeats.analyze(self.plan_path, self.plan_hash, self.roster, self.roster_hash,
                               self.index_path, index_hash, self.output)

    def test_plan_uses_existing_seeded_package_version_order_not_outcomes(self):
        roster = copy.deepcopy(self.initial.manifest)
        row = copy.deepcopy(roster['cases'][0])
        roster['cases'] = []
        for identity in ('a', 'b', 'c', 'd'):
            c = dict(row, case_id=identity, canonical_package='synthetic-' + identity,
                     campaign_or_package_group='group-' + identity, artifacts=None)
            roster['cases'].append(c)
        expected = sorted(roster['cases'], key=lambda c: readiness.selection_key(
            c['canonical_package'], c['base_version'], c['head_version']))[:2]
        plan = repeats.construct_plan(roster, readiness.SEED, ['development-a', 'development-b'])
        self.assertEqual(plan['selection']['development-a']['selected'], [c['case_id'] for c in expected])
        self.assertEqual(plan['selection']['development-b']['shortfall'], 2)
        roster['cases'].reverse()
        for c in roster['cases']:
            c['artifacts'] = copy.deepcopy(row['artifacts'])
        self.assertEqual(plan, repeats.construct_plan(roster, readiness.SEED, ['development-a', 'development-b']))

    def test_capture_change_and_case_denominator_not_inflated(self):
        self.add_repeat(1)
        self.add_repeat(2, missed=True)
        result = self.analyze()
        self.assertEqual(result['original_scheduled_cases'], 1)
        self.assertEqual(result['additional_independent_cases'], 0)
        self.assertEqual(result['overall']['scheduled_conditions'], 3)
        comparison = result['cases'][0]['checkpoint_comparisons']['risk_checkpoint']
        self.assertEqual(comparison['counts']['both_captured'], 1)
        self.assertEqual(comparison['counts']['first_only_captured'], 2)
        self.assertAlmostEqual(comparison['agreement_rate'], 1 / 3)
        self.assertFalse(comparison['comparisons_are_independent_samples'])

    def test_repeated_miss_is_not_described_as_correct(self):
        self.add_repeat(1, missed=True)
        self.add_repeat(2, missed=True)
        result = self.analyze()['cases'][0]['checkpoint_comparisons']['risk_checkpoint']
        self.assertEqual(result['counts']['both_missed'], 1)
        self.assertFalse(result['agreement_implies_correctness'])

    def test_retry_does_not_create_an_extra_condition(self):
        self.add_repeat(1, retry=True)
        result = self.analyze()
        condition = result['cases'][0]['conditions'][1]
        self.assertEqual(len(condition['attempts']), 2)
        self.assertEqual(result['overall']['scheduled_conditions'], 3)
        self.assertEqual(result['overall']['assessed_conditions'], 2)

    def test_unknown_unreported_and_pending_keep_missing_comparisons(self):
        self.add_repeat(1, scenario='timeout')
        self.add_repeat(2, pending=True)
        result = self.analyze()
        self.assertEqual(result['overall']['acquisition_counts'], {'complete': 2, 'unknown': 1})
        self.assertEqual(result['overall']['assessed_conditions'], 1)
        comparison = result['cases'][0]['checkpoint_comparisons']['risk_checkpoint']
        self.assertEqual(comparison['counts']['missing_assessment'], 3)
        self.assertIsNone(comparison['agreement_rate'])

    def test_unresolved_mapping_has_conditional_sensitivity_bounds(self):
        self.add_repeat(1, unresolved=True)
        self.add_repeat(2)
        c = self.analyze()['cases'][0]['checkpoint_comparisons']['risk_checkpoint']
        self.assertEqual(c['counts']['unresolved'], 2)
        self.assertEqual(c['agreement_rate'], 1)
        self.assertAlmostEqual(c['agreement_lower'], 1 / 3)
        self.assertEqual(c['agreement_upper'], 1)

    def test_all_repeats_unreported_are_not_zero_agreement(self):
        result = self.analyze()
        self.assertEqual(result['overall']['acquisition_counts']['not_reported'], 2)
        self.assertIsNone(result['overall']['case_agreement']['risk_checkpoint']['mean'])

    def test_unreported_initial_case_remains_selected_with_unknown_checkpoint_scope(self):
        self.initial.manifest['cases'][0]['artifacts'] = None
        self.roster_hash = self.initial.write(self.roster, self.initial.manifest)
        result = self.analyze()
        self.assertEqual(result['selected_cases'], 1)
        self.assertEqual(result['overall']['acquisition_counts'], {'not_reported': 3})
        self.assertIsNone(result['cases'][0]['checkpoint_comparisons'])
        self.assertIsNone(result['overall']['case_agreement']['risk_checkpoint']['mean'])

    def test_changed_request_rejected_before_repeat_packet(self):
        with self.assertRaises(ValueError):
            self.add_repeat(1, max_output_tokens=2048)
        self.assertFalse((self.root / 'scoring-r1').exists())

    def test_wrong_repeat_index_or_duplicate_index_rejected(self):
        refs = self.add_repeat(1)
        self.index['records'][1]['artifacts'] = refs
        with self.assertRaises(ValueError):
            self.analyze()
        self.index['records'][1]['repetition'] = 1
        with self.assertRaises(ValueError):
            self.analyze()

    def test_omitted_scheduled_repeat_is_rejected(self):
        self.index['records'].pop()
        with self.assertRaises(ValueError):
            self.analyze()

    def test_tampered_repeat_score_recomputed(self):
        refs = self.add_repeat(1)
        path = self.root / refs['report']['path']
        report = artifacts.load(path)
        report['method']['metrics']['risk_capture']['rate'] = 0.5
        refs['report']['sha256'] = self.initial.write(path, report)
        with self.assertRaises(ValueError):
            self.analyze()

    def test_changed_initial_metadata_or_plan_cannot_reselect_after_results(self):
        plan = artifacts.load(self.plan_path)
        plan['selected'] = []
        with self.assertRaises(ValueError):
            repeats.validate_plan(plan)
        self.initial.manifest['cases'][0]['stratum'] = 'development-b'
        self.roster_hash = self.initial.write(self.roster, self.initial.manifest)
        with self.assertRaises(ValueError):
            self.analyze()

    def test_main_packet_promotion_rejected(self):
        refs = self.add_repeat(1)
        path = self.root / refs['packet']['path']
        packet = artifacts.load(path)
        packet['purpose'] = 'main'
        digest = self.initial.write(path, packet)
        with self.assertRaises(ValueError):
            repeats.score_repeat(path, digest, self.root / refs['annotation']['path'],
                                  refs['annotation']['sha256'], self.root / 'invalid-report.json')

    def test_cli_offline_and_no_overwrite(self):
        self.add_repeat(1)
        index_hash = self.initial.write(self.index_path, self.index)
        proc = subprocess.run([sys.executable, str(Path(repeats.__file__)), 'analyze',
            '--plan', str(self.plan_path), '--plan-sha256', self.plan_hash,
            '--roster', str(self.roster), '--roster-sha256', self.roster_hash,
            '--index', str(self.index_path), '--index-sha256', index_hash,
            '--output', str(self.output)], capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(proc.stdout)['api_calls'], 0)
        with self.assertRaises(FileExistsError):
            self.analyze()


if __name__ == '__main__':
    unittest.main()
