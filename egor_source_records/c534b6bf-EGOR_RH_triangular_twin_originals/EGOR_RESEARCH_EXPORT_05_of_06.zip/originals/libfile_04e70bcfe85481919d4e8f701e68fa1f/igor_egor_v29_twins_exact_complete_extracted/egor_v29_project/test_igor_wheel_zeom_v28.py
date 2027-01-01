import math
import unittest
import numpy as np
import igor_wheel_zeom_v28 as m

class WheelTests(unittest.TestCase):
    def test_examples(self):
        self.assertAlmostEqual(m.wheel_geometry(3)['center_polygon_ratio'],3*math.sqrt(3)/2)
        self.assertAlmostEqual(m.wheel_geometry(6)['center_polygon_ratio'],3.)
        self.assertAlmostEqual(m.wheel_geometry(100)['center_polygon_ratio'],3.141075907812829,places=11)
    def test_bound(self):
        for n in range(3,300):
            row=m.wheel_geometry(n)
            self.assertLess(row['center_polygon_ratio'],math.pi)
            self.assertLess(row['polygon_over_outer_diameter'],row['center_polygon_ratio'])
            self.assertLess(row['center_polygon_ratio'],row['convex_hull_over_outer_diameter'])
            self.assertLess(row['convex_hull_over_outer_diameter'],math.pi)
    def test_quadratic_error(self):
        for n in [100,200,400,800]:
            self.assertAlmostEqual(n*n*m.wheel_geometry(n)['center_error'],math.pi**3/6,delta=.003)
    def test_linear_error(self):
        for n in [100,200,400,800]:
            self.assertAlmostEqual(n*m.wheel_geometry(n)['outer_reference_error'],math.pi**2,delta=.3)
    def test_disk_boundary_pi_squared(self):
        self.assertAlmostEqual(m.wheel_geometry(20000)['exposed_disk_boundary_over_outer_diameter'],math.pi**2,delta=.002)
    def test_ill_defined_n(self):
        with self.assertRaises(ValueError):m.wheel_geometry(2)

class SpectrumTests(unittest.TestCase):
    def test_rank_strata(self):
        for t in [0.,1e-10,1e-7,0.125,3.]:
            self.assertEqual(np.linalg.matrix_rank(m.family(t),tol=1e-12),m.exact_stratum_rank(t))
    def test_four_penrose(self):
        for t in [0.,.1,10.]:
            self.assertLess(m.penrose_checks(t)['max_penrose_residual'],1e-4)
        self.assertEqual(m.penrose_checks(1e-10)['numerical_fidelity'],'PRECISION_LIMIT')
    def test_near_zero_numerics(self):
        self.assertEqual(m.penrose_checks(1e-10)['numeric_rank_threshold_1e_minus_8'],33)
        self.assertEqual(m.penrose_checks(1e-10)['symbolic_rank'],34)
    def test_eigenpair(self):
        r=m.eigenpair_checks()
        self.assertTrue(r['valid_accepted']);self.assertTrue(r['corrupt_rejected'])
        self.assertLess(r['orthogonality_error'],1e-12)

class GateTests(unittest.TestCase):
    def test_promote_rejected(self):
        self.assertFalse(m.gate('all_admissible','finite_iid_episodes',observations=[0]*100)['scope_valid'])
    def test_exact_synthetic(self):
        self.assertTrue(m.gate('all_admissible','uniform_analytic_bound',proof={'model':'square_loss','max_attack_abs':.1,'claimed_loss_bound':.01})['scope_valid'])
    def test_finite_scope(self):
        r=m.gate('iid_distribution','finite_iid_episodes',observations=[0]*100)
        self.assertTrue(r['scope_valid'])
        self.assertAlmostEqual(r['one_sided_failure_upper_bound'],.029513049607039932)
    def test_missing_proof_rejected(self):
        self.assertFalse(m.gate('all_admissible','uniform_analytic_bound')['scope_valid'])
    def test_false_proof_rejected(self):
        self.assertFalse(m.gate('all_admissible','uniform_analytic_bound',proof={'model':'square_loss','max_attack_abs':.2,'claimed_loss_bound':.01})['scope_valid'])
    def test_full(self):
        self.assertTrue(m.run()['summary']['all_assertions_passed'])

if __name__=='__main__':unittest.main()
