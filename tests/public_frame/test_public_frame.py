import copy,json
from pathlib import Path
import sys,tempfile,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
import npm_review_public_frame as p

class FrameTests(unittest.TestCase):
 def row(self,name='example',id='MAL-2025-1',**extra):
  return dict(package=name,report_id=id,path='osv/'+id+'.json',report_sha256='a'*64,published='2025-01-01T00:00:00Z',ranges=[],versions=['1.2.3'],aliases=[],withdrawn=None,**extra)
 def test_version_list_retained_without_boundary(self):
  self.assertEqual(p.classify(self.row(),'2024-01-01','2025-12-31'),'explicit_versions_only')
 def test_zero_boundary_does_not_imply_update(self):
  r=self.row();r.update(ranges=[dict(events=[dict(introduced='0')])],versions=[])
  self.assertEqual(p.classify(r,'2024-01-01','2025-12-31'),'version_resolution_needed')
 def test_nonzero_boundary_is_lead_not_predecessor(self):
  r=self.row();r.update(ranges=[dict(events=[dict(introduced='1.0.0'),dict(fixed='2.0.0')])],versions=[])
  self.assertEqual(p.classify(r,'2024-01-01','2025-12-31'),'explicit_nonzero_boundary')
  self.assertEqual(p.version_hints(r),['1.0.0'])
 def test_utc_window_boundaries(self):
  r=self.row();r['published']='2026-01-01T01:00:00+02:00'
  self.assertEqual(p.classify(r,'2024-01-01','2025-12-31'),'explicit_versions_only')
  r['published']='2024-01-01T00:00:00+01:00'
  self.assertEqual(p.classify(r,'2024-01-01','2025-12-31'),'outside_report_date_window')
 def test_withdrawn_accounted(self):
  r=self.row();r['withdrawn']='2026-01-01T00:00:00Z'
  self.assertEqual(p.classify(r,'2024-01-01','2025-12-31'),'withdrawn_in_window')
 def test_invalid_date_not_silent_inclusion(self):
  for d in (None,'bad','2025-01-01','2025-02-30T00:00:00Z'):
   r=self.row();r['published']=d
   self.assertEqual(p.classify(r,'2024-01-01','2025-12-31'),'missing_or_invalid_report_date')
 def test_scoped_archive_path_and_missing_catalogue(self):
  self.assertEqual(p.package_from_directory('@a@b'),'@a/b')
  with self.assertRaises(ValueError):p.catalogue_map(dict(content=json.dumps(dict(truncated=True,tree=[]))))
 def setup_files(self,root,rows):
  paths=[root/n for n in ('index.jsonl','queue.json','catalogue.json')]
  paths[0].write_text(''.join(json.dumps(r)+'\n' for r in rows))
  paths[1].write_text(json.dumps(dict(cases=[dict(package='example',candidate_id='known:example',head_version='1.2.3')])) )
  paths[2].write_text(json.dumps(dict(content=json.dumps(dict(truncated=False,tree=[dict(type='blob',path='example/1.2.3/archive.zip',sha='b'*40,size=2)])))))
  return paths
 def run_frame(self,root,paths):
  return p.build(paths[0],p.digest(paths[0]),paths[1],p.digest(paths[1]),paths[2],p.digest(paths[2]),root/'out')
 def test_complete_accounting_and_no_promotion(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);rows=[self.row(),self.row(id='MAL-2025-2')];rows[1]['aliases']=['MAL-2025-1']
   rows.append(self.row(id='MAL-2023-1'));rows[-1]['published']='2023-01-01T00:00:00Z'
   paths=self.setup_files(root,rows);before=paths[1].read_bytes();r=self.run_frame(root,paths)
   self.assertEqual(r['source_rows'],3);self.assertEqual(sum(r['screens'].values()),3)
   self.assertEqual(r['versioned_report_leads'],2);self.assertEqual(r['shared_identifier_links'],1)
   self.assertEqual(r['reports_with_literal_version_archive_matches'],2)
   self.assertEqual(r['selected'],0);self.assertIsNone(r['independent_harmful_groups'])
   self.assertEqual(paths[1].read_bytes(),before)
 def test_archive_range_not_invented(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);r=self.row();r.update(versions=[],ranges=[dict(events=[dict(introduced='1.0.0'),dict(fixed='2.0.0')])])
   result=self.run_frame(root,self.setup_files(root,[r]))
   self.assertEqual(result['reports_with_vendor_package_copies'],1)
   self.assertEqual(result['reports_with_literal_version_archive_matches'],0)
 def test_identity_mismatch_before_output(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);paths=self.setup_files(root,[self.row()])
   with self.assertRaises(ValueError):p.build(paths[0],'0'*64,paths[1],p.digest(paths[1]),paths[2],p.digest(paths[2]),root/'out')
   self.assertFalse((root/'out').exists())
 def test_existing_output_never_replaced(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);paths=self.setup_files(root,[self.row()]);self.run_frame(root,paths)
   with self.assertRaises(FileExistsError):self.run_frame(root,paths)
 def test_duplicate_source_row_rejected(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);paths=self.setup_files(root,[self.row(),self.row()])
   with self.assertRaises(ValueError):self.run_frame(root,paths)

if __name__=='__main__':unittest.main()
