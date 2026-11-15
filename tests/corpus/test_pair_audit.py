import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location('pair_audit', Path(__file__).resolve().parents[2] / 'scripts/audit_npm_review_pairs.py')
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)


class PairAuditTests(unittest.TestCase):
    def test_preserves_added_removed_binary_and_unchanged(self):
        files = audit.compare_files({'old.js': b'a', 'same': b'z', 'binary': b'\xff'},
                                    {'new.js': b'b', 'same': b'z', 'binary': b'\x00'})
        rows = {r['path']: r for r in files}
        self.assertEqual(rows['old.js']['change'], 'removed')
        self.assertIsNone(rows['old.js']['head'])
        self.assertEqual(rows['new.js']['change'], 'added')
        self.assertEqual(rows['same']['change'], 'unchanged')
        self.assertEqual(rows['binary']['base']['text_status'], 'non_utf8')
        self.assertEqual(rows['binary']['head']['text_status'], 'contains_nul')
        self.assertEqual(audit.summarize(files)['states']['head']['utf8_text_bytes'], 2)

    def test_rejects_unsafe_paths_and_hash_changes(self):
        for path in ('../x', '/x', 'a//b', 'a/./b', 'a\\b', 'a:b'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                audit.safe_relative(path)
        with self.assertRaises(ValueError):
            audit.verified(b'new', {'sha256': audit.digest(b'old'), 'bytes': 3})

    def test_overlap_requires_distinct_packages_and_changed_code(self):
        data = b'x' * 100
        pairs = []
        for package in ('a', 'b'):
            files = audit.compare_files({'unchanged.js': data},
                                        {'unchanged.js': data, 'new.js': data, 'README.md': data})
            pairs.append(audit.pair_record('raid2025_known_update', package, {}, files, True))
        leads = audit.exact_overlap_leads(pairs)
        self.assertEqual(len(leads), 1)
        self.assertEqual(len(leads[0]['occurrences']), 2)
        self.assertEqual(leads[0]['campaign_inference'], 'not_established')
        self.assertEqual(audit.exact_overlap_leads(pairs[:1]), [])

    def test_disk_audit_rejects_additions_symlinks_and_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            directory = root / 'source'
            directory.mkdir()
            source = directory / 'index.js'
            source.write_bytes(b'original')
            inventory = root / 'inventory.json'
            inventory.write_text(json.dumps({'files': {'index.js': {
                'sha256': audit.digest(b'original'), 'bytes': 8}}}))
            record = {'inventory_path': 'inventory.json', 'extracted_path': 'source',
                      'inventory_sha256': audit.digest(inventory.read_bytes())}
            self.assertEqual(audit.read_disk_state(root, record)['index.js'], b'original')
            source.write_bytes(b'tampered')
            with self.assertRaises(ValueError):
                audit.read_disk_state(root, record)
            source.write_bytes(b'original')
            extra = directory / 'extra'
            extra.write_bytes(b'not inventoried')
            with self.assertRaises(ValueError):
                audit.read_disk_state(root, record)
            extra.unlink()
            extra.symlink_to(source)
            with self.assertRaises(ValueError):
                audit.read_disk_state(root, record)


if __name__ == '__main__':
    unittest.main()
