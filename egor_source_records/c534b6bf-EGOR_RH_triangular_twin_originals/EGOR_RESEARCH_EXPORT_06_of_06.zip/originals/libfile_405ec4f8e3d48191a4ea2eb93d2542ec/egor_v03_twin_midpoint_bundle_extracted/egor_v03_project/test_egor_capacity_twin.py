import unittest
from fractions import Fraction
from egor_capacity_twin import (
    triangular,fill_cups,relative_growth,dr,wheel_starts,wheel_local_count,
    twin_root_class,independent_is_prime,prime_sieve,pair_candidates_at_triangular_indices,
    twin_audit,save_audit,verify_audit)
from pathlib import Path
from tempfile import TemporaryDirectory

class TestEgorCapacity(unittest.TestCase):
    def test_triangular_first_1000(self):
        acc=0
        for i in range(1,1001):
            acc+=i
            self.assertEqual(triangular(i),acc)
    def test_bad_input(self):
        for n in (-1,False,1.4):
            with self.assertRaises(ValueError):triangular(n)
    def test_cascade_exhaustive(self):
        for n in range(1,18):
            for volume in range(0,triangular(n)+20):
                got=fill_cups(volume,n)
                self.assertEqual(got['stored']+got['outlet_overflow'],volume)
                self.assertEqual(got['stored'],min(volume,triangular(n)))
                self.assertEqual(got['cup_volumes'],[min(i,max(0,volume-triangular(i-1))) for i in range(1,n+1)])
    def test_cascade_edge(self):
        self.assertEqual(fill_cups(11,4)['cup_volumes'],[1,2,3,4])
        self.assertEqual(fill_cups(11,4)['outlet_overflow'],1)
    def test_percentage(self):
        r=relative_growth(2)
        self.assertEqual(r['sum_as_fraction'],'5/6')
        self.assertEqual(Fraction(1,2)+Fraction(1,3),Fraction(5,6))
        for n in range(1,100):
            self.assertEqual(Fraction(1,n)+Fraction(1,n+1),Fraction(2*n+1,n*(n+1)))

class TestEgorTwin(unittest.TestCase):
    def test_wheel_30(self):
        self.assertEqual(wheel_starts(30),[11,17,29])
        self.assertEqual(wheel_local_count([2,3,5]),3)
    def test_wheel_210(self):
        self.assertEqual(len(wheel_starts(210)),15)
        self.assertEqual(wheel_local_count([2,3,5,7]),15)
    def test_wheel_crt(self):
        for w in (6,30,210):
            for r in wheel_starts(w):
                self.assertEqual(gcd_(r,w)*gcd_(r+2,w),1)
    def test_root_classes(self):
        expected=[(5,7),(2,4),(8,1)]
        for k in range(1,1000):
            self.assertEqual(twin_root_class(k),expected[(k-1)%3])
    def test_pair_examples(self):
        p=pair_candidates_at_triangular_indices(10)
        self.assertEqual([(r['left'],r['right'],r['both_prime']) for r in p[:5]],
                         [(5,7,True),(17,19,True),(35,37,False),(59,61,True),(89,91,False)])
    def test_triangular_obstruction_mod5(self):
        for r in pair_candidates_at_triangular_indices(500):
            if r['n']%5 in (1,3) and r['n']!=1:
                self.assertFalse(r['both_prime'])
                self.assertFalse(r['sieve_mod_5_survives'])
    def test_prime_sieve_versus_trial(self):
        arr=prime_sieve(10000)
        for n in range(10001):self.assertEqual(bool(arr[n]),independent_is_prime(n),n)
    def test_audit_and_tamper(self):
        payload=twin_audit(1000,30)
        self.assertEqual(payload['twin_primes']['finite_twin_pairs_count_including_3_5_and_5_7'],35)
        with TemporaryDirectory() as d:
            path=Path(d)/'audit.json'; record=save_audit(payload,path)
            self.assertEqual(verify_audit(record)['status'],'PASS')
            record['payload']['twin_primes']['mod30_lower_residues']=[1]
            with self.assertRaises(ValueError):verify_audit(record)

def gcd_(a,b):
    from math import gcd
    return gcd(a,b)

if __name__=='__main__':unittest.main()
