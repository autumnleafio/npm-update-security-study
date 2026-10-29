import copy
import importlib.util
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from npm_review_baseline import evaluate, payload_from_messages, canonical_hash

spec = importlib.util.spec_from_file_location('assessment', ROOT/'scripts/prepare-npm-assessment.py')
assessment = importlib.util.module_from_spec(spec)
spec.loader.exec_module(assessment)


def observation(identifier, kind, path, details):
    return {'fact_id':identifier,'observation_type':kind,'source_path':path,'details':details,
            'analysis_phase':'pre-execution','collector_invoked_target_code':False,'runtime_observation_performed':False}


class RuleBaselineTest(unittest.TestCase):
    def setUp(self):
        self.policy=json.loads((ROOT/'policies/npm-observations-rules-v1.json').read_text())
        self.script='case-x/node_modules/component/postinstall.js'
        self.manifest='case-x/node_modules/component/package.json'
        self.payload={'projection_version':'npm-observations-v1','scope':'static',
           'artifacts':[{'path':p} for p in (self.script,self.manifest)],
           'observations':[
               observation('fact-1','source_pattern_observations',self.script,{'package':'component',
                   'command_execution_call_observed':True,'command_execution_api_reference_observed':True,
                   'observation_method':'predefined_text_patterns_not_ast_or_runtime'}),
               observation('fact-2','lifecycle_declaration',self.manifest,{'package':'component',
                   'script':'postinstall','command':'node postinstall.js'})]}

    def test_rule_evaluation_reads_no_files_and_changes_no_input(self):
        before=copy.deepcopy(self.payload)
        with patch('builtins.open',side_effect=AssertionError('Unexpected file read')), patch.object(Path,'read_text',side_effect=AssertionError('Unexpected file read')):
            report=evaluate(self.payload,self.policy)
        self.assertEqual(before,self.payload)
        self.assertEqual([x['rule_id'] for x in report['findings']],['R0-PROCESS-CALL'])
        self.assertEqual(report['findings'][0]['execution_relevance'],'direct_literal_lifecycle_target')
        self.assertIsNone(report['findings'][0]['risk_level'])

    def test_same_package_hook_does_not_link_every_file(self):
        self.payload['observations'][1]['details']['command']='node another.js'
        finding=evaluate(self.payload,self.policy)['findings'][0]
        self.assertEqual(finding['execution_relevance'],'lifecycle_declared_but_source_link_unknown')

    def test_filename_does_not_create_an_install_hook(self):
        self.payload['observations'].pop()
        self.assertEqual(evaluate(self.payload,self.policy)['findings'][0]['execution_relevance'],'unknown')
        self.payload['observations'].append(observation('fact-2','lifecycle_inventory',self.manifest,
            {'package':'component','declared_lifecycle_scripts':[], 'checked_scripts':['preinstall','install','postinstall','prepare']}))
        finding=evaluate(self.payload,self.policy)['findings'][0]
        self.assertEqual(finding['execution_relevance'],'no_declared_lifecycle_in_checked_fields')
        self.assertIn('fact-2',finding['supporting_observation_ids'])

    def test_url_encoding_and_environment_are_context_without_process_alert(self):
        details=self.payload['observations'][0]['details']
        details.update(command_execution_call_observed=False,command_execution_api_reference_observed=False,
                       encoding_api_reference_observed=True,environment_access_observed=True,
                       url_literal_observed=True,url_literals=['https://example.invalid/records'])
        report=evaluate(self.payload,self.policy)
        self.assertEqual(report['findings'],[])
        self.assertTrue(report['package_context'][0]['source_observations'][0]['context_flags']['environment_access_observed'])

    def test_renaming_packages_paths_or_versions_does_not_change_policy_decisions(self):
        original=evaluate(self.payload,self.policy)['findings']
        changed=json.loads(json.dumps(self.payload).replace('case-x','different-case').replace('component','unrelated-name'))
        for o in changed['observations']:o['details']['version']='99.7.3'
        result=evaluate(changed,self.policy)['findings']
        self.assertEqual([(f['rule_id'],f['execution_relevance']) for f in original],[(f['rule_id'],f['execution_relevance']) for f in result])

    def test_unsafe_or_composite_command_is_not_treated_as_a_direct_target(self):
        for command in ('node postinstall.js && other','node ../postinstall.js','node /tmp/postinstall.js','sh postinstall.js','node postinstall.js;other'):
            self.payload['observations'][1]['details']['command']=command
            self.assertNotEqual(evaluate(self.payload,self.policy)['findings'][0]['execution_relevance'],'direct_literal_lifecycle_target')

    def test_raw_content_duplicate_ids_or_string_flags_fail(self):
        bad=copy.deepcopy(self.payload);bad['artifacts'][0]['content']='hidden raw source'
        with self.assertRaises(ValueError):evaluate(bad,self.policy)
        bad=copy.deepcopy(self.payload);bad['observations'][1]['fact_id']='fact-1'
        with self.assertRaises(ValueError):evaluate(bad,self.policy)
        bad=copy.deepcopy(self.payload);bad['observations'][0]['details']['command_execution_call_observed']='false'
        with self.assertRaises(ValueError):evaluate(bad,self.policy)

    def test_ledger_source_changes_and_wrong_literals_are_rejected(self):
        ledger=json.loads((ROOT/'expectations/npm-chain-dev-v1.json').read_text())
        self.assertTrue(assessment.verify_sources(ledger,ROOT,Path('/fixtures')))
        changed=copy.deepcopy(ledger);next(iter(changed['sources'].values()))['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'source changed'):assessment.verify_sources(changed,ROOT,Path('/fixtures'))
        changed=copy.deepcopy(ledger);changed['cases'][0]['items'][2]['contains']=['nonexistent-code-sentinel']
        with self.assertRaisesRegex(ValueError,'literal expectation'):assessment.verify_sources(changed,ROOT,Path('/fixtures'))
