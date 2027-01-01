import json
import tempfile
import unittest
from pathlib import Path
import egor_v07
import egor_fold_mixing as fm

class TestEgorV07(unittest.TestCase):
    def test_edges_by_operator(self):
        edges=egor_v07.new_edges(fm.main_orbit_records())
        self.assertEqual(len(edges),216)
        self.assertEqual(sum(e['operator'].startswith('FOLD_') and e['operator']!='FOLD_SIX_TO_THREE' for e in edges),72)
        self.assertEqual(sum(e['operator']=='DECIMAL_WEIGHTED_MIX' for e in edges),36)
        self.assertEqual(sum(e['operator']=='DIGITAL_ROOT_REDUCE' for e in edges),36)
        self.assertEqual(sum(e['operator']=='FOLD_SIX_TO_THREE' for e in edges),36)
        self.assertEqual(sum(e['operator']=='EQUILIBRIUM_CHECK' for e in edges),16)
        self.assertEqual(sum(e['operator']=='INTERNAL_TRANSFER_TO_EQUILIBRIUM' for e in edges),20)
    def test_fold_audit_verify(self):
        self.assertEqual(fm.verify_audit(fm.ROOT/'egor_fold_mixing_v07_audit.json')['status'],'PASS')
    def test_tamper_rejected(self):
        source=json.loads((fm.ROOT/'egor_fold_mixing_v07_audit.json').read_text())
        source['payload']['examples'][0]['combined_weighted_value']=45
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'tampered.json'
            p.write_text(json.dumps(source))
            with self.assertRaises(AssertionError):fm.verify_audit(p)
    def test_upstream_verify(self):
        self.assertEqual(egor_v07.egor_v06.verify()['status'],'PASS')
    def test_integrated_verify(self):
        self.assertEqual(egor_v07.verify()['status'],'PASS')

if __name__=='__main__':unittest.main()
