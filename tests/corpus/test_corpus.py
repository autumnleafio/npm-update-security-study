import base64
import hashlib
import importlib
import io
import json
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
c=importlib.import_module('npm_review_corpus')
a=importlib.import_module('download_npm_review_archives')
i=importlib.import_module('inspect_npm_review_archives')

class CorpusTests(unittest.TestCase):
 def metadata(self,versions):
  return {'name':'x','versions':{v:{'dist':{}} for v,t in versions},'time':dict(versions)}
 def test_pair_ignores_prerelease_future_and_higher_major_backport(self):
  d=self.metadata([('2.0.0','2026-01-01T00:00:00Z'),('2.0.1','2026-02-01T00:00:00Z'),('3.0.0','2026-03-01T00:00:00Z'),('2.0.2','2026-04-01T00:00:00Z'),('2.0.3-beta.1','2026-05-01T00:00:00Z'),('4.0.0','2026-12-01T00:00:00Z')])
  p=c.select_pair(d);self.assertEqual((p['base']['version'],p['head']['version']),('2.0.1','2.0.2'))
 def test_adjacent_base_outside_window_not_replaced(self):
  d=self.metadata([('1.0.0','2025-10-01T00:00:00Z'),('1.0.1','2026-01-01T00:00:00Z')])
  self.assertEqual(c.select_pair(d)['reason'],'adjacent_base_outside_window')
 def test_major_updates_are_not_excluded(self):
  d=self.metadata([('1.0.0','2026-01-01T00:00:00Z'),('2.0.0','2026-02-01T00:00:00Z')])
  self.assertEqual(c.select_pair(d)['base']['version'],'1.0.0')
  self.assertEqual(c.select_pair(d)['head']['version'],'2.0.0')
 def test_registry_origin_restrictions(self):
  for url in ['http://registry.npmjs.org/x','https://evil.invalid/x','https://registry.npmjs.org.evil.invalid/x','https://user@registry.npmjs.org/x','https://registry.npmjs.org:444/x']:
   with self.subTest(url=url),self.assertRaises(ValueError):c.check_registry_url(url)
 def test_sri_strongest_wins(self):
  data=b'content';weak=base64.b64encode(hashlib.sha1(data).digest()).decode();bad=base64.b64encode(bytes(64)).decode()
  with self.assertRaises(ValueError):a.verify_integrity(data,'sha1-'+weak+' sha512-'+bad,None)
  strong=base64.b64encode(hashlib.sha512(data).digest()).decode()
  self.assertEqual(a.verify_integrity(data,'sha512-'+strong,None),'sha512')
 def test_no_integrity_is_not_success(self):
  with self.assertRaises(ValueError):a.verify_integrity(b'x',None,None)
 def member(self,name,data=b'x',kind=tarfile.REGTYPE):
  m=tarfile.TarInfo(name);m.type=kind;m.size=len(data) if kind==tarfile.REGTYPE else 0
  return m,data
 def test_unsafe_archive_members_rejected(self):
  examples=[['package/../escape'],['/package/x'],['package/a','package/a'],['package/A','package/a'],['package/A/a','package/a/b'],['package/a','package/a/b'],['package/a','other/b']]
  for names in examples:
   with self.subTest(names=names),self.assertRaises(ValueError):i.members_checked([self.member(n)[0] for n in names])
 def test_links_rejected(self):
  for kind in [tarfile.SYMTYPE,tarfile.LNKTYPE,tarfile.FIFOTYPE]:
   with self.subTest(kind=kind),self.assertRaises(ValueError):i.members_checked([self.member('package/link',kind=kind)[0]])
 def test_archive_size_limits(self):
  m,_=self.member('package/huge');m.size=i.MAX_FILE_BYTES+1
  with self.assertRaises(ValueError):i.members_checked([m])
 def test_nonpackage_single_root_and_inert_permissions(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td);archive=root/'input.tgz';body=json.dumps({'name':'@types/node','version':'1.0.0'}).encode()
   with tarfile.open(archive,'w:gz') as tar:
    for m,b in [self.member('node/package.json',body),self.member('node/index.js',b'throw new Error("DO NOT EXECUTE");')]:
     m.mode=0o777;tar.addfile(m,io.BytesIO(b))
   result=i.inspect_one(archive,root/'out','@types/node','1.0.0',c.sha(archive.read_bytes()))
   self.assertEqual(result['archive_root'],'node')
   self.assertEqual((root/'out/index.js').stat().st_mode&0o111,0)
 def test_archive_tampering_rejected_before_writes(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td);(p/'x.tgz').write_bytes(b'bad')
   with self.assertRaises(ValueError):i.inspect_one(p/'x.tgz',p/'out','x','1.0.0','0'*64)
   self.assertFalse((p/'out').exists())
 def test_fixed_selection_hash(self):
  self.assertEqual(c.selection_key('x','1.0.0','1.0.1'),hashlib.sha256(b'npm-review-20261113|x|1.0.0|1.0.1').hexdigest())

if __name__=='__main__':unittest.main()
