"""Independent tests for v0.22 modular quotient / evidence gating."""
import itertools
import json
import tempfile
import unittest
from pathlib import Path
import igor_novelty_gate_v22 as v
import igor_recursive_novelty_v22 as adapt

class GaugeTests(unittest.TestCase):
    def test_difference_invariant_under_global_shift(self):
        for m in (2,3,5,9):
            for word in itertools.product(range(m),repeat=3):
                for r in range(m):self.assertEqual(v.differences(word,m),v.differences(v.shift(word,r,m),m))
    def test_quotient_is_exact(self):
        for m in (2,4,9):
            for word in itertools.product(range(m),repeat=3):
                d=v.differences(word,m)
                recovered=v.integrate(d,m)
                self.assertEqual(v.differences(recovered,m),d)
                self.assertIn(word, [v.shift(recovered,r,m) for r in range(m)])
    def test_rotation_equivariance(self):
        for m in (2,5,9):
            for word in itertools.product(range(m),repeat=3):
                self.assertEqual(v.differences(v.rotate(word),m),v.rotate(v.differences(word,m)))
    def test_reflection_equivariance(self):
        for m in (2,5,9):
            for word in itertools.product(range(m),repeat=3):
                d=v.differences(word,m)
                self.assertEqual(v.differences(tuple(reversed(word)),m),v.rotate(v.reflected(d,m),1))
    def test_dihedral_formula_vs_enumeration(self):
        for m in (2,3,4,5,9):
            for n in range(1,5):
                cyc,di,_,_=v.burnside_counts(m,n)
                self.assertEqual(cyc,len(v.enumerate_difference_classes(m,n,False)))
                self.assertEqual(di,len(v.enumerate_difference_classes(m,n,True)))
    def test_independent_words(self):
        for m in (2,3,5):
            for n in range(1,5):
                c,d,_,_=v.burnside_counts(m,n)
                self.assertEqual(c,len(v.enumerate_words(m,n,False)))
                self.assertEqual(d,len(v.enumerate_words(m,n,True)))
    def test_77_direct_calculation(self):
        c,d,rot,refl=v.burnside_counts(5,5)
        self.assertEqual((c,d,rot,refl),(129,77,3225,625))
        self.assertEqual(len(v.enumerate_difference_classes(5,5,True)),77)
    def test_9_symbol_previous_exact_counts(self):
        self.assertEqual(v.burnside_counts(9,3)[:2],(29,19))
        self.assertEqual(v.burnside_counts(9,4)[:2],(185,115))
        self.assertEqual(v.burnside_counts(9,5)[:2],(1313,697))
    def test_naive_halving_is_false(self):
        self.assertEqual(v.burnside_counts(9,2)[:2],(5,5))
        self.assertNotEqual(v.burnside_counts(9,3)[1],v.burnside_counts(9,3)[0]//2)
    def test_bad_differences_rejected(self):
        for inp in ((1,1,1),(0,1),(-1,1),(9,0)):
            with self.assertRaises(ValueError):v.integrate(inp,9)
    def test_bad_words_rejected(self):
        for w in ((),(0,9),(3,-1)):
            with self.assertRaises(ValueError):v.differences(w,9)

class NoveltyTests(unittest.TestCase):
    def test_proved_is_not_new_to_humanity(self):
        row=v.classify('orbit_difference_gauge','PROVED',set())
        self.assertEqual(row['math_status'],'PROVED')
        self.assertEqual(row['internal_newness'],'NEW_TO_EGOR')
        self.assertFalse(row['may_claim_first_discovery'])
        self.assertEqual(row['public_originality'],'UNDETERMINED')
    def test_known_104_prior_art_is_specific(self):
        c=v.classify('langton_104_gain12','PROVED',{'langton_104_gain12'})
        self.assertEqual(c['literature_status'],'PRIOR_ART_FOUND')
    def test_unknown_query_is_not_certificate(self):
        c=v.classify('C5xD5_77','PROVED',set())
        self.assertEqual(c['literature_status'],'LIMITED_SEARCH_NO_EXACT_MATCH')
        self.assertFalse(c['may_claim_first_discovery'])
    def test_v20_history_regraded(self):
        inp=Path(__file__).with_name('igor_v20_state.json')
        r=adapt.replay_previous(inp)
        self.assertEqual(r['source_rounds'],36)
        self.assertEqual(r['events_available'],36)
        self.assertEqual(r['old_internal_new'],31)
        self.assertEqual(r['first_discovery_claims'],0)
        p=adapt.novelty_rewards(r)
        self.assertEqual(set(p['old_average_rewards']),set(adapt.FAMILY_PRIOR_ART))
        self.assertLess(p['novelty_adjusted_rewards']['fibonacci_cubic'],p['old_average_rewards']['fibonacci_cubic'])
    def test_audit_all_math_pass(self):
        x=v.discover(5)
        self.assertEqual(len(x['records']),40)
        self.assertEqual(x['interesting_counts']['dihedral_77_parameters'],[[5,5]])
        self.assertEqual(x['interesting_counts']['m9_D_by_length'],[1,5,19,115,697])
        self.assertTrue(all(not x['may_claim_first_discovery'] for x in x['claims']))

if __name__=='__main__':unittest.main()

class ActiveNoveltyLoopTests(unittest.TestCase):
    def test_novelty_selector_prioritizes_unresolved_claims(self):
        import igor_productive_recursive_v20 as v20
        st=v20.new_state(20261009,35,12)
        pools=v20.parameter_pools(20261009,35,12)
        self.assertEqual(adapt.select_novelty_domain(st,pools),'ant_parity_mask')
    def test_two_actual_generations_are_consistent(self):
        import igor_productive_recursive_v20 as v20
        root=Path(__file__).parent
        s=v20.verify_state(json.loads((root/'igor_v22_future_state.json').read_text()))
        g1=json.loads((root/'igor_v22_generation1.json').read_text())
        g2=json.loads((root/'igor_v22_generation2.json').read_text())
        self.assertEqual((g1['new_rounds'],g1['total_rounds']),(8,8))
        self.assertEqual((g2['new_rounds'],g2['total_rounds']),(8,16))
        self.assertEqual(s['rounds_total'],16)
        self.assertEqual(g2['checkpoint_sha256'],s['content_sha256'])
        self.assertEqual(len(s['v22_novelty_events']),16)
        self.assertTrue(all(e['public_originality']=='UNDETERMINED' and
                            not e['first_discovery_claim_allowed']
                            for e in s['v22_novelty_events']))
