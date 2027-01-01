import tempfile
import json
import unittest
from pathlib import Path
import egor_v08
import egor_digit_pairs as digits

class TestIntegratedV08(unittest.TestCase):
    def test_edge_count(self):
        edges=egor_v08.new_edges(digits.all_states())
        self.assertEqual(len(edges),81*34)
        self.assertEqual(sum(e['operator']=='PERCENT_OF' for e in edges),81*8)
        self.assertEqual(sum(e['operator']=='RATIONAL_DIVISION' for e in edges),81*14)
    def test_upstream(self):
        self.assertEqual(egor_v08.egor_v07.verify()['status'],'PASS')
    def test_integrated(self):
        self.assertEqual(egor_v08.verify()['status'],'PASS')
    def test_wrong_digest(self):
        obj=json.loads((egor_v08.ROOT/'egor_unified_v08_audit.json').read_text())
        obj['payload']['combined_edge_records']=0
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'tamper.json';p.write_text(json.dumps(obj))
            with self.assertRaises(AssertionError):egor_v08.verify(path=p)

if __name__=='__main__':unittest.main()
