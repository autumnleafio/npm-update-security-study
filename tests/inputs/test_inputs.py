import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import npm_review_inputs as inputs
import npm_review_openai as a
import npm_review_readiness as r


class Inputs(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.row = dict(candidate_id='test:original-name', package='original-name', base_version='1.0.0', head_version='1.0.1',
                        decision='pending', selected=False, stratum='routine_update', group_id='test-group',
                        selection_key=r.selection_key('original-name', '1.0.0', '1.0.1'),
                        checks={g: 'pending' if g == 'native_input_fit' else 'verified' for g in r.GATES})
        for state, version in [('base', '1.0.0'), ('head', '1.0.1')]:
            d = self.root / state
            d.mkdir()
            (d/'package.json').write_text(json.dumps(dict(name='original-name', version=version)))
            (d/'index.js').write_bytes(('const x = "original-name";\r\n//日本語\u2028last ' + state).encode())
            (d/'opaque.bin').write_bytes(b'\x00\xff')
            (d/'empty').write_bytes(b'')
        self.queue = dict(cases=[self.row])
        self.criteria = {'cases': [dict(package='original-name', label='PRIVATE_EXPECTED_SENTINEL', checkpoints=['EXPECTED_ONLY'])]}
        self.policy = json.loads((Path(__file__).resolve().parents[2]/'policies/npm-review-input-v5-candidate.json').read_bytes())
        self.save('queue', self.queue)
        self.save('criteria', self.criteria)
        self.save('protocol', self.policy)
        self.bindings = dict(candidate_id=self.row['candidate_id'], queue_sha256=self.hash('queue'),
                             criteria=dict(file_sha256=self.hash('criteria'), package='original-name', json_pointer='/cases/0',
                                           record_sha256=a.digest(a.canonical(self.criteria['cases'][0]))),
                             states={s: dict(files={f['path']: dict(sha256=f['sha256'], bytes=f['bytes']) for f in a.inventory(self.root/s)['files']}) for s in ('base','head')})
        self.save('bindings', self.bindings)

    def save(self, name, value):
        (self.root/(name+'.json')).write_bytes(a.canonical(value)+b'\n')

    def hash(self, name):
        return a.digest((self.root/(name+'.json')).read_bytes())

    def prepare(self, dest='bundle'):
        return inputs.prepare(self.root/'base', self.root/'head', self.root/'queue.json', self.hash('queue'),
                              self.row['candidate_id'], self.root/'bindings.json', self.hash('bindings'),
                              self.root/'criteria.json', self.hash('criteria'), self.root/'protocol.json', self.hash('protocol'), self.root/dest)

    def verify(self, result):
        return inputs.verify(self.root/'bundle', result['bundle_sha256'])

    def test_full_source_reversible_and_requests_private(self):
        result = self.prepare()
        self.assertEqual(self.verify(result)['status'], 'verified_candidate_input')
        text = (self.root/'bundle/input.txt').read_bytes().decode()
        mapping = json.loads((self.root/'bundle/citation-map.json').read_bytes())
        for file in mapping['files']:
            if file['omission']:
                continue
            span = text[file['input_character_start']:file['input_character_end']]
            restored = ''.join(line.split(': ', 1)[1] for line in span.splitlines(keepends=True))
            self.assertEqual(restored.encode(), (self.root/file['state']/file['path']).read_bytes())
        self.assertIn('original-name', text)
        self.assertNotIn('PRIVATE_EXPECTED_SENTINEL', text)
        self.assertNotIn('EXPECTED_ONLY', text)
        for filename in ('request.json','token-request.json'):
            request = json.loads((self.root/'bundle'/filename).read_bytes())
            self.assertEqual(request['input'], text)
            self.assertNotIn('PRIVATE_EXPECTED_SENTINEL', json.dumps(request))
        self.assertEqual(result['non_text_files'], 2)
        self.assertIn('CONTENT OMITTED', text)
        self.assertIn('No newline at end', text)

    def test_stable_bundle_across_output_directories(self):
        self.assertEqual(self.prepare(), self.prepare('second'))

    def test_development_runner_rejects_candidate(self):
        result = self.prepare()
        with self.assertRaises(ValueError):
            a.verify(self.root/'bundle', result['bundle_sha256'])

    def test_changed_source_rejected(self):
        (self.root/'head/index.js').write_text('changed')
        with self.assertRaises(ValueError): self.prepare()
        self.assertFalse((self.root/'bundle').exists())

    def test_extra_source_rejected(self):
        (self.root/'head/extra').write_text('extra')
        with self.assertRaises(ValueError): self.prepare()

    def test_missing_source_rejected(self):
        (self.root/'head/empty').unlink()
        with self.assertRaises(ValueError): self.prepare()

    def test_source_symlink_rejected(self):
        (self.root/'head/link').symlink_to(self.root/'base/index.js')
        with self.assertRaises(ValueError): self.prepare()

    def test_wrong_criteria_record_rejected(self):
        self.criteria['cases'][0]['label'] = 'different'
        self.save('criteria', self.criteria)
        self.bindings['criteria']['file_sha256'] = self.hash('criteria')
        self.save('bindings', self.bindings)
        with self.assertRaises(ValueError): self.prepare()

    def test_wrong_criteria_file_rejected(self):
        self.criteria['irrelevant'] = True
        self.save('criteria', self.criteria)
        with self.assertRaises(ValueError): self.prepare()

    def test_changed_queue_rejected(self):
        self.queue['extra'] = True
        self.save('queue', self.queue)
        with self.assertRaises(ValueError): self.prepare()

    def test_unresolved_gate_rejected(self):
        self.row['checks']['source_identity'] = 'pending'
        self.save('queue', self.queue)
        with self.assertRaises(ValueError): self.prepare()

    def test_no_overwrite(self):
        self.prepare()
        with self.assertRaises(FileExistsError): self.prepare()

    def test_tampered_input_rejected(self):
        result = self.prepare()
        (self.root/'bundle/input.txt').write_text('truncated')
        with self.assertRaises(ValueError): self.verify(result)

    def test_main_promotion_rejected(self):
        self.prepare()
        p = self.root/'bundle/manifest.json'
        manifest = json.loads(p.read_bytes()); manifest['selected'] = True
        p.write_bytes(a.canonical(manifest))
        with self.assertRaises(ValueError): inputs.verify(p.parent, a.digest(p.read_bytes()))

    def test_wrong_native_policy_rejected(self):
        self.policy['identity_display'] = 'rewrite_source_names'
        self.save('protocol', self.policy)
        with self.assertRaises(ValueError): self.prepare()

    def test_wrong_version_rejected_with_matching_bytes(self):
        p = self.root/'head/package.json'
        p.write_text(json.dumps(dict(name='original-name', version='2.0.0')))
        self.bindings['states']['head']['files']['package.json'] = dict(sha256=a.digest(p.read_bytes()), bytes=p.stat().st_size)
        self.save('bindings', self.bindings)
        with self.assertRaises(ValueError): self.prepare()

    def test_pointer_escaped_package(self):
        self.assertEqual(inputs.pointer({'@a/b': {'~x': [7]}}, '/@a~1b/~0x/0'), 7)

    def test_unexpected_bundle_file_rejected(self):
        result = self.prepare()
        (self.root/'bundle/extra').write_text('extra')
        with self.assertRaises(ValueError): self.verify(result)

    def test_saved_inventory_inconsistency_rejected(self):
        result = self.prepare()
        d = self.root/'bundle'
        audit = json.loads((d/'audit.json').read_bytes())
        audit['bindings']['states']['head']['files'].pop('empty')
        (d/'audit.json').write_bytes(a.canonical(audit))
        manifest = json.loads((d/'manifest.json').read_bytes())
        manifest['files']['audit.json'] = a.digest((d/'audit.json').read_bytes())
        (d/'manifest.json').write_bytes(a.canonical(manifest))
        with self.assertRaises(ValueError): inputs.verify(d, a.digest((d/'manifest.json').read_bytes()))

if __name__ == '__main__': unittest.main()
