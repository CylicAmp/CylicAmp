import unittest
from igor_twins_v29 import (run, digit_root, decimal_halves, run_length_mod,
                            run_length_number, run_length_closed, predicted_divisibility)

class TestTwins(unittest.TestCase):
    def test_run_closed(self):
        for k in range(1,50):
            self.assertEqual(run_length_closed(k), run_length_number(k))
    def test_repunits_mod(self):
        for k in range(1,75):
            for q in (7,9,11,13,37,333,999,1001,333333,999999):
                self.assertEqual(run_length_mod(k,q),run_length_number(k)%q)
    def test_predicted_rules(self):
        for k in range(1,200):
            for q in (7,9,11,13,37,333,999,1001,333333,999999):
                self.assertEqual(run_length_mod(k,q)==0,predicted_divisibility(k,q))
    def test_halves(self):
        self.assertEqual(decimal_halves(2,11), (181,818,'181818'))
        self.assertEqual(decimal_halves(4,13), (307,692,'307692'))
        self.assertEqual(decimal_halves(6,15), (400,0,'400000'))
    def test_full_audit(self):
        a=run(120)
        self.assertEqual(a['selected']['k_6']['N_over_333333'],666668000002)
        self.assertEqual(a['number_of_complementary_fraction_tests'], sum(x-1 for x in [7,11,13,77,91,143,1001]))
    def test_negative_cases(self):
        self.assertEqual(digit_root(492),6)
        self.assertNotEqual(246+246,49+2)
        self.assertEqual(12612600,1400*9*1001)

if __name__=='__main__':
    unittest.main()
