import tempfile
import unittest
from pathlib import Path

from export_npm_pr_checkpoint import build, inspect_file
from verify_npm_pr_checkpoint import checked_path


class CheckpointGuards(unittest.TestCase):
    def test_hidden_source_is_preserved(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / '.hidden.py'
            p.write_bytes(b'# unchanged source\n')
            self.assertEqual(inspect_file(p), p.read_bytes())

    def test_private_env_and_token_are_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / '.env'
            p.write_text('EXAMPLE=placeholder')
            with self.assertRaises(ValueError):
                inspect_file(p)
            p = Path(d) / 'record.json'
            p.write_text('ghp_' + 'a' * 36)
            with self.assertRaises(ValueError):
                inspect_file(p)

    def test_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'source'; p.write_text('source')
            link = Path(d) / 'link'; link.symlink_to(p)
            with self.assertRaises(ValueError):
                inspect_file(link)

    def test_manifest_path_escape_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            for path in ['../outside', '/tmp/outside', 'data/../../outside']:
                with self.assertRaises(ValueError):
                    checked_path(Path(d), path)

    def test_existing_archive_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'checkpoint.zip'; p.write_bytes(b'preserve')
            with self.assertRaises(ValueError):
                build(Path(d), p)
            self.assertEqual(p.read_bytes(), b'preserve')


if __name__ == '__main__':
    unittest.main()
