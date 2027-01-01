import json
from fractions import Fraction
import unittest
import egor_digit_pairs as m

class TestDigitPairs(unittest.TestCase):
    def test_27(self):
        x=m.analyze(2,7)
        self.assertEqual((x['numbers']['AB'],x['numbers']['BA']),(27,72))
        self.assertEqual(x['addition'],{'AB_plus_B':34,'BA_plus_A':74,'AB_plus_A':29,'BA_plus_B':79})
        self.assertEqual(x['subtraction'],{'AB_minus_BA':-45,'BA_minus_AB':45})
        self.assertEqual(x['percentage_of_exact']['A_percent_of_BA']['exact'],'36/25')
        self.assertEqual(x['percentage_of_exact']['B_percent_of_AB']['exact'],'189/100')
        self.assertEqual(x['division_exact']['A_div_B']['exact'],'2/7')
        self.assertEqual(x['division_exact']['AB_div_BA']['exact'],'3/8')
    def test_45(self):
        x=m.analyze(4,5)
        self.assertEqual(x['addition'],{'AB_plus_B':50,'BA_plus_A':58,'AB_plus_A':49,'BA_plus_B':59})
        self.assertEqual(x['division_exact']['AA_div_BB']['exact'],'4/5')
        self.assertEqual(x['division_exact']['BB_div_AA']['exact'],'5/4')
        self.assertEqual(x['percentage_of_exact']['AB_percent_of_BA']['exact'],'243/10')
    def test_all_81(self):
        vals=m.all_states()
        self.assertEqual(len(vals),81)
        self.assertEqual(sum(v['invariants']['sum_is_99'] for v in vals),8)
        self.assertTrue(all(v['invariants']['repeated_digit_ratio_same_as_single'] for v in vals))
    def test_six(self):
        six=m.rotations_cycle()
        self.assertEqual([(x['n'],x['complement']) for x in six],[(27,72),(36,63),(45,54),(54,45),(63,36),(72,27)])
    def test_exact_previews(self):
        self.assertEqual(m.rational(Fraction(2,72))['exact'],'1/36')
        self.assertEqual(m.rational(Fraction(1,2)/9)['exact'],'1/18')
    def test_percent_remainder_distinct(self):
        self.assertEqual(m.percent(2,72),Fraction(36,25))
        self.assertEqual(2%72,2)
    def test_signed(self):
        self.assertEqual((-5)%9,4)
        with self.assertRaises(ValueError):m.dr(-5)
    def test_bad_inputs(self):
        for a,b in [(0,5),(2,0),(10,3),(-1,9),(2,4.2)]:
            with self.assertRaises(ValueError):m.analyze(a,b)
    def test_complementary_formulas_exhaustive(self):
        for a in range(1,10):
            for b in range(1,10):
                x=m.analyze(a,b)
                self.assertEqual(x['invariants']['sum'],11*(a+b))
                self.assertEqual(x['invariants']['difference'],9*(a-b))
                self.assertEqual(x['digital_roots']['AB'],x['digital_roots']['BA'])
    def test_audit(self):
        self.assertEqual(m.verify()['status'],'PASS')
    def test_audit_reject_tamper(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        obj=json.loads((m.ROOT/'egor_digit_pairs_v08_audit.json').read_text())
        obj['payload']['pair_27']['invariants']['sum']=98
        with TemporaryDirectory() as d:
            p=Path(d)/'audit.json';p.write_text(json.dumps(obj))
            with self.assertRaises(AssertionError):m.verify(p)

if __name__=='__main__':unittest.main()
