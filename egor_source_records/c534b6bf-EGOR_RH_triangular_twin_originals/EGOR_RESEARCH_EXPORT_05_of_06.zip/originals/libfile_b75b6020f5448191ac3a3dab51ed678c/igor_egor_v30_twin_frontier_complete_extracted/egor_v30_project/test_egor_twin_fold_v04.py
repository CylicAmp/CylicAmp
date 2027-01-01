import json, tempfile, unittest
from pathlib import Path
from egor_twin_fold_v04 import (audit, report, verify, dr, digit_sum, is_prime, DEFAULT_SOURCE)

class TwinFoldV04(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.data=audit(DEFAULT_SOURCE)
    def test_count(self):self.assertEqual(len(self.data['records']),99)
    def test_row81(self):
        r=self.data['records'][80]
        self.assertEqual((r['left_prime'],r['middle'],r['right_prime']),(2969,2970,2971))
        self.assertEqual((r['additive']['exact_sum'],r['multiplicative']['exact_product']), (5940,8820899))
        self.assertEqual((r['digit_fold']['left_digit_sum'],r['digit_fold']['right_digit_sum']),(26,19))
        self.assertEqual((r['digit_fold']['left_root'],r['digit_fold']['right_root'],r['digit_fold']['folded_root']),(8,1,9))
    def test_universal_digit_additivity(self):
        for a in range(1,150):
            for b in range(1,50):self.assertEqual(dr(a+b),dr(dr(a)+dr(b)))
    def test_ordinary_product_root(self):
        for r in self.data['records'][1:]:self.assertEqual(r['multiplicative']['digital_root'],8)
    def test_ordinary_digit_pairs(self):
        rule={0:[8,1],1:[5,7],2:[2,4]}
        for r in self.data['records'][1:]:
            self.assertEqual(r['digit_fold']['pair_of_roots'],rule[r['k_mod_3']])
    def test_exception(self):
        r=self.data['records'][0]
        self.assertEqual((r['additive']['digital_root'],r['multiplicative']['digital_root']),(8,6))
    def test_verify_and_tamper(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'a.json';path.write_text(json.dumps(report(self.data)))
            self.assertEqual(verify(path,DEFAULT_SOURCE)['status'],'PASS')
            obj=json.loads(path.read_text());obj['payload']['records'][80]['digit_fold']['folded_root']=5
            path.write_text(json.dumps(obj))
            with self.assertRaises(AssertionError):verify(path,DEFAULT_SOURCE)
    def test_invalid_source(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'bad.csv'
            path.write_text('index,left_prime,middle,right_prime\n1,2969,2970,2973\n')
            with self.assertRaises(ValueError):audit(path)
    def test_all_rows_ordering(self):
        rows=self.data['records']
        self.assertEqual((rows[0]['left_prime'],rows[-1]['right_prime']),(3,3769))
        self.assertTrue(all(rows[i]['left_prime']<rows[i+1]['left_prime'] for i in range(98)))
    def test_dr_digits(self):self.assertEqual(dr(8820899),8);self.assertEqual(digit_sum(2969),26)
    def test_prime(self):self.assertTrue(is_prime(2969));self.assertTrue(is_prime(2971));self.assertFalse(is_prime(2970))

if __name__=='__main__':unittest.main()
