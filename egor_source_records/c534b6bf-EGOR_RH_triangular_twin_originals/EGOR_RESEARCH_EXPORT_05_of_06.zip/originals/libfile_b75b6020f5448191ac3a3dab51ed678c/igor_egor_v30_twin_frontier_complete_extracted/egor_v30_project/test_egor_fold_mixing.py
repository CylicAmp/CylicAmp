import unittest
from egor_fold_mixing import (triple,dr,fold,cyclic_orbit,mix,
                              balanced_from_paired_six,main_orbit_records,make_audit)

class TestFoldMixing(unittest.TestCase):
    def test_primary_14(self):
        self.assertEqual(fold('122','tail')['folded_slots'],[1,4])
        self.assertEqual(fold('122','tail')['weighted_value'],14)
    def test_22_left(self):self.assertEqual(fold('112','head')['weighted_value'],22)
    def test_22_right(self):self.assertEqual(fold('211','tail')['weighted_value'],22)
    def test_36_9(self):
        x=mix('122','112','tail','head')
        self.assertEqual(x['combined_weighted_value'],36)
        self.assertEqual(x['digital_root'],9)
    def test_36_other_ordering(self):
        x=mix('122','211','tail','tail')
        self.assertEqual(x['combined_weighted_value'],36)
    def test_alternative_fold_sums_112(self):
        values={mix('122','112',a,b)['combined_weighted_value']
                for a in ('head','tail') for b in ('head','tail')}
        self.assertEqual(values,{27,36,45,54})
    def test_alternative_fold_sums_211(self):
        values={mix('122','211',a,b)['combined_weighted_value']
                for a in ('head','tail') for b in ('head','tail')}
        self.assertEqual(values,{36,45,54,63})
    def test_orbit(self):
        self.assertEqual(cyclic_orbit('122'),[(1,2,2),(2,1,2),(2,2,1)])
        self.assertEqual(cyclic_orbit('112'),[(1,1,2),(2,1,1),(1,2,1)])
    def test_333_immediate(self):
        b=balanced_from_paired_six('122','112')
        self.assertEqual(b['three_adjacent_pair_sums'],[3,3,3])
        self.assertEqual(b['unit_transfers'],0)
    def test_333_transfer(self):
        b=balanced_from_paired_six('122','211')
        self.assertEqual(b['three_adjacent_pair_sums'],[3,4,2])
        self.assertEqual(b['target'],[3,3,3])
        self.assertEqual(b['unit_transfers'],1)
    def test_all_36_orbit_cases(self):
        r=main_orbit_records()
        self.assertEqual(len(r),36)
        self.assertTrue(all(x['digital_root']==9 for x in r))
    def test_complete_orbit_values(self):
        self.assertEqual({x['combined_weighted_value'] for x in main_orbit_records()},
                         {27,36,45,54,63,72})
    def test_folding_preserves_sum(self):
        for n in range(100,1000):
            for method in ('head','tail'):
                item=fold(n,method)
                self.assertEqual(sum(item['source_digits']),sum(item['folded_slots']))
                self.assertEqual(dr(n),item['digital_root'])
    def test_merged_slot_over_nine_is_not_digit(self):
        self.assertIsNone(fold('999','tail')['decimal_two_slot_label'])
        self.assertEqual(fold('999','tail')['folded_slots'],[9,18])
    def test_bad_inputs(self):
        for s in ('12','a22','9999','1-2'):
            with self.assertRaises(ValueError):triple(s)
    def test_shows_closed_pairing_not_claimed_for_arbitrary(self):
        self.assertFalse(balanced_from_paired_six('101','101')['exact_three_slot_equal'])
    def test_six_slot_mass_preserved(self):
        for r in main_orbit_records():
            b=r['adjacent_pair_fold']
            self.assertEqual(sum(b['three_adjacent_pair_sums']),9)
            self.assertEqual(sum(b['target']),9)
    def test_no_prime_inference(self):
        r=make_audit(exhaustive=False)
        self.assertEqual(r['exact_theorem']['prime_inference'],'none')

if __name__=='__main__':unittest.main()
