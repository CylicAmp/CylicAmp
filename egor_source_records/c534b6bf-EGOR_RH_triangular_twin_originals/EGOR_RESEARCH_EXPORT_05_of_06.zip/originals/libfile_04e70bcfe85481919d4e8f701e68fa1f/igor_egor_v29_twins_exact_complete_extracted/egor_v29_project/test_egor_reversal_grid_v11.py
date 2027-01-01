import unittest
from egor_reversal_grid_v11 import audit,pair

class PairGridTests(unittest.TestCase):
    def test_all_100_ordered_pairs(self):
        for a in range(10):
            for b in range(10):
                p=pair(a,b)
                self.assertEqual(p['percentage_product_as_cents'],(10*a+b)*(10*b+a))
                self.assertEqual(p['percentage_product_as_cents']%9,((a+b)**2)%9)
    def test_sample_18_81(self):
        self.assertEqual(pair(1,8)['percentage_product_exact'],'14.58')
        self.assertEqual(pair(1,8)['product_root'],9)
    def test_sample_36_63(self):
        self.assertEqual(pair(3,6)['percentage_product_exact'],'22.68')
        self.assertEqual(pair(3,6)['product_root'],9)
    def test_special_zero_zero(self):
        self.assertEqual(pair(0,0)['product_root'],0)
    def test_counts(self):
        report=audit()
        self.assertEqual(report['unordered_distinct_nonzero']['count'],36)
        self.assertEqual(report['unordered_distinct_including_zero']['count'],45)
        self.assertEqual(report['unordered_including_nonzero_repeated_digits']['count'],54)
    def test_symmetry(self):
        for a in range(10):
            for b in range(10):
                self.assertEqual(pair(a,b)['product_root'],pair(b,a)['product_root'])
if __name__=='__main__':unittest.main()
