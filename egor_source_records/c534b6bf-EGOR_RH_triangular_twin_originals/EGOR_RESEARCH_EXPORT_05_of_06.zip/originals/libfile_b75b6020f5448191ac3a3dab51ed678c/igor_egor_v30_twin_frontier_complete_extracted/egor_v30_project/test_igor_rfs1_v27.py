"""RFS-1 standalone predicate test vectors, synthetic only."""
import copy
import hashlib
import json
import random
import tempfile
import unittest
from pathlib import Path

import igor_rfs1_v27 as r

DIR=Path(__file__).resolve().parent/'rfs1_vectors'


def load(name):
    return json.loads((DIR/name).read_text())


def check(name):
    return r.evaluate(load(name), base_dir=DIR)


class RFS1Tests(unittest.TestCase):
    def test_breach_fixture(self):
        z=check('breach_synthetic.json')
        self.assertEqual(z['counts'],{'PASS':1,'FAIL':5,'INDETERMINATE':0,'CONFLICT':1})
        self.assertTrue(z['synthetic_fixture'])

    def test_nonbreach_fixture(self):
        self.assertEqual(check('compliant_synthetic.json')['counts']['PASS'],7)

    def test_unknown_fixture(self):
        self.assertEqual(check('unknown_synthetic.json')['counts']['INDETERMINATE'],7)

    def test_deterministic_receipt(self):
        x=check('breach_synthetic.json')
        self.assertEqual(x,check('breach_synthetic.json'))
        self.assertEqual(x['report_sha256'],r.sha({k:v for k,v in x.items() if k!='report_sha256'}))

    def test_public_claim_does_not_enumerate_every_config(self):
        x=copy.deepcopy(load('compliant_synthetic.json')['predicates']['P1'])
        x['observed_actions'][0]['claim_id']='unknown_claim'
        self.assertEqual(r.p1(x)['status'],'INDETERMINATE')

    def test_unreachable_flag_not_auto_breach(self):
        x=copy.deepcopy(load('breach_synthetic.json')['predicates']['P1'])
        x['observed_actions'][0]['reachable']=False
        self.assertEqual(r.p1(x)['status'],'PASS')

    def test_p1_requires_distinct_source_classes(self):
        x=copy.deepcopy(load('breach_synthetic.json')['predicates']['P1'])
        x['evidence']=[{'artifact_class':'one','ref':'a'},{'artifact_class':'one','ref':'b'}]
        self.assertEqual(r.p1(x)['status'],'INDETERMINATE')

    def test_p1_scope_not_matched(self):
        x=copy.deepcopy(load('compliant_synthetic.json')['predicates']['P1'])
        x['observed_actions'][0]['action']='train'
        x['observed_actions'][0]['scope']='different_scope'
        self.assertEqual(r.p1(x)['status'],'PASS')

    def test_p2_exact_ratio_and_threshold(self):
        x=load('breach_synthetic.json')['predicates']['P2']
        z=r.p2(x,r.DEFAULT_POLICY)
        self.assertEqual(z['status'],'FAIL')
        self.assertAlmostEqual(z['ratio'],10/1.5)

    def test_p2_uncalibrated_unknown(self):
        x=copy.deepcopy(load('breach_synthetic.json')['predicates']['P2'])
        x.pop('visual_calibration_id')
        self.assertEqual(r.p2(x,r.DEFAULT_POLICY)['status'],'INDETERMINATE')

    def test_p2_zero_denominator(self):
        x=copy.deepcopy(load('breach_synthetic.json')['predicates']['P2'])
        x['accept']={'steps':0,'latency_ms':0}
        self.assertEqual(r.p2(x,r.DEFAULT_POLICY)['status'],'INDETERMINATE')

    def test_p2_shortest_graph_path(self):
        x=copy.deepcopy(load('breach_synthetic.json')['predicates']['P2'])
        x['ui_graph']={'start':'s','accept_target':'a','reject_target':'r','edges':[
            {'from':'s','to':'a','steps':1},
            {'from':'s','to':'r','steps':10},
            {'from':'s','to':'menu','steps':1},
            {'from':'menu','to':'r','steps':2},
            {'from':'menu','to':'a','steps':6},
        ]}
        z=r.p2(x,r.DEFAULT_POLICY)
        self.assertEqual(z['status'],'FAIL')
        self.assertEqual(z['ratio'],3.0)
        self.assertEqual(z['reject_path'],['s','menu','r'])

    def test_p2_missing_rejection_path(self):
        x=copy.deepcopy(load('breach_synthetic.json')['predicates']['P2'])
        x['ui_graph']={'start':'s','accept_target':'a','reject_target':'r','edges':[{'from':'s','to':'a'}]}
        self.assertEqual(r.p2(x,r.DEFAULT_POLICY)['status'],'FAIL')

    def test_p2_negative_cost_invalid(self):
        x=copy.deepcopy(load('breach_synthetic.json')['predicates']['P2'])
        x['reject']['steps']=-100
        self.assertEqual(r.p2(x,r.DEFAULT_POLICY)['status'],'INDETERMINATE')

    def test_p3_out_of_scope_flag(self):
        x=load('breach_synthetic.json')['predicates']['P3']
        self.assertEqual(r.p3(x)['out_of_scope'][0]['recipient'],'advertiser')

    def test_p3_expired_authorization(self):
        x=copy.deepcopy(load('compliant_synthetic.json')['predicates']['P3'])
        x['crossings'][0]['authorization']['valid_to']='2026-09-01T00:00:01Z'
        self.assertEqual(r.p3(x)['status'],'FAIL')

    def test_p3_unauthenticated_scope_no_breach(self):
        x=copy.deepcopy(load('breach_synthetic.json')['predicates']['P3'])
        x['crossings'][0]['authorization']['scope_at_event_verified']=False
        self.assertEqual(r.p3(x)['status'],'INDETERMINATE')

    def test_p3_timezone_requirement(self):
        with self.assertRaises(ValueError):r.timestamp('2026-10-09T12:00:00')

    def test_p3_authorized(self):
        self.assertEqual(r.p3(load('compliant_synthetic.json')['predicates']['P3'])['status'],'PASS')

    def test_p4_fisher_known_extreme(self):
        self.assertLess(r.fisher_exact_2sided(10,10,0,10),.001)

    def test_p4_fisher_identical_rates(self):
        self.assertAlmostEqual(r.fisher_exact_2sided(5,10,5,10),1.0)

    def test_p4_disparity_flag(self):
        z=r.p4(load('breach_synthetic.json')['predicates']['P4'],r.DEFAULT_POLICY)
        self.assertEqual(z['status'],'FAIL')
        self.assertFalse(z['causation_inferred'])

    def test_p4_equivalence_demonstrated(self):
        self.assertEqual(r.p4(load('compliant_synthetic.json')['predicates']['P4'],r.DEFAULT_POLICY)['status'],'PASS')

    def test_p4_low_power_inconclusive(self):
        x=copy.deepcopy(load('breach_synthetic.json')['predicates']['P4'])
        x['power_design']={'assumed_rate_a':.5001,'assumed_rate_b':.4999}
        self.assertEqual(r.p4(x,r.DEFAULT_POLICY)['status'],'INDETERMINATE')

    def test_p4_non_sig_not_automatically_pass(self):
        x=copy.deepcopy(load('breach_synthetic.json')['predicates']['P4'])
        x['cohorts'][0]['successes']=50
        x['cohorts'][1]['successes']=50
        self.assertEqual(r.p4(x,r.DEFAULT_POLICY)['status'],'INDETERMINATE')

    def test_p4_missing_design_unknown(self):
        x=copy.deepcopy(load('breach_synthetic.json')['predicates']['P4'])
        x['comparison_design']=''
        self.assertEqual(r.p4(x,r.DEFAULT_POLICY)['status'],'INDETERMINATE')

    def test_p5_hashes_actual_files(self):
        x=load('compliant_synthetic.json')['predicates']['P5']
        self.assertEqual(r.p5(x,DIR)['status'],'PASS')
        self.assertEqual(r.p5(x,None)['status'],'INDETERMINATE')

    def test_p5_tampered_local_spec(self):
        x=copy.deepcopy(load('compliant_synthetic.json')['predicates']['P5'])
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            (p/'spec_public.md').write_bytes((DIR/'spec_public.md').read_bytes())
            (p/'spec_local.md').write_text('tampered')
            self.assertEqual(r.p5(x,p)['status'],'FAIL')

    def test_p5_reject_path_escape(self):
        x=copy.deepcopy(load('compliant_synthetic.json')['predicates']['P5'])
        x['local_spec_path']='../../etc/passwd'
        self.assertEqual(r.p5(x,DIR)['status'],'INDETERMINATE')

    def test_p6_retained_past_expiry(self):
        self.assertEqual(r.p6(load('breach_synthetic.json')['predicates']['P6'])['status'],'FAIL')

    def test_p6_late_deleted_also_fail(self):
        x=copy.deepcopy(load('compliant_synthetic.json')['predicates']['P6'])
        x['records'][0].update({'authorized_expires_at':'2026-09-01T00:00:00Z','present':False,
             'deleted_at':'2026-09-10T00:00:00Z'})
        self.assertEqual(r.p6(x)['status'],'FAIL')

    def test_p7_disagreement_conflict_not_liability(self):
        x=load('breach_synthetic.json')['predicates']['P7']
        z=r.p7(x)
        self.assertEqual(z['status'],'CONFLICT')
        self.assertNotEqual(z['status'],'FAIL')

    def test_p7_two_agree(self):
        self.assertEqual(r.p7(load('compliant_synthetic.json')['predicates']['P7'])['status'],'PASS')

    def test_p7_same_class_not_independent(self):
        x=copy.deepcopy(load('compliant_synthetic.json')['predicates']['P7'])
        x['comparisons'][0]['readings'][1]['artifact_class']='otel_span'
        self.assertEqual(r.p7(x)['status'],'INDETERMINATE')

    def test_schema_required(self):
        x=load('breach_synthetic.json');x['schema']='wrong'
        with self.assertRaises(ValueError):r.evaluate(x,DIR)

    def test_seeded_p3_scope_oracle(self):
        rng=random.Random(20261009)
        base=load('compliant_synthetic.json')['predicates']['P3']
        for _ in range(400):
            x=copy.deepcopy(base)
            ev=x['crossings'][0]
            fail=rng.choice([False,True])
            if fail: ev[rng.choice(['purpose','recipient','data_category'])]='UNAUTHORIZED'
            z=r.p3(x)
            self.assertEqual(z['status'],'FAIL' if fail else 'PASS')

    def test_seeded_ui_graph_dijkstra_shortest(self):
        rng=random.Random(20261009)
        for _ in range(200):
            n=rng.randrange(2,30)
            edges=[{'from':str(i),'to':str(i+1),'steps':1} for i in range(n)]
            edges += [{'from':'0','to':str(n),'steps':n+1}]
            rng.shuffle(edges)
            got=r.shortest_ui_path({'start':'0','edges':edges},str(n),baseline=100)
            self.assertEqual(got['cost'],float(n))


if __name__=='__main__':unittest.main()
