import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import npm_review_study_binding as binding
import npm_review_inputs as inputs
import npm_review_candidate_preflight as counts
import npm_review_openai as a
import npm_review_readiness as readiness


class BindingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.policy = dict(schema_version=1, status='candidate_not_frozen',
                           purpose='source_input_preparation_not_generation', model='synthetic-model',
                           reasoning_effort='medium', max_output_tokens=128,
                           instructions='Review source without executing it.',
                           scope='all_collected_root_files_utf8_text_with_explicit_non_text_omissions',
                           identity_display='neutral_wrapper_aliases_original_source_names_retained',
                           source_line_view='numbered_splitlines_keepends_reversible_original_text')
        self.write('policy.json', self.policy)
        self.write('limits.json', dict(schema_version=1, model='synthetic-model', input_limit=1000,
                                      context_limit=2000, reference='synthetic test limits'))
        self.rows, self.refs = [], {}
        for i, stratum in enumerate(readiness.STRATA):
            package = 'synthetic-' + str(i)
            source_dirs = {}
            for state, version in [('base','1.0.0'),('head','1.0.1')]:
                rel = 'sources/' + package + '/' + state
                self.write(rel + '/package.json', dict(name=package, version=version))
                (self.root / rel / 'index.js').write_text('module.exports = ' + str(i) + ';\n')
                source_dirs[state] = rel
            row = dict(candidate_id=package, package=package, base_version='1.0.0', head_version='1.0.1',
                       stratum=stratum, group_id='group-' + str(i), decision='pending', selected=False,
                       checks={g:('pending' if g=='native_input_fit' else 'verified') for g in readiness.GATES},
                       frame='synthetic', selection_key=readiness.selection_key(package,'1.0.0','1.0.1'),
                       source_directories=source_dirs)
            queue='queue-' + str(i) + '.json'; self.write(queue,dict(cases=[row]))
            criterion=dict(package=package, normal_purpose='PRIVATE-EXPECTED-ANSWER-' + str(i),
                           limitations=['Conditional static evidence, no runtime execution'])
            criteria='criteria-' + str(i) + '.json'; self.write(criteria,criterion)
            bound=dict(candidate_id=package,queue_sha256=self.sha(queue),
                       criteria=dict(package=package,file_sha256=self.sha(criteria),json_pointer='',
                                     record_sha256=a.digest(a.canonical(criterion))),states={})
            for state, rel in source_dirs.items():
                inv=a.inventory(self.root/rel)
                bound['states'][state]={'files':{f['path']:{'sha256':f['sha256'],'bytes':f['bytes']} for f in inv['files']}}
            bp='bindings-' + str(i) + '.json'; self.write(bp,bound)
            bundle='bundles/' + package
            prepared=inputs.prepare(self.root/source_dirs['base'],self.root/source_dirs['head'],
                self.root/queue,self.sha(queue),package,self.root/bp,self.sha(bp),self.root/criteria,
                self.sha(criteria),self.root/'policy.json',self.sha('policy.json'),self.root/bundle)
            count_dir='counts/' + package
            contract,_=counts.contract_for(self.root/bundle,prepared['bundle_sha256'],self.root/'limits.json',self.sha('limits.json'))
            request_id='synthetic-' + str(i)
            self.write(count_dir+'/contract.json',contract)
            self.write(count_dir+'/environment.json',counts.environment())
            self.write(count_dir+'/started.json',dict(contract_sha256=a.digest(a.canonical(contract)),
                       request_sha256=contract['request_sha256'],endpoint=contract['endpoint'],request_id=request_id))
            raw=a.canonical({'object':'response.input_tokens','input_tokens':100})
            (self.root/count_dir/'count-response.json').write_bytes(raw)
            self.write(count_dir+'/result.json',dict(status='complete',http_status=200,reason=None,
                       request_id=request_id,input_tokens=100,fits_recorded_limits=True,
                       response_sha256=a.digest(raw),response_bytes=len(raw)))
            ref=dict(bundle=bundle,bundle_sha256=prepared['bundle_sha256'],count_directory=count_dir)
            row=copy.deepcopy(row);row.update(decision='eligible',selected=True,
                checks={g:'verified' for g in readiness.GATES},native_count_evidence=ref,
                native_count_status=dict(input_tokens=100,status='complete',fits_recorded_limits=True))
            self.rows.append(row);self.refs[package]=ref
        self.selection=dict(schema_version=1,selection_frozen=True,sampling_seed=readiness.SEED,
                            cases=self.rows,source_inputs=self.refs,counts=dict(G=1,C=1,R=1,N=3))
        self.write('selection.json',self.selection)

    def write(self,path,value):
        p=self.root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(a.canonical(value)+b'\n')

    def sha(self,path):
        return binding.sha(self.root/path)

    def build(self):
        return binding.build(self.root,'selection.json',self.sha('selection.json'),
                             'limits.json',self.sha('limits.json'),'corpus')

    def prepare(self):
        return binding.prepare(self.root,'selection.json',self.sha('selection.json'),
                               'limits.json',self.sha('limits.json'),'corpus',self.root/'prepared')

    def test_lifecycle_and_request_separation(self):
        r=self.prepare();v=binding.verify(self.root,self.root/'prepared',r['binding_sha256'])
        self.assertEqual(v['planned_llm_conditions'],9)
        self.assertEqual(v['baseline_state_scans'],6)
        self.assertFalse(v['executable'])
        for p in (self.root/'prepared/requests').iterdir():
            self.assertNotIn('PRIVATE-EXPECTED',p.read_text())
        self.assertTrue(any('PRIVATE-EXPECTED' in p.read_text() for p in (self.root/'prepared/scoring').iterdir()))

    def test_repeat_selection_is_order_independent_and_same_request(self):
        first=self.build();self.selection['cases'].reverse();self.write('selection.json',self.selection)
        other=self.build();self.assertEqual(first['conditions'],other['conditions'])
        for c in other['cases']:
            self.assertEqual({x['request_sha256'] for x in other['conditions'] if x['case_id']==c['case_id']},
                             {c['request_sha256']})

    def test_duplicate_group_rejected(self):
        self.selection['cases'][1]['group_id']=self.selection['cases'][0]['group_id'];self.write('selection.json',self.selection)
        with self.assertRaises(ValueError):self.build()

    def test_pending_selected_gate_rejected(self):
        self.selection['cases'][0]['checks']['criteria']='pending';self.write('selection.json',self.selection)
        with self.assertRaises(ValueError):self.build()

    def test_unmeasured_is_not_fit(self):
        path=self.refs['synthetic-0']['count_directory']+'/result.json'
        r=json.loads((self.root/path).read_text());r.update(status='unavailable',http_status=400,reason='http_400');self.write(path,r)
        with self.assertRaises(ValueError):self.build()

    def test_changed_original_source_rejected(self):
        p=self.root/self.rows[0]['source_directories']['head']/'index.js';p.write_text('changed\n')
        with self.assertRaises(ValueError):self.build()

    def test_changed_request_rejected(self):
        p=self.root/self.refs['synthetic-0']['bundle']/'request.json';p.write_text('{}')
        with self.assertRaises(ValueError):self.build()

    def test_count_response_hash_rejected(self):
        p=self.root/self.refs['synthetic-0']['count_directory']/'count-response.json';p.write_text('{"input_tokens":1}')
        with self.assertRaises(ValueError):self.build()

    def test_started_identity_rejected(self):
        path=self.refs['synthetic-0']['count_directory']+'/started.json'
        d=json.loads((self.root/path).read_text());d['request_id']='wrong';self.write(path,d)
        with self.assertRaises(ValueError):self.build()

    def test_current_limit_tighter_than_historical(self):
        d=json.loads((self.root/'limits.json').read_text());d['input_limit']=99;self.write('limits.json',d)
        with self.assertRaises(ValueError):self.build()

    def test_current_limit_recheck_preserves_historical_receipt(self):
        d=json.loads((self.root/'limits.json').read_text());d['input_limit']=900;self.write('limits.json',d)
        r=self.build();self.assertTrue(r['cases'][0]['count']['fits_current_limits'])

    def test_symlink_ancestor_rejected(self):
        (self.root/'linked').symlink_to(self.root/'sources',target_is_directory=True)
        with self.assertRaises(ValueError):binding.path_in(self.root,'linked/synthetic-0/base',directory=True)

    def test_traversal_rejected(self):
        with self.assertRaises(ValueError):binding.path_in(self.root,'sources/../selection.json')

    def test_preparation_cannot_overwrite(self):
        self.prepare()
        with self.assertRaises(FileExistsError):self.prepare()

    def test_extra_prepared_file_rejected(self):
        r=self.prepare();(self.root/'prepared/requests/answer-key.json').write_text('{}')
        with self.assertRaises(ValueError):binding.verify(self.root,self.root/'prepared',r['binding_sha256'])

    def test_scoring_packet_tamper_rejected(self):
        r=self.prepare();p=next((self.root/'prepared/scoring').iterdir());p.write_text('{}')
        with self.assertRaises(ValueError):binding.verify(self.root,self.root/'prepared',r['binding_sha256'])

    def test_reference_mismatch_rejected(self):
        self.selection['source_inputs']['synthetic-0']=self.refs['synthetic-1'];self.write('selection.json',self.selection)
        with self.assertRaises(ValueError):self.build()

    def test_expected_identity_rejected(self):
        r=self.prepare()
        with self.assertRaises(ValueError):binding.verify(self.root,self.root/'prepared','0'*64)


if __name__=='__main__':
    unittest.main()
