import random
import unittest
from genesis_phase36_37digit_folding import (DEFAULT,analyze,dr,fold_rows,orbit,parse_digits,rotate,rotate_digit,run_checks)
from genesis_three_number_rotation import advance
from genesis_three_number_engine import sum_folds

class FoldingTests(unittest.TestCase):
    def test_examples_exact(self):
        self.assertEqual(fold_rows((1,3,6)), [[1,3,6],[4,6],[10]])
        self.assertEqual(fold_rows((2,2,2),'right'), [[2,2,2],[2,4],[6]])
    def test_left_right_same_total(self):
        self.assertEqual(fold_rows((1,2,3))[-1],fold_rows((1,2,3),'right')[-1])
    def test_length(self):
        self.assertEqual(len(fold_rows(parse_digits(DEFAULT))),37)
    def test_intermediate_invariant(self):
        ds=parse_digits(DEFAULT)
        self.assertTrue(all(sum(row)==sum(ds) for row in fold_rows(ds)))
    def test_digit_roots(self):
        self.assertEqual(dr(0),0)
        self.assertEqual(dr(10),1)
        self.assertEqual(dr(333),9)
    def test_rotate_nine(self):
        self.assertEqual(rotate((7,8,9)),(8,9,1))
        self.assertEqual(rotate((8,9,1)),(9,1,2))
        self.assertEqual(rotate((9,1,2)),(1,2,3))
    def test_rotate_zero_rejected(self):
        with self.assertRaises(ValueError): rotate((1,0,3))
    def test_root_sweep_37(self):
        ds=parse_digits(DEFAULT)
        self.assertEqual(sorted(x['digit_root'] for x in orbit(ds)),list(range(1,10)))
    def test_root_36_invariant(self):
        ds=parse_digits(DEFAULT)[:36]
        self.assertEqual(len(set(x['digit_root'] for x in orbit(ds))),1)
    def test_zeros_fold(self):
        ds=parse_digits('1'+'0'*36)
        self.assertEqual(fold_rows(ds)[-1],[1])
        self.assertEqual(analyze('1'+'0'*36)['rotation_status'],'undefined_contains_zero')
    def test_wrong_input_fails(self):
        for x in ['0'+'1'*36,'123','x'*37,'1'*38]:
            with self.subTest(x=x):
                with self.assertRaises(ValueError): parse_digits(x)
    def test_all_prior_three_digit_rotations(self):
        from itertools import product
        for triple in product(range(1,10), repeat=3):
            self.assertEqual(rotate(triple), advance(triple, mode='positive9'))
    def test_all_prior_three_digit_fold_sums(self):
        from itertools import product
        for triple in product(range(1,10), repeat=3):
            self.assertEqual(fold_rows(triple)[-1][0], sum_folds(triple)['complete_total'])
    def test_37_root_is_fixed_rule(self):
        for first in (1,5,9):
            digits = tuple([first]*37)
            expected = dr(sum(digits))
            for step in range(9):
                self.assertEqual(dr(sum(rotate(digits, step))), 1+(expected-1+step)%9)
    def test_randomized(self):
        self.assertEqual(run_checks(samples=75)['all_tests'],'PASS')

if __name__=='__main__':unittest.main()
