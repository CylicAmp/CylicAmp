"""Independent regression and property checks for Egor v0.14."""
import itertools
import json
import unittest
from pathlib import Path
import egor_trace_permutation_v14 as egor


class PermutationAlgebra(unittest.TestCase):
    def test_orbit_123(self):
        a=egor.permutation_audit()
        self.assertEqual(a['clockwise_cycle'],[123,231,312])
        self.assertEqual(a['counter_cycle'],[321,213,132])

    def test_orbit_sums(self):
        a=egor.permutation_audit()
        self.assertEqual(a['cycle_sums'],[666,666])
        self.assertEqual(a['full_six_sum'],1332)
        self.assertEqual(a['both_cycle_means'],[222,222])

    def test_six_perms_distinct(self):
        a=egor.permutation_audit()
        self.assertEqual(len(set(a['full_S3_permutation_values'])),6)

    def test_mean_identity_1000(self):
        for w in itertools.product(range(10),repeat=3):
            ps=egor.cyclic_words(*w)
            self.assertEqual(sum(map(egor.value,ps)),111*sum(w))
            self.assertEqual(sum(map(egor.value,ps))//3,37*sum(w))

    def test_121(self):
        cw=egor.cyclic_words(1,2,1)
        self.assertEqual(sum(map(egor.value,cw)),444)
        self.assertEqual(sum(map(egor.value,cw))//3,148)

    def test_equilibrium_energy(self):
        self.assertEqual(egor.energy((1,2,3)),2)
        self.assertEqual(egor.energy((2,2,2)),0)
        self.assertEqual(sum((1,2,3)),sum((2,2,2)))

    def test_other_exact_arithmetic(self):
        self.assertEqual(123+213+321+13,670)
        self.assertEqual(123+121+321,565)
        self.assertEqual(egor.dr(565),7)
        self.assertEqual(121+23,144)
        self.assertEqual(222-123,99)
        self.assertEqual((222-123)%9,0)

    def test_square_mod24_not_prime_test(self):
        self.assertEqual(11*11%24,1)
        self.assertEqual(25*25%24,1)

    def test_sliding_triplet(self):
        self.assertEqual([egor.dr(x) for x in (123,234,345,456)],[6,9,3,6])
        self.assertEqual(sum([6,9,3,6]),24)

class LangtonTrace(unittest.TestCase):
    def test_literal_flips_balance(self):
        a=egor.supplied_trace_audit()
        self.assertEqual((a['white_to_black'],a['black_to_white']),(24,24))
        self.assertEqual(a['actual_sum_of_listed_flips'],0)
        self.assertFalse(a['assertion_consistent'])

    def test_literal_revisits(self):
        a=egor.supplied_trace_audit()
        self.assertEqual(a['color_revisit_inconsistencies'],[])

    def test_first_kinematics_failure(self):
        a=egor.supplied_trace_audit()
        self.assertEqual(a['south_heading_first_failure']['step'],8)
        self.assertEqual(a['south_heading_first_failure']['expected'],[2,1])

    def test_real_prefix(self):
        a=egor.highway_prefix_audit()
        self.assertEqual(a['start_absolute_step'],10080)
        self.assertEqual(a['start_black_cells'],726)
        self.assertEqual(a['net_gain'],10)
        self.assertEqual((a['white_to_black'],a['black_to_white']),(29,19))

    def test_real_prefix_first_color(self):
        a=egor.highway_prefix_audit()
        self.assertEqual(a['rows'][0]['color'],'W')
        self.assertEqual(a['rows'][-1]['cumulative_delta_black'],10)

    def test_actual_matches_previous_v13_simulation(self):
        import egor_77_104_v13 as prev
        sim=prev.simulate(10128,{10080,10128})['marks']
        self.assertEqual(sim['10080']['black'],726)
        self.assertEqual(sim['10128']['black']-sim['10080']['black'],10)

    def test_complete_audit(self):
        a=egor.audit()
        self.assertEqual(a['permutations']['both_cycle_means'],[222,222])
        self.assertEqual(a['verified_simulated_steady_prefix']['net_gain'],10)
        self.assertEqual(a['supplied_trace']['actual_sum_of_listed_flips'],0)

    def test_saved_audit(self):
        path=Path(__file__).resolve().parent/'egor_trace_permutation_v14_audit.json'
        a=json.loads(path.read_text())
        self.assertEqual(a,egor.audit())

if __name__=='__main__':unittest.main()
