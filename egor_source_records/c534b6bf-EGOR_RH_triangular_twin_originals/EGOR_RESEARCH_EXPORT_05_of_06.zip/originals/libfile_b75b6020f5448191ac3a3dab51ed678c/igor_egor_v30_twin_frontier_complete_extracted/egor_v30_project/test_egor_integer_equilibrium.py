import json, itertools, tempfile, unittest
from pathlib import Path
import egor_integer_equilibrium as e
import egor_v06

ROOT=Path(__file__).parent

class TestIntegerEquilibrium(unittest.TestCase):
    def test_211_equal_tail_fold(self):
        d=e.classify((2,1,1))
        self.assertEqual(d['sum'],4)
        self.assertEqual(d['minimum_external_addition']['added_units'],2)
        self.assertEqual(d['minimum_external_addition']['target'],[2,2,2])
        self.assertEqual(d['direct_pair_merges'][0]['result'],[2,2])
        self.assertTrue(d['direct_equal_tail_fold'])
        self.assertFalse(d['three_equal_via_internal_transfers'])
    def test_321_both_balances(self):
        d=e.classify((3,2,1))
        self.assertEqual(d['closed_nearest_integer_balance']['target'],[2,2,2])
        self.assertEqual(d['direct_pair_merges'][0]['result'],[3,3])
        self.assertEqual(d['closed_nearest_integer_balance']['total_unit_transfers'],1)
    def test_431_correction(self):
        d=e.classify((4,3,1))
        self.assertEqual(d['sum'],8)
        self.assertEqual(d['minimum_external_addition']['added_units'],1)
        self.assertTrue(d['direct_equal_tail_fold'])
        self.assertEqual(d['direct_pair_merges'][0]['result'],[4,4])
        self.assertFalse(d['three_equal_via_internal_transfers'])
    def test_122_cannot_directly_pair(self):
        d=e.classify((1,2,2))
        self.assertEqual(d['sum'],5)
        self.assertFalse(d['direct_equal_pair_possible'])
        self.assertFalse(d['equal_pair_after_transfers_possible'])
        self.assertEqual(d['minimum_external_addition']['added_units'],1)
        self.assertEqual(d['closed_nearest_integer_balance']['total_unit_transfers'],0)
    def test_323_pair_needs_transfer(self):
        d=e.classify((3,2,3))
        self.assertEqual(d['sum'],8)
        self.assertFalse(d['direct_equal_pair_possible'])
        self.assertTrue(d['equal_pair_after_transfers_possible'])
        self.assertEqual(d['equal_pair_after_transfers']['total_unit_transfers'],1)
        self.assertEqual(d['equal_pair_after_transfers']['target_pair'],[4,4])
    def test_123_original_balancing(self):
        d=e.classify((1,2,3))
        self.assertEqual(d['closed_nearest_integer_balance']['target'],[2,2,2])
        self.assertEqual(d['closed_nearest_integer_balance']['total_unit_transfers'],1)
    def test_100_low_sum(self):
        d=e.classify((1,0,0))
        self.assertEqual(d['sum'],1)
        self.assertEqual(d['minimum_external_addition']['target'],[1,1,1])
        self.assertEqual(d['minimum_external_addition']['added_units'],2)
    def test_999_ceiling(self):
        d=e.classify((9,9,9))
        self.assertEqual(d['sum'],27)
        self.assertEqual(d['minimum_external_addition']['added_units'],0)
    def test_sandwich_roots(self):
        sands=[e.sandwich(i) for i in range(1,10)]
        self.assertEqual([x['decimal_label'] for x in sands],[101,211,321,431,541,651,761,871,981])
        self.assertEqual([x['digital_root'] for x in sands],[2,4,6,8,1,3,5,7,9])
        self.assertEqual([x['three_equal_via_internal_transfers'] for x in sands],
                         [False,False,True,False,False,True,False,False,True])
        self.assertTrue(all(x['direct_equal_tail_fold'] for x in sands))
    def test_all_900_exact_counts(self):
        rows=e.decimal_records()
        self.assertEqual(e.summary(rows),{'both_three_equal_and_direct_tail':21,
             'direct_equal_pair':126,'direct_equal_tail':54,'even_total':450,
             'external_add_0':300,'external_add_1':300,'external_add_2':300,
             'remainder_0':300,'remainder_1':300,'remainder_2':300,'total':900})
    def test_record_independent_verifier_all(self):
        self.assertTrue(all(e.check_record_independent(r) for r in e.decimal_records()))
    def test_transfer_conserves_all(self):
        for x in itertools.product(range(6),repeat=3):
            record=e.classify(x)
            target=record['closed_nearest_integer_balance']['target']
            self.assertEqual(sum(target),sum(x))
            cur=list(x)
            for step in record['closed_nearest_integer_balance']['transfers']:
                cur[step['from_slot']]-=step['units']
                cur[step['to_slot']]+=step['units']
                self.assertEqual(cur,step['state_after'])
            self.assertEqual(cur,target)
    def test_addition_plan_all(self):
        for x in itertools.product(range(7),repeat=3):
            d=e.classify(x); p=d['minimum_external_addition']
            cur=list(x)
            for a in p['additions']:
                cur[a['slot']]+=a['units'];self.assertEqual(cur,a['state_after'])
            self.assertEqual(sum(cur),sum(x)+p['added_units'])
            for move in p['internal_transfers']:
                cur[move['from_slot']]-=move['units'];cur[move['to_slot']]+=move['units']
                self.assertEqual(cur,move['state_after'])
            self.assertEqual(cur,p['target'])
    def test_even_pair_construction_all(self):
        for x in itertools.product(range(7),repeat=3):
            d=e.classify(x);p=d['equal_pair_after_transfers']
            self.assertEqual(p is not None,sum(x)%2==0)
            if p:
                self.assertEqual(sum(p['premerge_state']),sum(x))
                i=p['singleton_slot'];j,k=p['pair_slots']
                self.assertEqual(p['premerge_state'][i],p['premerge_state'][j]+p['premerge_state'][k])
    def test_big_twin_midpoint_uses_same_operator(self):
        d=e.classify((2969,2970,2971))
        self.assertEqual(d['closed_nearest_integer_balance']['target'],[2970]*3)
        self.assertEqual(d['closed_nearest_integer_balance']['total_unit_transfers'],1)
    def test_reject_invalid(self):
        for bad in [(-1,2,3), (1,2), (1,2,3,4), (True,1,1),(1.5,2,3)]:
            with self.assertRaises(ValueError): e.classify(bad)
    def test_csv_and_json_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)
            e.save(d/'out.json',d/'table.csv')
            self.assertEqual(e.verify(d/'out.json')['status'],'PASS')
            self.assertEqual(len((d/'table.csv').read_text().splitlines()),901)
    def test_tampered_json_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'out.json';e.save(p)
            v=json.loads(p.read_text());v['payload']['records'][0]['sum']=0
            p.write_text(json.dumps(v))
            with self.assertRaises(AssertionError):e.verify(p)
    def test_coordinator(self):
        self.assertEqual(egor_v06.verify(ROOT)['status'],'PASS')
    def test_coordinator_tamper(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'a.json';egor_v06.save(ROOT,path)
            v=json.loads(path.read_text());v['payload']['v06_new_links_total']=0
            path.write_text(json.dumps(v))
            with self.assertRaises(AssertionError):egor_v06.verify(ROOT,path)

if __name__=='__main__':unittest.main()
