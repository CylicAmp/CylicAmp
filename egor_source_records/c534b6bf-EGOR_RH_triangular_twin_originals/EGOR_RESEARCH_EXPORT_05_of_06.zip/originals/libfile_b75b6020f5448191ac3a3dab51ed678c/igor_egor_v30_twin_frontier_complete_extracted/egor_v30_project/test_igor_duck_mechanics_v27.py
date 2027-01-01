"""Egor DUCK mechanism regression and falsifiability checks."""
import json
import unittest
from collections import Counter
from pathlib import Path

import igor_duck_mechanics_v27 as m


class DuckMechanicsTests(unittest.TestCase):
    def test_privacy_two_paths(self):
        paths=m.paths(m.PRIVACY)
        self.assertEqual(len(paths),2)
        self.assertIn(['enroll','default_setting','data_processed'],paths)

    def test_disclosure_shortening_cannot_alone_block_default_path(self):
        short=m.paths(m.PRIVACY,blocked=[('reading_cost','notice_skipped')])
        self.assertEqual(short,[['enroll','default_setting','data_processed']])

    def test_gate_only_does_not_block_default_path(self):
        left=m.paths(m.PRIVACY,blocked=[('accept_terms','data_processed')])
        self.assertEqual(left,[['enroll','default_setting','data_processed']])

    def test_default_off_alone_leaves_terms_path(self):
        left=m.paths(m.PRIVACY,blocked=[('default_setting','data_processed')])
        self.assertEqual(len(left),1)
        self.assertIn('material_term_missed',left[0])

    def test_minimum_cut_two_edges(self):
        cuts=m.minimal_actionable_cuts(m.PRIVACY)
        self.assertEqual(len(cuts),2)
        self.assertTrue(all(len(x)==2 for x in cuts))
        for cut in cuts:self.assertEqual(m.paths(m.PRIVACY,blocked=cut),[])

    def test_waterfowl_lacey_does_not_protect_habitat_path(self):
        paths=m.paths(m.WATERFOWL,start='wetland_drainage',end='population_pressure',
                      blocked=[('unlawful_take','interstate_trade')])
        self.assertEqual(paths,[['wetland_drainage','habitat_loss','population_pressure']])

    def test_waterfowl_controls_distinguish_funding_from_prohibition(self):
        self.assertEqual(m.WATERFOWL.controls['Duck_stamp_1934']['type'],'FINANCES_MITIGATION')
        self.assertEqual(m.WATERFOWL.controls['MBTA_1918']['type'],'RESTRICTS_CONDUCT')

    def test_marginals_allow_any_covariance_sign(self):
        x=m.fraction_joint_bounds(.74,.98)
        self.assertEqual((x['joint_min'],x['joint_max']),(.72,.74))
        self.assertLess(x['covariance_min'],0)
        self.assertGreater(x['covariance_max'],0)
        self.assertFalse(x['identified_positive_association'])

    def test_invalid_marginals_rejected(self):
        with self.assertRaises(ValueError):m.fraction_joint_bounds(1.1,.2)

    def test_duck_test_does_not_infer_motive(self):
        sig=m.duck_signature({'a':'OBSERVED','b':'OBSERVED','c':'OBSERVED','d':'UNKNOWN'})
        self.assertEqual(sig['label'],'BEHAVIORALLY_CONSISTENT')
        self.assertFalse(sig['intent_inferred'])
        self.assertFalse(sig['legal_violation_inferred'])

    def test_duck_test_missing_evidence_unknown_not_false(self):
        sig=m.duck_signature({'a':'OBSERVED','b':'OBSERVED','c':'UNKNOWN','d':'UNKNOWN'})
        self.assertEqual(sig['label'],'INSUFFICIENT')
        self.assertEqual(sig['max_fraction'],1.0)

    def test_reproducible_seeded_run(self):
        self.assertEqual(m.run(seed=17,rounds=20),m.run(seed=17,rounds=20))
        self.assertEqual(len(m.run(seed=17,rounds=20)['recursion']),20)

    def test_bounded_exhaustion(self):
        r=m.run(seed=17,rounds=500)
        self.assertTrue(r['exhausted'])
        self.assertEqual(r['rounds'],36)
        self.assertTrue(all(e['status']=='TEST_PLAN_NOT_EXECUTED' for e in r['recursion']))

    def test_no_unfounded_liability_claim(self):
        r=m.run(rounds=50)
        self.assertFalse(r['duck_test_example']['legal_violation_inferred'])
        self.assertTrue(all(not ev['intent_required_to_examine_mechanism'] for ev in r['recursion']))

    def test_source_registry(self):
        for claim in m.decompose_claims():
            self.assertTrue(all(ref in m.SOURCE for ref in claim['sources']))

    def test_external_case_support(self):
        sample={'name':'test','description':'small hypothesis','start':'a','end':'c',
            'links':[{'source':'a','target':'b','status':'PROPOSED_MECHANISM'},
                     {'source':'b','target':'c','status':'NOT_ESTABLISHED'}],
            'actionable_edges':[['b','c']]}
        case=m.case_from_dict(sample)
        self.assertEqual(len(m.paths(case)),1)
        self.assertEqual(m.minimal_actionable_cuts(case),[[['b','c']]])
        self.assertIn('test',m.run(rounds=50,custom_case=case)['mechanics'])

    def test_reject_unknown_status(self):
        with self.assertRaises(ValueError):m.Link('a','b','PROVED', 'not true')

    def test_external_case_invalid_cut_rejected(self):
        with self.assertRaises(ValueError):m.case_from_dict({'name':'a','description':'',
              'start':'a','end':'b','links':[], 'actionable_edges':[['a','b']]})

    def test_cycle_has_finite_simple_paths(self):
        case=m.Case('cyclic','not a causal proof',(m.Link('a','b','PROPOSED_MECHANISM',''),
            m.Link('b','a','PROPOSED_MECHANISM',''),m.Link('b','c','PROPOSED_MECHANISM','')),
            {},'a','c',())
        self.assertEqual(m.paths(case),[['a','b','c']])

    def test_untested_edges_are_not_evidence(self):
        report=m.run(rounds=200)
        self.assertEqual(len(report['recursion']),36)
        self.assertIn('NOT_ESTABLISHED',report['mechanics']['privacy_notice']['edge_status_counts'])


if __name__=='__main__':unittest.main()
