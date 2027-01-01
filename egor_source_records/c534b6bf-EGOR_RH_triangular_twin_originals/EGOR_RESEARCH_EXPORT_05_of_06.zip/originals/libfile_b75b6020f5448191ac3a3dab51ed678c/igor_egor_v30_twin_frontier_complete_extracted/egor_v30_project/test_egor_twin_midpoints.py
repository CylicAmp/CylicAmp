import copy, csv, json, tempfile, unittest
from pathlib import Path
from egor_twin_midpoints import (audit, read_user_csv, prime, first_twins, wheel, local_k,
                                  digital_root, save, verify)

ROOT=Path(__file__).parent
ROWS=read_user_csv(ROOT/'twin_midpoints_user_99.csv')

class TestEgorTwinMidpoints(unittest.TestCase):
    def test_first99_exact(self):
        self.assertEqual(len(ROWS),99)
        self.assertEqual(first_twins(99),[(a,d) for _,a,_,d in ROWS])
    def test_first_last(self):
        self.assertEqual(ROWS[0],(1,3,4,5))
        self.assertEqual(ROWS[-1],(99,3767,3768,3769))
    def test_midpoint_theorem(self):
        for i,p,m,q in ROWS[1:]:
            self.assertEqual(m%6,0)
            self.assertEqual((q-p,m//3%2), (2,0))
            self.assertEqual((p*q)%36,35)
    def test_odd_special(self):
        self.assertEqual(ROWS[0][2]%3,1)
        self.assertEqual(ROWS[0][2]%6,4)
    def test_product_root_8_and_sum(self):
        for _,p,m,q in ROWS[1:]:
            self.assertEqual(digital_root(p*q),8)
            self.assertEqual(p+q,2*m)
        # Residue fingerprint is a necessary condition only: 23*25 also has DR=8.
        self.assertEqual(digital_root(23*25),8)
    def test_composites_survive_6k(self):
        self.assertFalse(prime(25))
        self.assertTrue(prime(23))
        self.assertEqual((6*4-1,6*4+1),(23,25))
    def test_local_sieve_forbidden(self):
        for q in (5,7,11,13,17,19):
            local=local_k(q)
            self.assertEqual(len(local['forbidden_k_residues']),2)
            self.assertEqual(len(local['allowed_k_residues']),q-2)
            for k in range(1,300):
                survives=(6*k-1)%q != 0 and (6*k+1)%q != 0
                self.assertEqual(survives,(k%q not in local['forbidden_k_residues']))
    def test_wheels(self):
        self.assertEqual([wheel(tuple((5,7,11,13)[:i]))['allowed_residues_count']
                          for i in (1,2,3,4)], [3,15,135,1485])
    def test_results_first99(self):
        report=audit(ROWS)
        self.assertEqual(report['counts']['ordinary_centers_divisible_by_6'],98)
        self.assertEqual(report['counts']['adjacent_twin_midpoint_gaps_of_6'],10)
        self.assertEqual(report['counts']['k_mod_5'], {'0':32,'1':1,'2':35,'3':30,'4':0})
    def test_adjacency(self):
        report=audit(ROWS)
        for event in report['consecutive_gap_6_events']:
            self.assertEqual(len(event['quadruplet']),4)
            self.assertTrue(all(prime(x) for x in event['quadruplet']))
            self.assertTrue(event['first_k_mod_5']==2 or event['quadruplet'][0]==5)
    def test_root_class(self):
        roots={0:(9,8,1),1:(6,5,7),2:(3,2,4)}
        for k in range(1,1001):
            a,b,c=roots[k%3]
            self.assertEqual((digital_root(6*k),digital_root(6*k-1),digital_root(6*k+1)),(a,b,c))
    def test_user_mutation_rejected(self):
        bad=ROWS.copy();bad[20]=(21,347,349,351)
        with self.assertRaises(AssertionError): audit(bad)
    def test_tampered_recomputed_payload_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'sample.json';save(audit(ROWS),path)
            self.assertEqual(verify(path,ROOT/'twin_midpoints_user_99.csv')['status'],'PASS')
            report=json.loads(path.read_text())
            report['payload']['records'][1]['groups_of_3']=999
            path.write_text(json.dumps(report))
            with self.assertRaises(AssertionError):verify(path,ROOT/'twin_midpoints_user_99.csv')

if __name__=='__main__': unittest.main()
