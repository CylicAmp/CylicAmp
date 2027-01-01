import copy,json,tempfile,unittest
from pathlib import Path
import egor_v04
ROOT=Path(__file__).parent
class TestEgorV04(unittest.TestCase):
    def test_upstream(self):
        a=egor_v04.build(ROOT)
        self.assertEqual(a['upstream_v03']['status'],'PASS')
    def test_new_edges(self):
        a=egor_v04.build(ROOT)
        self.assertEqual(a['new_edge_count'],693)
        self.assertEqual(a['fold_records'],99)
    def test_mutation_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'unified.json';egor_v04.save(ROOT,path)
            self.assertEqual(egor_v04.verify(ROOT,path)['status'],'PASS')
            data=json.loads(path.read_text());data['payload']['new_edge_count']=9999
            path.write_text(json.dumps(data))
            with self.assertRaises(AssertionError):egor_v04.verify(ROOT,path)
if __name__=='__main__':unittest.main()
