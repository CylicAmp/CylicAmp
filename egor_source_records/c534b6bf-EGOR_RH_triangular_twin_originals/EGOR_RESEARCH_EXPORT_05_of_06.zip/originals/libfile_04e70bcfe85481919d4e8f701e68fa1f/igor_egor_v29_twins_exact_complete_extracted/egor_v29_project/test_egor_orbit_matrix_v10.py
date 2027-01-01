import itertools
import json
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path
import egor_orbit_matrix_v10 as m

class TestEgorOrbitMatrixV10(unittest.TestCase):
    def test_matrix_rows(self):self.assertEqual(m.grid_audit()['row_sums'],[4,5,4])
    def test_matrix_columns(self):self.assertEqual(m.grid_audit()['column_sums'],[4,5,4])
    def test_diagonals(self):self.assertEqual(m.grid_audit()['diagonal_sums'],[3,3])
    def test_total_root(self):self.assertEqual((m.grid_audit()['total'],m.grid_audit()['total_digital_root']),(13,4))
    def test_trace_and_zero_det(self):self.assertEqual((m.grid_audit()['trace'],m.grid_audit()['determinant']),(3,0))
    def test_char_poly(self):self.assertEqual(m.grid_audit()['characteristic_coefficients'],[1,-3,-6,0])
    def test_trace_square(self):self.assertEqual(m.grid_audit()['trace_square'],21)
    def test_rank_nullity(self):self.assertEqual((m.grid_audit()['rank'],m.grid_audit()['null_vector']),(2,[1,0,-1]))
    def test_symmetry(self):self.assertTrue(m.grid_audit()['symmetric_under_90_degree_rotations'])
    def test_not_psd(self):self.assertFalse(m.grid_audit()['is_positive_semidefinite'])
    def test_orbit_order(self):self.assertEqual(m.make_cyclic_orbit(121),[121,112,211])
    def test_orbit_conservation(self):self.assertEqual((m.orbit_audit()['cycle_total'],m.orbit_audit()['cycle_average']),(444,148))
    def test_all_pair_sums_root8(self):self.assertEqual([r['sum_digital_root'] for r in m.orbit_audit()['pair_results']],[8]*3)
    def test_all_pair_products_root7(self):self.assertEqual([r['product_digital_root'] for r in m.orbit_audit()['pair_results']],[7]*3)
    def test_pair_differences(self):self.assertEqual([r['signed_difference'] for r in m.orbit_audit()['pair_results']],[9,-99,90])
    def test_percent_products(self):self.assertEqual([r['percent_product_two_decimal_places'] for r in m.orbit_audit()['pair_results']],['135.52','236.32','255.31'])
    def test_all_digit_cyclic_orbits_sum_divisible_by37(self):
        for abc in itertools.product(range(1,10), repeat=3):
            a,b,c=abc
            A=100*a+10*b+c;B=100*c+10*a+b;C=100*b+10*c+a
            self.assertEqual(A+B+C,111*(a+b+c))
            self.assertEqual((A+B+C)%37,0)
    def test_macro_equilibrium(self):
        o=m.orbit_audit()
        self.assertEqual(o['macro_equilibrium_center'],148)
        self.assertEqual(o['macro_inward_transfers'],[27,36,-63])
        self.assertEqual(o['macro_inward_transfer_total'],0)
    def test_even_length_ratio_does_not_approach_odd_limit(self):
        for n in (2,4,6,12,36):
            r=m.alternating_audit(n)
            self.assertEqual(Fraction(int(r['terminal_2']),int(r['terminal_1'])),Fraction(4,7))
            self.assertEqual(Fraction(int(r['terminal_1']),int(r['terminal_2'])),Fraction(7,4))
            self.assertFalse(r['whole_length_sequence_ratio_limit_exists'])
    def test_period_112_over_121(self):self.assertEqual(m.long_division(112,121)['repetend_length'],22)
    def test_period_112_over_211(self):self.assertEqual(m.long_division(112,211)['repetend_length'],30)
    def test_period_121_over_211(self):self.assertEqual(m.long_division(121,211)['repetend_length'],30)
    def test_period_211_over_112(self):self.assertEqual((m.long_division(211,112)['preperiod_length'],m.long_division(211,112)['repetend_length']),(4,6))
    def test_period_sevenths(self):self.assertEqual(m.long_division(12,21)['repetend'],'571428')
    def test_37_endpoints(self):
        r=m.alternating_audit()
        self.assertEqual(r['terminal_2'],'2121212121212121212121212121212121212')
        self.assertEqual(r['terminal_1'],'1212121212121212121212121212121212121')
    def test_37_sums(self):
        r=m.alternating_audit()
        self.assertEqual((r['terminal2_digit_sum'],r['terminal1_digit_sum']),(56,55))
        self.assertEqual((r['terminal2_root'],r['terminal1_root']),(2,1))
    def test_37_residues(self):self.assertEqual((m.alternating_audit()['mod_37'],m.alternating_audit()['mod_999']),([2,1],[2,1]))
    def test_sum_rep3(self):self.assertEqual(m.alternating_audit()['integer_sum'],'3'*37)
    def test_difference_formula(self):self.assertEqual(m.alternating_audit()['integer_difference'],str((10**37+1)//11))
    def test_two_digit_root_sixcycle(self):
        r=m.alternating_audit()
        self.assertEqual(r['digital_root_cycle_terminal_2'],[2,3,5,6,8,9])
        self.assertEqual(r['digital_root_cycle_terminal_1'],[1,3,4,6,7,9])
        for j in range(6,37):
            self.assertEqual(r['rows'][j]['root_2'],r['rows'][j-6]['root_2'])
            self.assertEqual(r['rows'][j]['root_1'],r['rows'][j-6]['root_1'])
    def test_infinite_ratio_not_equal_for_finite(self):
        r=m.alternating_audit();a=int(r['terminal_2']);b=int(r['terminal_1'])
        self.assertGreater(Fraction(a,b),Fraction(7,4))
        self.assertLess(Fraction(b,a),Fraction(4,7))
        self.assertEqual(Fraction(a,b)-Fraction(7,4),Fraction(33,4*(4*10**37-7)))
    def test_palindrome_parity(self):
        for n in range(1,38):
            r=m.alternating_audit(n)
            self.assertEqual(r['rows'][-1]['palindromes'],n%2==1)
    def test_all_widths_complement(self):
        for n in range(1,38):
            r=m.alternating_audit(n)
            self.assertEqual(int(r['integer_sum']),int('3'*n))
    def test_digital_root_reject_negative(self):
        with self.assertRaises(ValueError):m.dr(-1)
    def test_division_reject_denominator_zero(self):
        with self.assertRaises(ValueError):m.long_division(1,0)
    def test_audit_roundtrip_and_tampering(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'audit.json'
            m.write_audit(path)
            self.assertEqual(m.verify_audit(path)['status'],'PASS')
            obj=json.loads(path.read_text());obj['payload']['grid']['trace']=4
            path.write_text(json.dumps(obj))
            with self.assertRaises(AssertionError):m.verify_audit(path)

if __name__=='__main__':unittest.main()
