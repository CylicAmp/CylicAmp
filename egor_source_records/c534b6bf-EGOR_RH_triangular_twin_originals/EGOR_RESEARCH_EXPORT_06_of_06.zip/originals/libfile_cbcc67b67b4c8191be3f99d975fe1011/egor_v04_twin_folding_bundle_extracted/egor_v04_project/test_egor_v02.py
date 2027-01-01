import json
import unittest
from pathlib import Path
from egor_v02 import build,record,verify

HERE=Path(__file__).resolve().parent
class TestUnifiedEgor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.f=json.loads((HERE/'egregore_audit.json').read_text())
        cls.e=json.loads((HERE/'egor_capacity_twin_audit.json').read_text())
        cls.u=record(build(cls.f,cls.e))
    def test_integrated(self):
        self.assertEqual(verify(self.u,self.f,self.e)['status'],'PASS')
        self.assertEqual(self.u['payload']['foundation_typed_edges'],1774)
        self.assertEqual(len(self.u['payload']['extension_typed_edges']),600)
    def test_bridge_edges_type(self):
        for edge in self.u['payload']['extension_typed_edges']:
            self.assertIn(edge['operation'],{'triangular_capacity','multiply_by_6_CHOSEN_BRIDGE','subtract_one','add_one','digital_root'})
    def test_mod5_sample_constraint(self):
        x=self.u['payload']['new_math']
        self.assertEqual(x['n_triangular_tested'],1000)
        self.assertEqual(x['n_twins_within_triangular_test'],50)
    def test_tampering(self):
        x=json.loads(json.dumps(self.u))
        x['payload']['new_math']['n_twins_within_triangular_test']=500
        with self.assertRaises(ValueError):verify(x,self.f,self.e)

if __name__=='__main__':unittest.main()
