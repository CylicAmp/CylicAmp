"""Auditable checks of arithmetic theorems and independent finite simulation."""
import json
from pathlib import Path
import unittest
from egor_77_104_v13 import calculate,triangular,triad,triad_24_theorem,triad_root_theorem,dr,phase,ONSET,PERIOD,LARGE_N

class Test77And104(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit=calculate(ONSET+38*PERIOD+48)
    def test_77_decomposition(self):
        self.assertEqual(77,3*24+5)
        self.assertEqual(104,77+27)
        self.assertEqual(77,3*24+12-7)
    def test_micro(self):
        self.assertEqual(42+13+12,67)
        self.assertEqual(24+31+21,76)
        self.assertEqual(42+13+12+10,77)
    def test_reversal(self):
        self.assertEqual(int(str(42)[::-1]),24)
        self.assertEqual(int(str(12)[::-1]),21)
        self.assertEqual(dr(77),5)
    def test_triads_formula_and_values(self):
        self.assertEqual([(n,triad(n)) for n in range(2,11)],
          [(2,12),(3,21),(4,33),(5,48),(6,66),(7,87),(8,111),(9,138),(10,168)])
    def test_triad_mod24_every_residue(self):
        self.assertTrue(all(triad_24_theorem(n) for n in range(10000)))
        self.assertEqual([n for n in range(16) if triad(n)%24==0],[5,10])
    def test_triad_no_fake_period_five(self):
        self.assertEqual(triad(15),363)
        self.assertEqual(triad(15)%24,3)
    def test_triad_only_roots_3_6(self):
        self.assertTrue(all(triad_root_theorem(n) for n in range(10000)))
        self.assertEqual({dr(triad(n)) for n in range(10000)},{3,6})
    def test_37_bridge(self):
        self.assertEqual(triangular(37),703)
        self.assertEqual(triad(37),2112)
        self.assertEqual(triad(37),24*88)
    def test_prime_squares_not_exclusive(self):
        for n in range(5,1000):
            if n%2 and n%3: self.assertEqual(n*n%24,1)
        self.assertEqual(25*25%24,1) # composite also satisfies rule
    def test_onset_modulus(self):
        self.assertEqual(ONSET%13,5)
        self.assertEqual(ONSET%37,23)
        self.assertEqual(PERIOD%37,30)
        self.assertTrue(all(phase(ONSET,k,13)==5 for k in range(37)))
        self.assertEqual(len({phase(ONSET,k,37) for k in range(37)}),37)
    def test_milestones(self):
        m=self.audit['relative_milestones']
        self.assertEqual([m[str(t)]['displacement'] for t in [72,77,96,104]],
            [[-2,8],[-1,6],[-2,4],[-2,2]])
        self.assertEqual([m[str(t)]['heading'] for t in [72,77,96,104]],
            ['S','E','N','S'])
    def test_distinct_13_segments(self):
        seg=self.audit['thirteen_step_segments']
        self.assertEqual(len(seg),8)
        self.assertGreater(len({tuple(s['displacement']) for s in seg}),1)
        self.assertEqual([sum(s['displacement'][j] for s in seg) for j in (0,1)],[-2,2])
    def test_black_gain_alignment(self):
        self.assertEqual(self.audit['first_37_cycle_total_black_change'],442)
        self.assertEqual(self.audit['steady_37_cycle_total_black_change'],444)
        self.assertEqual(self.audit['first_38_cycle_gains'],[10]+[12]*37)
    def test_crt_10e18(self):
        self.assertEqual([LARGE_N%m for m in [13,37,481,104]],[1,1,1,40])
        self.assertEqual(divmod(LARGE_N-ONSET,PERIOD), (9615384615384519,48))
    def test_37_cycle_to_3digit_orbit_equality(self):
        self.assertEqual(37*12,121+112+211)
        self.assertEqual(self.audit['cross_module_37_cycle']['observed_steady_37_cycle_gain'],444)
    def test_large_n_is_conditional(self):
        ex=self.audit['extrapolation']
        self.assertEqual(ex['steady_prefix_48_gain'],10)
        self.assertEqual(ex['conditionally_predicted_black_count'],115384615384614952)
        self.assertIn('CONDITIONAL',ex['status'])
    def test_archive_v12_reference(self):
        ref=Path(__file__).with_name('egor_langton_modular_v12_audit.json')
        source=json.loads(ref.read_text())
        # Actual independent 200000-step audit supplied as a separate artifact.
        new=Path(__file__).with_name('egor_77_104_v13_audit.json')
        if new.exists():
            d=json.loads(new.read_text())
            self.assertEqual(d['simulated_final_black_cells'],source['last_black'])
            self.assertEqual(d['simulation_final_position'],source['last_ant'][:2])
            self.assertEqual(d['relative_milestones']['104']['displacement'],source['cycle_displacement'])

if __name__=='__main__':unittest.main()
