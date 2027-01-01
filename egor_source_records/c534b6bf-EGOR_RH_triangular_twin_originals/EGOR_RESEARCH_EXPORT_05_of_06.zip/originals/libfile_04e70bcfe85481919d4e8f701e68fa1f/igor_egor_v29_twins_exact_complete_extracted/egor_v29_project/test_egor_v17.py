import json,unittest
from pathlib import Path
import igor_fibonacci_geometry_v17 as F

class ReleaseTests(unittest.TestCase):
 def setUp(self):
  self.root=Path(__file__).parent
  self.audit=json.loads((self.root/'igor_fibonacci_v17_audit.json').read_text())
 def test_audit(self):self.assertEqual(self.audit['status'],'PASS')
 def test_source_exists_in_audit(self):self.assertEqual(len(self.audit['source']['sha256']),64)
 def test_hypotheses(self):
  grades=[h['grade'] for h in self.audit['hypotheses']]
  self.assertEqual(grades.count('REJECTED'),2)
  self.assertEqual(grades.count('UNDETERMINED_FROM_VIDEO'),1)
 def test_recompute_without_video(self):
  d,_=F.build_report(self.audit['n_tested'])
  saved=dict(self.audit)
  saved['source']=dict(self.audit['source'])
  for k in ('sha256','bytes','video_file'):saved['source'].pop(k,None)
  self.assertEqual(saved,d)

if __name__=='__main__':unittest.main()
