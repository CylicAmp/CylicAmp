import unittest
import igor_autonomous_explorer_v16 as E

class TestIgorExplorer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=E.run(steps=E.ONSET+E.PERIOD*14,seed=20261009)
        cls.spatial=next(a for a in cls.report['findings'] if a['analysis_type']=='auto_discovered_spatial_invariants')
        cls.transfer=next(a for a in cls.report['findings'] if a['analysis_type']=='three_slot_transfer_minimum')

    def test_period_onset(self):
        self.assertEqual(E.ONSET,9976)
        self.assertEqual(self.report['completed_highway_cycles'],14)
    def test_reproducibility(self):
        self.assertEqual(self.report['search_order'],E.run(E.ONSET+E.PERIOD*14,20261009)['search_order'])
    def test_translated_mask(self):
        self.assertEqual(self.spatial['update_mask_translation']['mask_size'],34)
        self.assertEqual(self.spatial['update_mask_translation']['delta'],[-2,2])
        self.assertEqual(self.spatial['update_mask_translation']['checked_cycles'],14)
    def test_overlap(self):
        self.assertEqual(self.spatial['mask_overlap_geometry']['adjacent_intersection'],12)
        self.assertEqual(self.spatial['mask_overlap_geometry']['two_apart_intersection'],3)
        self.assertEqual(self.spatial['mask_overlap_geometry']['three_consecutive_intersection'],2)
        self.assertEqual(self.spatial['mask_overlap_geometry']['three_apart_intersection'],0)
    def test_cumulative_formula(self):
        self.assertEqual(self.spatial['cumulative_changed_affine']['slope'],12)
        self.assertEqual(self.spatial['cumulative_changed_affine']['intercept'],20)
        self.assertEqual(self.spatial['cumulative_changed_affine']['starting_cycle'],2)
    def test_original_white_scar(self):
        self.assertEqual(self.spatial['old_black_now_white_affine']['slope'],0)
        self.assertEqual(self.spatial['old_black_now_white_affine']['intercept'],11)
    def test_black_affine(self):
        self.assertEqual(self.spatial['black_count_affine']['slope'],12)
        self.assertEqual(self.spatial['black_count_affine']['intercept'],714)
    def test_rigid_grid_rejected(self):
        self.assertEqual(self.spatial['refuted_global_translation']['symmetric_difference_after_first_cycle'],796)
    def test_oracle(self):
        self.assertTrue(self.spatial['independent_oracle']['all_sample_checkpoints_agree'])
    def test_transport_optimal(self):
        self.assertFalse(self.transfer['minimum_transfer_counterexamples'])
        self.assertEqual(self.transfer['total_states'],1000)
    def test_transport_histogram(self):
        self.assertEqual(self.transfer['histogram'],{'0':64,'1':180,'2':246,'3':246,'4':186,'5':72,'6':6})
    def test_complement_symmetry(self):
        self.assertFalse(self.transfer['digit_complement_transfer_count_counterexamples'])
    def test_reversal_rediscovery(self):
        rev=next(a for a in self.report['findings'] if a['analysis_type']=='reversal_square_mod9')
        self.assertEqual(rev['evidence'],'RECONFIRMED_PRIOR_THEOREM')
        self.assertEqual(rev['roots'],{'1':10,'4':10,'7':10,'9':15})
    def test_26_subperiod_rejected(self):
        self.assertEqual(self.report['refutations'][1]['status'],'REJECTED')
    def test_domain_parameter_reject(self):
        with self.assertRaises(ValueError):E.simulate_langton(100)

if __name__=='__main__':unittest.main()
