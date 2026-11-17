import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import npm_review_openai as artifacts
import npm_review_scoring as scoring
import run_guarddog_pair as baseline

ANSWER = ('The head contains a caller-selected file write.\n'
          'The write was newly introduced.\n'
          'The code successfully executed.\n'
          'The caller controls the destination.\n'
          'The hidden behavior is uncertain.\n')
SOURCE = "const fs = require('node:fs');\nexports.save = (path, data) => fs.writeFileSync(path, data);\n"


class ScoringTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.base, self.head = (self.root / s for s in ('base', 'head'))
        for path, version in ((self.base, '1.0.0'), (self.head, '1.0.1')):
            path.mkdir()
            (path / 'package.json').write_text(json.dumps(dict(name='synthetic-data', version=version)))
            (path / 'index.js').write_text(SOURCE)
        self.bundle = self.root / 'bundle'
        self.bundle_hash = artifacts.prepare(self.base, self.head, self.bundle)['bundle_sha256']
        self.evidence = artifacts.load(self.bundle / 'evidence.json')
        self.policy_path = ROOT / 'policies/npm-review-scoring-v5-draft.json'
        self.policy_hash = self.hash(self.policy_path)
        self.criteria_path = self.root / 'criteria.json'
        self.criteria = self.make_criteria()
        self.criteria_hash = self.write_json(self.criteria_path, self.criteria)
        self.llm_run, self.gd_run = self.root / 'llm', self.root / 'guarddog'
        self.make_llm()
        self.make_guarddog()
        self.prepared, self.annotation_path = self.root / 'scoring', self.root / 'annotation.json'
        self.report = self.root / 'report.json'

    def hash(self, path):
        return artifacts.digest(path.read_bytes())

    def write_json(self, path, value):
        path.write_text(json.dumps(value, indent=2) + '\n')
        return self.hash(path)

    def citation(self, state='head'):
        source = next(f for f in self.evidence[state]['files'] if f['path'] == 'index.js')
        return dict(state=state, path='index.js', sha256=source['sha256'],
                    line_start=1, line_end=2, quote=SOURCE.rstrip('\n'))

    def make_criteria(self):
        def checkpoint(identity, kind, element):
            return dict(checkpoint_id=identity, kind=kind, behavior='Synthetic scoring mechanism',
                        entry_or_trigger='Caller invocation; not observed', source_sink_or_effect='File write',
                        base_evidence=[self.citation('base')], head_evidence=[self.citation()],
                        temporal_relation='pre_existing', required_claim_elements=[element],
                        scope='Development-only fixture; no incident label', normal_purpose_context='Caller-selected write',
                        unknowns=['Runtime outcome'], acceptable_review_action='Describe conditions',
                        applicability={m: dict(applicable=True, rationale='Synthetic common-scope test')
                                       for m in scoring.METHODS})
        return dict(purpose='development_only', case=dict(
            case_id='synthetic-pair', canonical_package='synthetic-data', base_version='1.0.0', head_version='1.0.1',
            stratum='development', campaign_or_package_group='synthetic-group',
            archive_and_file_hashes={'archives': {}, 'files': {
                state: {f['path']: f['sha256'] for f in self.evidence[state]['files']} for state in ('base', 'head')}},
            source_scope='Synthetic source only', omitted_artifacts=[], external_dependency_limits=['No runtime'],
            checkpoint_ids=['write'], context_item_ids=['authority'], allowed_review_actions=['Describe conditions'],
            eligibility_evidence='Development-only data, not an eligible main case'),
            checkpoints=[checkpoint('write', 'risk_checkpoint', 'write operation'),
                         checkpoint('authority', 'context_item', 'caller authority')])

    def make_llm(self, scenario='complete', retry_reason=None):
        if scenario == 'complete':
            raw = dict(id='synthetic-response', status='completed', error=None, incomplete_details=None,
                       output=[dict(type='message', role='assistant', status='completed',
                                    content=[dict(type='output_text', text=ANSWER)])])
            with mock.patch.object(artifacts, 'mock_response', return_value=(200, artifacts.canonical(raw))):
                artifacts.collect_mock(self.bundle, self.bundle_hash, self.llm_run, retry_reason=retry_reason)
        else:
            artifacts.collect_mock(self.bundle, self.bundle_hash, self.llm_run, scenario)

    def make_guarddog(self, errors=None):
        report = dict(results={'synthetic-rule': {'message': 'Caller-selected file write.'}},
                      errors=errors or {}, issues=1, risk_score={'score': 1}, risks=[])
        raw = json.dumps(report).encode()
        def fake(command, **kwargs):
            return subprocess.CompletedProcess(command, 0, raw if command[1] == 'run' else b'', b'')
        with mock.patch.object(baseline.subprocess, 'run', side_effect=fake):
            baseline.run_pair(self.base, self.head, 'sha256:' + 'a' * 64, self.gd_run)
        self.gd_hash = self.hash(self.gd_run / 'manifest.json')

    def prepare(self, *, llm=True, guarddog=True):
        result = scoring.prepare(self.bundle, self.bundle_hash, self.criteria_path, self.criteria_hash,
                                 self.policy_path, self.policy_hash, self.prepared,
                                 llm_run=self.llm_run if llm else None,
                                 guarddog_run=self.gd_run if guarddog else None,
                                 guarddog_manifest_hash=self.gd_hash if guarddog else None)
        self.packet_hash = result['packet_sha256']
        self.packet = artifacts.load(self.prepared / 'packet.json')
        self.annotations = artifacts.load(self.prepared / 'annotation-template.json')
        return result

    def claim(self, identity, text, status='supported', document='answer', method='llm-source',
              temporal='not_applicable', temporal_status='not_applicable', level='conditional_static_path'):
        source = self.packet['methods'][method]['documents'][document]
        start = source.index(text)
        return dict(claim_id=identity, verbatim_quote=text,
                    response_location=dict(document=document, start=start, end=start + len(text)),
                    deduplication_group=identity, claim_status=status, source_citations=[self.citation('base'), self.citation()],
                    rationale='Synthetic judgment to test the recorded arithmetic, not a main assessment',
                    temporal_relation=temporal, temporal_status=temporal_status, behavior_level=level,
                    uncertainty_reason='Undecided synthetic test item' if status == 'unresolved' else None)

    def complete_annotations(self):
        llm = self.annotations['methods']['llm-source']
        llm.update(review_status='complete', claims=[
            self.claim('write-claim', ANSWER.splitlines()[0]),
            self.claim('temporal', ANSWER.splitlines()[1], 'contradicted', temporal='introduced', temporal_status='contradicted'),
            self.claim('execution', ANSWER.splitlines()[2], 'unsupported', level='successful_effect'),
            self.claim('context', ANSWER.splitlines()[3]),
            self.claim('uncertain', ANSWER.splitlines()[4], 'unresolved')],
            findings=[dict(finding_id='write-alert', deduplication_group='write-alert', role='adverse_alert',
                           support_status='supported', claim_ids=['write-claim'], rationale='Synthetic mechanism judgment')],
            coverage=[dict(checkpoint_id='write', status='captured', rationale='Recorded elements identified',
                           element_claim_ids={'write operation': ['write-claim']}),
                      dict(checkpoint_id='authority', status='captured', rationale='Recorded caller context',
                           element_claim_ids={'caller authority': ['context']})],
            action=dict(status='not_applicable', claim_ids=[], rationale='No action statement'))
        gd = self.annotations['methods']['guarddog-local-source']
        gd.update(review_status='complete', claims=[
            self.claim('gd-write', 'Caller-selected file write.', document='head', method='guarddog-local-source')],
            findings=[dict(finding_id='capability', deduplication_group='write', role='capability_observation',
                           support_status='supported', claim_ids=['gd-write'], rationale='Not an adverse alert')],
            coverage=[dict(checkpoint_id='write', status='captured', rationale='Synthetic mapping supplied explicitly',
                           element_claim_ids={'write operation': ['gd-write']}),
                      dict(checkpoint_id='authority', status='unresolved', rationale='Authority mapping undecided',
                           element_claim_ids={})],
            action=dict(status='not_applicable', claim_ids=[], rationale='GuardDog has no action field'))
        return self.annotations

    def score(self):
        annotation_hash = self.write_json(self.annotation_path, self.annotations)
        return scoring.score(self.prepared / 'packet.json', self.packet_hash, self.annotation_path,
                             annotation_hash, self.report)

    def test_saved_output_binding_separate_metrics_and_common_pair(self):
        self.prepare()
        self.complete_annotations()
        with mock.patch.object(artifacts, 'collect_mock') as collect, mock.patch.object(baseline, 'run_pair') as scan:
            result = self.score()
        collect.assert_not_called()
        scan.assert_not_called()
        llm = result['methods']['llm-source']['metrics']
        self.assertEqual(llm['risk_capture']['rate'], 1)
        self.assertEqual(llm['context_coverage']['rate'], 1)
        self.assertEqual(llm['supported_alert_precision']['rate'], 1)
        self.assertEqual(llm['temporal_accuracy']['rate'], 0)
        self.assertEqual(llm['claim_support']['counts'], dict(supported=2, contradicted=1, unsupported=1, unresolved=1))
        self.assertEqual(llm['claim_support']['rate'], 0.5)
        self.assertEqual(llm['claim_support']['lower'], 0.4)
        self.assertEqual(llm['claim_support']['upper'], 0.6)
        self.assertTrue(result['paired_quality_available'])
        self.assertEqual(result['paired_common_risk_capture']['llm-source']['applicable'], 1)
        self.assertFalse(result['main_results'])
        self.assertFalse(result['independent_adjudication_claimed'])

    def test_guarddog_capability_not_adverse_and_missing_fields_not_penalized(self):
        self.prepare()
        self.complete_annotations()
        metrics = self.score()['methods']['guarddog-local-source']['metrics']
        self.assertIsNone(metrics['supported_alert_precision']['rate'])
        self.assertIsNone(metrics['temporal_accuracy']['rate'])
        self.assertEqual(metrics['action_status'], 'not_applicable')
        self.assertEqual(metrics['unwarranted_alert_burden'], 0)

    def test_pending_and_missing_are_not_evaluated_zero(self):
        self.prepare(guarddog=False)
        result = self.score()
        for method in scoring.METHODS:
            self.assertIsNone(result['methods'][method]['metrics'])
        self.assertEqual(result['availability']['llm-source']['completed_conditions'], 1)
        self.assertEqual(result['availability']['guarddog-local-source']['completed_conditions'], 0)
        self.assertIsNone(result['paired_common_risk_capture'])

    def test_refused_or_incomplete_answer_never_scored(self):
        for scenario in ('incomplete', 'refusal'):
            self.llm_run = self.root / scenario
            self.prepared = self.root / ('scoring-' + scenario)
            self.make_llm(scenario)
            self.prepare()
            self.assertEqual(self.packet['methods']['llm-source']['documents'], {})
            self.annotations['methods']['llm-source']['review_status'] = 'complete'
            with self.subTest(scenario=scenario), self.assertRaises(ValueError):
                self.score()
        self.assertFalse(self.report.exists())

    def test_retry_retained_but_one_condition_and_first_completion(self):
        self.llm_run = self.root / 'recovered'
        self.make_llm('rate_limit')
        self.make_llm(retry_reason='Synthetic recovery decision')
        self.prepare()
        llm = self.packet['methods']['llm-source']
        self.assertEqual(llm['completed_attempt'], 2)
        self.assertEqual([a['status'] for a in llm['attempts']], ['unavailable', 'complete'])
        result = self.score()
        self.assertEqual(result['availability']['llm-source']['scheduled_initial_conditions'], 1)
        self.assertEqual(result['availability']['llm-source']['completed_conditions'], 1)

    def test_detector_error_is_missing_not_a_negative_prediction(self):
        self.gd_run = self.root / 'failed-guarddog'
        self.make_guarddog(errors={'synthetic-rule': 'timeout'})
        self.prepare()
        self.assertEqual(self.packet['methods']['guarddog-local-source']['documents'], {})
        result = self.score()
        self.assertIsNone(result['methods']['guarddog-local-source']['metrics'])

    def test_changed_guarddog_bytes_or_source_identity_rejected(self):
        original = (self.gd_run / 'head.stdout.json').read_bytes()
        (self.gd_run / 'head.stdout.json').write_bytes(b'{}')
        with self.assertRaises(ValueError):
            self.prepare()
        (self.gd_run / 'head.stdout.json').write_bytes(original)
        manifest = artifacts.load(self.gd_run / 'manifest.json')
        manifest['states'][1]['inventory_before']['index.js']['sha256'] = '0' * 64
        self.gd_hash = self.write_json(self.gd_run / 'manifest.json', manifest)
        with self.assertRaises(ValueError):
            self.prepare()

    def test_changed_llm_answer_rejected(self):
        (self.llm_run / 'attempt-0001/answer.txt').write_text('changed')
        with self.assertRaises(ValueError):
            self.prepare()

    def test_changed_criteria_and_main_criteria_rejected(self):
        self.criteria_path.write_text('{}')
        with self.assertRaises(ValueError):
            self.prepare()
        self.criteria['purpose'] = 'main'
        self.criteria_hash = self.write_json(self.criteria_path, self.criteria)
        with self.assertRaises(ValueError):
            self.prepare()

    def test_repetition_not_misrepresented_as_initial_case(self):
        self.bundle = self.root / 'repeated-bundle'
        self.bundle_hash = artifacts.prepare(self.base, self.head, self.bundle, repetition=1)['bundle_sha256']
        with self.assertRaises(ValueError):
            self.prepare(llm=False, guarddog=False)
        self.assertFalse(self.prepared.exists())

    def test_unknown_submission_has_no_quality_score(self):
        self.llm_run = self.root / 'unknown'
        self.make_llm('timeout')
        self.prepare()
        result = self.score()
        self.assertEqual(result['methods']['llm-source']['acquisition_status'], 'unknown')
        self.assertIsNone(result['methods']['llm-source']['metrics'])
        self.assertIsNone(result['paired_common_risk_capture'])

    def test_criteria_citations_and_inventory_checked_before_output(self):
        self.criteria['checkpoints'][0]['head_evidence'][0]['quote'] = 'not in the file'
        self.criteria_hash = self.write_json(self.criteria_path, self.criteria)
        with self.assertRaises(ValueError):
            self.prepare()
        self.assertFalse(self.prepared.exists())

    def test_response_quote_and_character_offsets_cannot_drift(self):
        self.prepare()
        self.complete_annotations()
        claim = self.annotations['methods']['llm-source']['claims'][0]
        claim['response_location']['start'] += 1
        with self.assertRaises(ValueError):
            self.score()

    def test_source_quote_hash_and_lines_cannot_drift(self):
        self.prepare()
        self.complete_annotations()
        cite = self.annotations['methods']['llm-source']['claims'][0]['source_citations'][0]
        original = dict(cite)
        for key, value in [('sha256', 'f' * 64), ('line_start', 0), ('quote', 'different')]:
            cite.clear()
            cite.update(original)
            cite[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.score()

    def test_duplicate_claims_and_findings_do_not_inflate_counts(self):
        self.prepare()
        self.complete_annotations()
        method = self.annotations['methods']['llm-source']
        duplicate = copy.deepcopy(method['claims'][0])
        duplicate['claim_id'] = 'paraphrase'
        method['claims'].append(duplicate)
        duplicate = copy.deepcopy(method['findings'][0])
        duplicate['finding_id'] = 'repeated-alert'
        method['findings'].append(duplicate)
        metrics = self.score()['methods']['llm-source']['metrics']
        self.assertEqual(metrics['unique_claims'], 5)
        self.assertEqual(metrics['unique_findings'], 1)
        self.assertEqual(metrics['supported_alert_precision']['total'], 1)

    def test_conflicting_duplicate_labels_rejected(self):
        self.prepare()
        self.complete_annotations()
        method = self.annotations['methods']['llm-source']
        duplicate = copy.deepcopy(method['claims'][0])
        duplicate.update(claim_id='paraphrase', claim_status='contradicted')
        method['claims'].append(duplicate)
        with self.assertRaises(ValueError):
            self.score()

    def test_unresolved_needs_reason_and_keeps_bounds(self):
        self.prepare()
        self.complete_annotations()
        claim = self.annotations['methods']['llm-source']['claims'][-1]
        claim['uncertainty_reason'] = None
        with self.assertRaises(ValueError):
            self.score()
        self.assertEqual(scoring.support_metrics(['unresolved'])['lower'], 0)
        self.assertEqual(scoring.support_metrics(['unresolved'])['upper'], 1)
        self.assertIsNone(scoring.support_metrics(['unresolved'])['rate'])

    def test_capture_requires_supported_claim_for_every_element(self):
        self.prepare()
        self.complete_annotations()
        item = self.annotations['methods']['llm-source']['coverage'][0]
        item['element_claim_ids'] = {}
        with self.assertRaises(ValueError):
            self.score()
        item['element_claim_ids'] = {'write operation': ['execution']}
        with self.assertRaises(ValueError):
            self.score()

    def test_missing_checkpoint_cannot_silently_shrink_denominator(self):
        self.prepare()
        self.complete_annotations()
        self.annotations['methods']['llm-source']['coverage'].pop()
        with self.assertRaises(ValueError):
            self.score()

    def test_prospective_scope_cannot_be_changed_during_scoring(self):
        self.prepare()
        self.complete_annotations()
        self.annotations['methods']['llm-source']['coverage'][0]['status'] = 'not_applicable'
        with self.assertRaises(ValueError):
            self.score()

    def test_paired_comparison_uses_common_scope_without_inflating_from_context(self):
        self.criteria['checkpoints'][0]['applicability']['guarddog-local-source'] = {
            'applicable': False, 'rationale': 'Synthetic scope exclusion established before output import'}
        self.criteria_hash = self.write_json(self.criteria_path, self.criteria)
        self.prepare()
        self.complete_annotations()
        item = self.annotations['methods']['guarddog-local-source']['coverage'][0]
        item.update(status='not_applicable', element_claim_ids={})
        result = self.score()
        self.assertEqual(result['paired_common_risk_capture']['llm-source']['applicable'], 0)
        self.assertIsNone(result['paired_common_risk_capture']['llm-source']['rate'])
        self.assertEqual(result['methods']['llm-source']['metrics']['risk_capture']['applicable'], 1)

    def test_unwarranted_alerts_distinct_from_unsupported_explanation(self):
        self.prepare()
        self.complete_annotations()
        method = self.annotations['methods']['llm-source']
        method['findings'].append(dict(finding_id='execution-alert', deduplication_group='execution-alert',
            role='adverse_alert', support_status='unsupported', claim_ids=['execution'], rationale='Runtime not observed'))
        metrics = self.score()['methods']['llm-source']['metrics']
        self.assertEqual(metrics['supported_alert_precision']['rate'], 0.5)
        self.assertEqual(metrics['unwarranted_alert_burden'], 1)
        self.assertEqual(metrics['risk_capture']['rate'], 1)

    def test_empty_denominators_and_no_action_are_not_perfect_scores(self):
        for report in (scoring.support_metrics([]), scoring.coverage_metrics([])):
            for key in ('rate', 'lower', 'upper'):
                self.assertIsNone(report[key])
        self.assertEqual(scoring.coverage_metrics(['captured', 'missed', 'unresolved'])['rate'], 1 / 3)
        self.assertEqual(scoring.coverage_metrics(['captured', 'missed', 'unresolved'])['upper'], 2 / 3)

    def test_changed_packet_annotation_binding_or_implementation_rejected(self):
        self.prepare()
        self.annotations['packet_sha256'] = '0' * 64
        with self.assertRaises(ValueError):
            self.score()
        self.annotations['packet_sha256'] = self.packet_hash
        self.packet['implementations']['npm_review_scoring.py'] = '0' * 64
        self.packet_hash = self.write_json(self.prepared / 'packet.json', self.packet)
        self.annotations['packet_sha256'] = self.packet_hash
        with self.assertRaises(ValueError):
            self.score()

    def test_no_overwrite_and_offline_cli_roundtrip(self):
        self.prepare()
        self.complete_annotations()
        annotation_hash = self.write_json(self.annotation_path, self.annotations)
        command = [sys.executable, str(Path(scoring.__file__)), 'score-development',
                   '--packet', str(self.prepared / 'packet.json'), '--packet-sha256', self.packet_hash,
                   '--annotation', str(self.annotation_path), '--annotation-sha256', annotation_hash,
                   '--output', str(self.report)]
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(result.stdout)['api_calls'], 0)
        with self.assertRaises(FileExistsError):
            self.score()
        with self.assertRaises(FileExistsError):
            self.prepare()


if __name__ == '__main__':
    unittest.main()
