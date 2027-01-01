import json
import tempfile
import unittest
from pathlib import Path
import egor_v09 as m
import egor_alternating37 as a

class TestIntegratedV09(unittest.TestCase):
    def test_edge_count(self):
        edges=m.new_edges(a.report())
        self.assertEqual(len(edges),327)
        self.assertEqual(sum(e['operator']=='FLIP_DIGITS_1_2' for e in edges),37)
        self.assertEqual(sum(e['operator'].startswith('FOLD_ADJACENT_') for e in edges),144)
    def test_earlier_project(self):
        self.assertEqual(m.egor_v08.verify()['status'],'PASS')
    def test_combined(self):
        self.assertEqual(m.verify()['combined_typed_links'],11121)
    def test_tampering(self):
        data=json.loads((m.ROOT/'egor_unified_v09_audit.json').read_text())
        data['payload']['combined_edge_records']+=1
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'tampered.json'
            path.write_text(json.dumps(data))
            with self.assertRaises(AssertionError):m.verify(path=path)

if __name__=='__main__':unittest.main()
