"""Independent checks of Igor v0.21 position/value-rotation group."""
import itertools
import unittest
from collections import Counter
from igor_commuting_orbits_v21 import (position_rotate,value_rotate,combined_orbit,
  orbit_count_burnside,orbit_count_divisors,enumerate_orbits,word_integer,
  build_audit,digital_root,full_permutation_orbit,enumerate_full_permutation_orbits)

class CommutingOrbitTests(unittest.TestCase):
    def test_rotation_conventions(self):
        self.assertEqual(position_rotate((1,2,3)),(2,3,1))
        self.assertEqual(position_rotate((1,2,3),-1),(3,1,2))
        self.assertEqual(value_rotate((7,8,9)),(8,9,1))
        self.assertEqual(value_rotate((8,9,1)),(9,1,2))
        with self.assertRaises(ValueError):value_rotate((0,0,0))
    def test_commutation_all_triples(self):
        for t in itertools.product(range(1,10),repeat=3):
            self.assertEqual(position_rotate(value_rotate(t)),value_rotate(position_rotate(t)))
            self.assertEqual(position_rotate(t,3),t)
            self.assertEqual(value_rotate(t,9),t)
    def test_full_triple_partition(self):
        orbits=enumerate_orbits(3)
        self.assertEqual(len(orbits),29)
        self.assertEqual(Counter(map(lambda x:len(x[1]),orbits)),{9:3,27:26})
        all_states=set().union(*(orbit for _,orbit in orbits))
        self.assertEqual(len(all_states),729)
    def test_categories(self):
        hist=Counter((len(set(rep)),len(o)) for rep,o in enumerate_orbits(3))
        self.assertEqual(hist,{(1,9):1,(2,27):8,(3,9):2,(3,27):18})
    def test_reflections_and_all_permutations(self):
        complete=enumerate_full_permutation_orbits()
        self.assertEqual(len(complete),19)
        self.assertEqual(Counter(len(o) for _,o in complete), {9:1,18:1,27:8,54:9})
        self.assertEqual(len(full_permutation_orbit((1,2,3))),54)
        self.assertIn((3,2,1),full_permutation_orbit((1,2,3)))
        self.assertEqual(len(full_permutation_orbit((1,4,7))),18)
        for _,o in complete:
            self.assertEqual(sum(map(word_integer,o)),555*len(o))
    def test_exceptional_147_and_174(self):
        self.assertEqual(len(combined_orbit((1,4,7))),9)
        self.assertEqual(len(combined_orbit((1,7,4))),9)
        self.assertEqual(len(combined_orbit((1,2,3))),27)
        self.assertEqual(len(combined_orbit((1,1,1))),9)
    def test_every_triple_orbit_average(self):
        for rep,o in enumerate_orbits(3):
            self.assertEqual(sum(word_integer(w) for w in o),555*len(o))
    def test_burnside_formula_to_15(self):
        expected={1:1,2:5,3:29,4:185,5:1313,6:9865,
                  7:75921,8:597965,9:4783029}
        for n in range(1,16):
            b=orbit_count_burnside(n)
            self.assertEqual(b,orbit_count_divisors(n))
            if n in expected: self.assertEqual(b,expected[n])
    def test_enumeration_matches_formula(self):
        for n in range(1,6):
            self.assertEqual(len(enumerate_orbits(n)),orbit_count_divisors(n))
    def test_average_general_length(self):
        for n in range(1,6):
            target=5*sum(10**i for i in range(n))
            for _,orbit in enumerate_orbits(n):
                self.assertEqual(sum(map(word_integer,orbit)),target*len(orbit))
    def test_example_roots_and_grouping(self):
        self.assertEqual(digital_root(23+23+23+111),9)
        self.assertEqual(digital_root(232323111),9)
        self.assertEqual(digital_root(2+13),6)
    def test_audit_determinism(self):
        self.assertEqual(build_audit(5,3),build_audit(5,3))
    def test_empty_invalid(self):
        with self.assertRaises(ValueError):combined_orbit(())
        with self.assertRaises(ValueError):enumerate_orbits(6)
        with self.assertRaises(ValueError):orbit_count_divisors(0)

if __name__=='__main__':unittest.main()
