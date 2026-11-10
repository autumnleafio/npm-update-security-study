"""Check selected collection and cohort compatibility without target execution."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import npm_pr_study as study
spec=importlib.util.spec_from_file_location('pr_collection',ROOT/'scripts/collect-npm-pr.py')
collection=importlib.util.module_from_spec(spec);spec.loader.exec_module(collection)


class CollectionTest(unittest.TestCase):
    def test_only_required_snapshots_are_selected_and_unknowns_rejected(self):
        snapshots={'schema':'npm-snapshots-v2','cases':[{'case':x} for x in ('unused','head','base')]}
        plan={'prs':[{'base_case':'base','head_case':'head'}]}
        self.assertEqual([c['case'] for c in collection.selected_snapshots(plan,snapshots)],['base','head'])
        with self.assertRaisesRegex(ValueError,'Unknown'):
            collection.selected_snapshots({'prs':[{'base_case':'missing','head_case':'head'}]},snapshots)
        snapshots['cases'].append({'case':'base'})
        with self.assertRaisesRegex(ValueError,'Duplicate'):
            collection.selected_snapshots(plan,snapshots)

    def test_v1_protocol_cannot_resume_with_current_runner(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary)
            raw=json.dumps({'schema':'npm-pr-study-v1'}).encode()
            (root/'protocol.json').write_bytes(raw)
            (root/'protocol.sha256').write_text(study.digest(raw))
            with patch('urllib.request.urlopen') as http,self.assertRaisesRegex(ValueError,'protocol changed'):
                study.verify_frozen(root)
            http.assert_not_called()

    def test_manifest_selects_exact_retained_package_inventory(self):
        plan=study.manifest(ROOT/'studies/npm-pr-v4.json')
        snapshots=json.loads((ROOT/plan['source_manifest']).read_text())
        selected=collection.selected_snapshots(plan,snapshots)
        wanted={c[k] for c in selected for k in ('package_directory','adapter_directory')}
        actual={'npm/packages/'+p.name for p in Path('/fixtures/npm/packages').iterdir() if p.is_dir()}
        self.assertEqual(wanted,actual)
        self.assertEqual(len(actual),24)
        self.assertEqual(len(selected),18)
