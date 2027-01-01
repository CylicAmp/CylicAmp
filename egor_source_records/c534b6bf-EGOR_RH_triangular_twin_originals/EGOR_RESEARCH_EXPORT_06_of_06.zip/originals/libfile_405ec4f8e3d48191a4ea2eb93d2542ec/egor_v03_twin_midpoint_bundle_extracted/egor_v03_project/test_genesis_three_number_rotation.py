import unittest
from genesis_three_number_rotation import as_triple,advance,grid,sliding_windows,roll_with_known_next,difference_diagonals,rank_q,gram_columns,audit
from genesis_three_number_engine import analyze, sum_folds

class TestThreeNumberRotation(unittest.TestCase):
    def test_grid_123(self):self.assertEqual(grid('123'),[[1,2,3],[2,3,4],[3,4,5],[4,5,6]])
    def test_parallel_step(self):self.assertEqual(advance('123'),(2,3,4))
    def test_windows(self):self.assertEqual(sliding_windows('123456'),grid('123'))
    def test_source_video_diagonal(self):self.assertTrue(audit()['all_ne_sw_diagonals_constant'])
    def test_sum(self):self.assertEqual(audit()['row_sums'],[6,9,12,15]);self.assertEqual(audit()['whole_sum'],42)
    def test_columns(self):self.assertEqual(audit()['column_sums'],[10,14,18])
    def test_rank_and_gram(self):self.assertEqual(rank_q(grid('123')),2);self.assertEqual(gram_columns(grid('123')),[[30,40,50],[40,54,68],[50,68,86]])
    def test_general_rank(self):
        for t in ('735','999','111','012','753','222'):
            self.assertLessEqual(rank_q(grid(t,6)),2)
    def test_equal_slots_rank_one(self):self.assertEqual(rank_q(grid('555')),1)
    def test_different_generic_operations(self):
        self.assertEqual(advance('735'),(8,4,6))
        self.assertEqual(roll_with_known_next('735',6),(3,5,6))
        self.assertNotEqual(advance('735'),roll_with_known_next('735',6))
    def test_optional_base10_wrap(self):self.assertEqual(grid('789',4,mode='base10'),[[7,8,9],[8,9,0],[9,0,1],[0,1,2]])
    def test_optional_positive9_wrap(self):self.assertEqual(grid('789',4,mode='positive9'),[[7,8,9],[8,9,1],[9,1,2],[1,2,3]])
    def test_default_no_wrap(self):self.assertEqual(advance('789'),(8,9,10))
    def test_earlier_unit_transfer_unchanged(self):self.assertEqual(analyze('123')['balanced_target'],'222')
    def test_earlier_aggregation_unchanged(self):self.assertEqual(sum_folds('222')['right_aggregation'],[2,4])
    def test_folding_track(self):
        result=audit()
        self.assertEqual(result['balance_track'],[[2,2,2],[3,3,3],[4,4,4],[5,5,5]])
        self.assertTrue(result['balance_commutes_with_parallel_increment'])
        self.assertTrue(result['one_unit_transfer_hits_balance'])
    def test_equivariance_interior(self):
        from genesis_three_number_engine import target_balanced
        for a in range(0,8):
            for b in range(0,8):
                for c in range(0,8):
                    v=(a,b,c)
                    self.assertEqual(target_balanced(advance(v)),advance(target_balanced(v)))
    def test_bad_digit(self):
        with self.assertRaises(ValueError):as_triple('12a')
    def test_bad_windows(self):
        with self.assertRaises(ValueError):sliding_windows('123',4)
    def test_exact_diagonal_entries(self):
        ds=difference_diagonals(grid('123'))
        self.assertEqual([entry['cells'][0][2] for entry in ds],[1,2,3,4,5,6])
        self.assertEqual([len(entry['cells']) for entry in ds],[1,2,3,3,2,1])

if __name__=='__main__':unittest.main()

class TestCombinedInterface(unittest.TestCase):
    def test_combined_entry(self):
        from genesis_three_number_engine import analyze_with_rotation
        result = analyze_with_rotation('123')
        self.assertEqual(result['redistribution_and_aggregation']['balanced_target'], '222')
        self.assertEqual(result['parallel_rotation_and_diagonals']['balance_track'][-1], [5,5,5])
