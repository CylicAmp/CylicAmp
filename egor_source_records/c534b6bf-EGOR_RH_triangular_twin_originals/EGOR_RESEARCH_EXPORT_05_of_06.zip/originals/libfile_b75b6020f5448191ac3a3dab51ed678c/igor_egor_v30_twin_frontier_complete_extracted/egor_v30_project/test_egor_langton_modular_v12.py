import unittest
from egor_langton_modular_v12 import audit, root, residue_as_root
from egor_langton_200k import drun, irun

class ModularHighwayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.full=audit(200_000)

    def test_period_and_index(self):
        self.assertEqual((self.full['onset_moves'],self.full['onset_heading'],self.full['period']), (9976,9977,104))
    def test_displacement_norms(self):
        self.assertEqual(self.full['cycle_displacement'],[-2,2])
        self.assertEqual(self.full['manhattan_norm'],4)
        self.assertEqual(self.full['squared_euclidean_norm'],8)
    def test_sum_and_difference_mod9(self):
        self.assertEqual(self.full['coordinate_sum_invariant_at_cycle_boundaries'],-24)
        self.assertEqual(self.full['coordinate_difference_step_mod9'],5)
        self.assertTrue(self.full['time_and_diff_same_mod9_increment'])
        self.assertEqual({r['invariant_diff_minus_time'] for r in self.full['boundary_modular_residues']},{1})
    def test_time_and_coordinate_cycles(self):
        rows=self.full['boundary_modular_residues']
        self.assertEqual([r['time_root'] for r in rows[:9]],[4,9,5,1,6,2,7,3,8])
        self.assertEqual([residue_as_root(r['x_minus_y_residue']) for r in rows[:9]],[5,1,6,2,7,3,8,4,9])
    def test_subblocks(self):
        self.assertEqual([v['displacement'] for v in self.full['subblocks_26']],[[-3,1],[1,3],[1,1],[-1,-3]])
        self.assertEqual(self.full['cycle_movement_minimal_proper_periods'],[])
    def test_inverse_correction(self):
        self.assertEqual((5*7)%9,8)
        self.assertEqual((5*2)%9,1)
        self.assertEqual((7*4)%9,1)
    def test_root_zero_convention(self):
        self.assertEqual(root(0),0)
        self.assertEqual(residue_as_root(0),9)
    def test_flip_multiplicity(self):
        self.assertEqual(self.full['steady_cycle_cell_changes']['distinct_visited'],41)
        counts={int(k):v for k,v in self.full['steady_cycle_cell_changes']['visits_histogram'].items()}
        self.assertEqual(sum(counts.values()),41)
        self.assertEqual(sum(k*v for k,v in counts.items()),104)
        self.assertEqual(sum(v for k,v in counts.items() if k%2==1),34)
    def test_gross_and_net_changes(self):
        f=self.full['first_cycle_cell_changes'];s=self.full['steady_cycle_cell_changes']
        self.assertEqual((f['gross_white_to_black'],f['gross_black_to_white']), (57,47))
        self.assertEqual((s['gross_white_to_black'],s['gross_black_to_white']), (58,46))
        self.assertEqual((s['net_white_to_black'],s['net_black_to_white']),(23,11))
        self.assertEqual((s['net_gain'],f['net_gain']),(12,10))
    def test_plateau_and_end(self):
        self.assertEqual(self.full['steady_cycle_count'],1826)
        self.assertEqual(self.full['full_cycles'],1827)
        self.assertEqual(self.full['last_black'],22640)
        self.assertEqual(self.full['last_ant'],[-3672,3644,0])
        self.assertEqual(self.full['remainder_gain'],2)
        self.assertEqual(self.full['snapshot_symmetric_difference'],796)
    def test_original_independent_simulators(self):
        a=drun(ONSET + 3*P)
        b=irun(ONSET + 3*P)
        self.assertEqual(a['trail'],b['trail'])
        self.assertEqual(a['final_black_cells'],b['final_black_cells'])
        self.assertEqual(self.full['first_cycle_cell_changes']['net_gain'],a['first_cycle_gain'])

ONSET=9976
P=104
if __name__=='__main__':unittest.main()
