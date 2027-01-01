import json, tempfile, unittest
from pathlib import Path
from itertools import permutations
import egor_equilibrium_orbit as mod
import egor_v05

ROOT=Path(__file__).parent
class TestEquilibriumOrbit(unittest.TestCase):
    def test_user_orbit_exact(self):
        self.assertEqual(mod.cyclic_orbit((1,2,3)),[(1,2,3),(3,1,2),(2,3,1)])
    def test_user_vectors_exact(self):
        self.assertEqual([mod.inward_transfer(x)[0] for x in mod.cyclic_orbit((1,2,3))],
                         [(1,0,-1),(-1,1,0),(0,-1,1)])
    def test_balanced_core(self):
        for p in range(1,200):
            for x in permutations((p,p+1,p+2)):
                v,out=mod.inward_transfer(x)
                self.assertEqual(out,(p+1,)*3)
                self.assertEqual(sum(v),0)
                self.assertEqual(mod.square_distance(x,out),2)
    def test_cyclic_orbit_sums(self):
        for m in range(2,500):
            states=mod.cyclic_orbit((m-1,m,m+1))
            vectors=[mod.inward_transfer(s)[0] for s in states]
            self.assertEqual(tuple(map(sum,zip(*vectors))),(0,0,0))
            self.assertEqual(mod.average_orbit(states[0]),((3*m,)*3,3))
    def test_mutual_angles(self):
        x=mod.cyclic_orbit((1,2,3))
        vectors=[mod.inward_transfer(y)[0] for y in x]
        for i in range(3):
            self.assertEqual(mod.dot(vectors[i],vectors[i]),2)
            for j in range(i+1,3):self.assertEqual(mod.dot(vectors[i],vectors[j]),-1)
    def test_second_orbit(self):
        r=mod.record(1,3,5)
        self.assertEqual(r['reflected_orbit'],[[5,4,3],[3,5,4],[4,3,5]])
        self.assertEqual(r['sum_digital_root'],3)
    def test_row81(self):
        r=mod.record(81,2969,2971)
        self.assertEqual(r['core'],[2970]*3)
        self.assertEqual(r['cyclic_orbit'],[[2969,2970,2971],[2971,2969,2970],[2970,2971,2969]])
        self.assertEqual(r['sum_before'],8910)
        self.assertEqual(r['sum_digital_root'],9)
    def test_all_99_pairs(self):
        aud=mod.audit()
        self.assertEqual(aud['pair_count'],99)
        self.assertEqual(aud['total_new_typed_edges'],1188)
        self.assertEqual(aud['sum_root_counts'],{'3':1,'9':98})
        self.assertEqual(len(mod.graph_edges(aud)),1188)
    def test_cross_module_digit_advance_distinct(self):
        from genesis_three_number_rotation import advance
        self.assertEqual(advance((1,2,3),mode='positive9'),(2,3,4))
        self.assertEqual(mod.rotate_positions((1,2,3)),(3,1,2))
        self.assertEqual(advance((7,8,9),mode='positive9'),(8,9,1))
        self.assertEqual(mod.rotate_positions((7,8,9)),(9,7,8))
    def test_wrap_not_commuting(self):
        from genesis_three_number_rotation import advance
        self.assertEqual(advance((8,8,8),mode='positive9'),(9,9,9))
        self.assertEqual(advance((7,8,9),mode='positive9'),(8,9,1))
        self.assertEqual(sum((8,9,1)),18)
        self.assertNotEqual((9,9,9),(6,6,6))
    def test_reject_non_unit_progression(self):
        for x in [(1,3,5),(1,1,2),(0,2,4)]:
            with self.assertRaises(ValueError):mod.inward_transfer(x)
    def test_reflected_hexagon_all_permutations(self):
        r=mod.record(1,3,5)
        got={tuple(x) for x in r['cyclic_orbit']+r['reflected_orbit']}
        self.assertEqual(got,set(permutations((3,4,5))))
    def test_composites_balance_too(self):
        r=mod.record(999,23,25)
        self.assertEqual(r['core'],[24,24,24])
        self.assertEqual(r['prime_status'],'NOT_EVALUATED_BY_FOLD_OPERATOR')
        self.assertEqual(mod.inward_transfer((23,24,25)),((1,0,-1),(24,24,24)))

    def test_tamper_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'a.json';mod.save(mod.DEFAULT_SOURCE,dest)
            self.assertEqual(mod.verify(mod.DEFAULT_SOURCE,dest)['status'],'PASS')
            obj=json.loads(dest.read_text());obj['payload']['records'][80]['middle']=1
            dest.write_text(json.dumps(obj))
            with self.assertRaises(AssertionError):mod.verify(mod.DEFAULT_SOURCE,dest)
    def test_full_coordinator_verify(self):
        res=egor_v05.verify(ROOT)
        self.assertEqual(res['status'],'PASS')
        self.assertEqual(res['new_edges'],1188)
    def test_full_coordinator_tamper(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/'merged.json';egor_v05.save(ROOT,p)
            data=json.loads(p.read_text());data['payload']['new_links_count']=0
            p.write_text(json.dumps(data))
            with self.assertRaises(AssertionError):egor_v05.verify(ROOT,p)

if __name__=='__main__':unittest.main()
