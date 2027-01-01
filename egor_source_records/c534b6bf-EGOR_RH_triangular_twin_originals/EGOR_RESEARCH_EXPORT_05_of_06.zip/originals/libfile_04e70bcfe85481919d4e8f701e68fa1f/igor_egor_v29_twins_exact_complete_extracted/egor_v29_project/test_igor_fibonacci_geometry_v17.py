import unittest
import igor_fibonacci_geometry_v17 as G

class FibonacciGeometryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.d,cls.rows=G.build_report(160)
    def test_video_hypothesis_grading(self):
        self.assertEqual(self.d['hypotheses'][-1]['grade'],'UNDETERMINED_FROM_VIDEO')
    def test_n_count(self):self.assertEqual(len(self.rows),160)
    def test_two_slot(self):self.assertEqual(self.d['two_slot_successes'],160)
    def test_three_slot(self):self.assertEqual(self.d['three_slot_equal_count'],40)
    def test_3slot_counterexample(self):self.assertFalse(self.rows[0]['three_slot_exact'])
    def test_examples(self):
        self.assertEqual((self.rows[1]['a'],self.rows[1]['b'],self.rows[1]['c']),(1,2,3))
        self.assertEqual((self.rows[3]['a'],self.rows[3]['b'],self.rows[3]['c']),(3,5,8))
        self.assertEqual(self.rows[3]['two_slot_fold'],[8,8])
    def test_square_geometry(self):
        for r in self.rows:self.assertEqual(r['square_defect'],2*r['a']*r['b'])
    def test_cube_geometry(self):
        for r in self.rows:self.assertEqual(r['cube_defect'],3*r['a']*r['b']*r['c'])
    def test_mod24(self):
        self.assertEqual(self.d['mod24_residue_sequence_n1_to_12'],[6,18,18,0,0,0]*2)
    def test_periodic_three_slot(self):
        for r in self.rows:self.assertEqual(r['three_slot_exact'], (r['index_n']+2)%4==0)
    def test_cross_orbit(self):
        self.assertEqual(G.cyclic_average(1,2,3)['mean'],222)
        self.assertEqual(G.cyclic_average(3,5,8)['mean'],592)
    def test_padded_blocks(self):
        d=G.cyclic_average(5,8,13)
        self.assertEqual(d['width'],2)
        self.assertEqual(d['numbers'],[50813,81305,130508])
        self.assertEqual(d['mean'],87542)
    def test_nonadditive_cube(self):self.assertNotEqual(1**3+1**3,2**3)
    def test_invalid_dim(self):
        with self.assertRaises(ValueError):G.dimension_defect(1,2,0)
    def test_invalid_base(self):
        with self.assertRaises(ValueError):G.cyclic_average(-1,1,2)
    def test_invalid_max_index(self):
        with self.assertRaises(ValueError):G.build_report(10)

if __name__=='__main__':unittest.main()
