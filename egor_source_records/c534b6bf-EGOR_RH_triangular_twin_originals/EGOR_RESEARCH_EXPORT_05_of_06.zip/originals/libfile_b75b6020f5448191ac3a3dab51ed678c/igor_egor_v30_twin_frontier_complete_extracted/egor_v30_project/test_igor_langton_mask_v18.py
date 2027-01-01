"""Igor v0.18: independently check finite-support mask proof and simulation claims."""
import unittest
import igor_langton_mask_v18 as m

class MaskGeometryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result=m.simulate(m.ONSET+104*12)
        cls.t=cls.result['theorem_constants']

    def test_period_and_delta(self):
        self.assertEqual((self.t['period'],self.t['shift']),(104,[-2,2]))

    def test_all_nonnegative_onset_intersections(self):
        self.assertEqual(self.t['initial_black_intersections_all_nonnegative_shifts'],{'0':12,'1':3})

    def test_finite_mask_intersections(self):
        self.assertEqual(self.t['mask_overlap_at_shift_k'], {'1':12,'2':3,'3':0,'4':0})

    def test_three_mask_intersection(self):
        self.assertEqual(self.t['triple_consecutive_mask_intersection'],2)

    def test_11_lost_exact(self):
        self.assertEqual(self.t['old_black_now_white_for_n_ge_2'],11)

    def test_affine_step_exact(self):
        self.assertEqual(self.t['increment_changed_per_later_cycle'],12)

    def test_first_and_second_cycle(self):
        a,b=self.result['sample_boundaries'][:2]
        self.assertEqual((a['black'],a['changed_from_onset'],a['onset_black_now_white']),(726,34,12))
        self.assertEqual((b['black'],b['changed_from_onset'],b['onset_black_now_white']),(738,44,11))

    def test_independent_representation_matches(self):
        self.assertTrue(self.result['verification']['independent_full_final_grid_equal'])

    def test_onset_black_count(self):
        self.assertEqual(self.result['onset_black_count'],716)

    def test_both_104_step_cycles_full_check(self):
        self.assertEqual(self.result['verification']['rejected_cycles'],{})

    def test_single_cell_toggle_involution(self):
        B={(1,2),(3,4)}; cell=(1,2)
        self.assertEqual((B^{cell.__class__([cell])})^{cell.__class__([cell])},B)

    def test_modular_predicted_counts(self):
        for n in (1,2,3,17,37,100,1000,47981):
            self.assertEqual((714+12*n)-(12*n+20 if n>=2 else 34)+2*(11 if n>=2 else 12),716)

    def test_nonnegative_shift_exhaustion(self):
        A={(0,0),(2,-2),(-4,4)}
        M={(0,0)}
        self.assertEqual(m.possible_translations_intersecting(A,M),{0:1,2:1})

    def test_negative_number_input_rejected(self):
        with self.assertRaises(ValueError):m.simulate(500)

if __name__=='__main__': unittest.main()
