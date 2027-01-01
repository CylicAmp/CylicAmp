import json
import tempfile
import unittest
from pathlib import Path
import egor_v10
import egor_orbit_matrix_v10 as m

class TestIntegratedV10(unittest.TestCase):
    def test_edge_count(self):self.assertEqual(len(egor_v10.new_edges(m.make_audit())),64)
    def test_37_links(self):
        self.assertEqual(sum(e['operator']=='ADD_COMPLEMENT_ALTERNATING_WORDS' for e in egor_v10.new_edges(m.make_audit())),37)
    def test_previous_audit_preserved(self):
        self.assertEqual(egor_v10.egor_v09.verify()['combined_typed_links'],11121)
    def test_combined(self):
        self.assertEqual(egor_v10.verify()['total_edges'],11185)
    def test_tamper(self):
        obj=json.loads((egor_v10.ROOT/'egor_unified_v10_audit.json').read_text())
        obj['payload']['combined_edge_records']+=1
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'corrupt.json';p.write_text(json.dumps(obj))
            with self.assertRaises(AssertionError):egor_v10.verify(p)

if __name__=='__main__':unittest.main()
