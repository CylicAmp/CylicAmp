"""Regression and adversarial tests for the recursive research protocol."""
import json
import tempfile
import unittest
from pathlib import Path
import igor_recursive_protocol_v19 as m

class RecursiveProtocolTests(unittest.TestCase):
    def test_general_closed_form(self):
        for mod in range(2,251):
            self.assertEqual(m.proved_triangular_period(mod),
                             m.smallest_period([m.triangular(n)%mod
                                for n in range(1,4*mod+5)],2*mod))

    def test_triangular_periods_are_minimal(self):
        for modulus in range(2,49):
            with self.subTest(modulus=modulus):
                row=m.analyze_triangular(modulus)
                self.assertEqual(row['grade'],'PROVED')
                p=row['period']
                self.assertTrue(all(m.triangular(n)%modulus==m.triangular(n+p)%modulus
                      for n in range(1,3*modulus+23)))
                self.assertTrue(row['certificate']['all_shorter_periods_refuted_by_coefficients'])

    def test_fibonacci_period_certificates(self):
        for modulus in range(2,37):
            with self.subTest(modulus=modulus):
                row=m.analyze_fib_cubic(modulus)
                self.assertEqual(row['grade'],'PROVED')
                self.assertFalse(row['counterexamples'])
                self.assertEqual(m.pisano(modulus)%row['period'],0)

    def test_fast_doubling_vs_iterative(self):
        for mod in (2,3,5,7,8,9,10,16,24,31):
            xs=m.fib_cubic_iterative(mod,200)
            self.assertEqual(xs,[m.fib_cubic_mod(n,mod) for n in range(1,201)])

    def test_cyclic_all_small_blocks(self):
        import random
        rng=random.Random(17)
        for base in range(3,17):
            for width in (1,2,3):
                row=m.analyze_cyclic_blocks(base,width,rng)
                self.assertEqual(row['grade'],'PROVED')
                self.assertEqual(row['mean_integral_for_all_integer_blocks'],pow(base,width,3)==1)

    def test_balancing_cross_radix(self):
        for base in range(3,11):
            row=m.analyze_balancing(base)
            self.assertEqual(row['grade'],'FINITE_VERIFIED')
            self.assertEqual(row['training_points'],base**3)
            self.assertEqual(row['heldout_points'],(base+1)**3)

    def test_counterexample_is_real(self):
        x=m.analyze_counterexample('triangular_five_period',28)
        self.assertEqual(x['grade'],'REJECTED')
        self.assertEqual(x['counterexamples'][0],{'n':1,'left':6,'right':10})
        y=m.analyze_counterexample('fibonacci_universal_six',31)
        self.assertEqual(y['grade'],'REJECTED')
        self.assertGreaterEqual(y['counterexamples'][0]['n'],1)
        z=m.analyze_counterexample('cyclic_mean_always_integral',3)
        self.assertEqual(z['grade'],'REJECTED')
        self.assertEqual(z['counterexamples'][0]['remainder_mod3'],1)

    def test_reproducible_choices(self):
        # Do not include wall-clock durations in stable deterministic choices.
        a=m.run(rounds=12,seed=20300101)
        b=m.run(rounds=12,seed=20300101)
        ka=[(x['key'],x['grade'],x['novelty']) for x in a['rounds']]
        kb=[(x['key'],x['grade'],x['novelty']) for x in b['rounds']]
        self.assertEqual(ka,kb)
        self.assertEqual(sum(a['summary'][k] for k in ('proof_certificates','finite_verified',
                'rejected','execution_failures')),12)

    def test_saved_policy_continues_without_repeating_parameters(self):
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'ledger.json'
            first=m.run(rounds=8,seed=2043,ledger_path=path)
            second=m.run(rounds=8,seed=2043,ledger_path=path)
            self.assertIsNotNone(second['prior_ledger_sha256'])
            self.assertTrue(sum(x['attempts'] for x in second['policy'].values())==16)
            self.assertTrue(all(x['key'] not in {y['key'] for y in first['rounds']}
                         for x in second['rounds'] if x['domain']!='ant_parity_mask'))
            ledger=json.loads(path.read_text())
            self.assertEqual(len(ledger['observations']),2)
            self.assertEqual(sum(z['attempts'] for z in ledger['policy_totals'].values()),16)

    def test_invalid_inputs_rejected(self):
        for k in (0,101,-5):
            with self.assertRaises(ValueError):m.run(rounds=k)
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'ledger.json'
            p.write_text('{"schema":"invalid"}')
            with self.assertRaises(ValueError):m.run(ledger_path=p)

if __name__=='__main__':unittest.main()
