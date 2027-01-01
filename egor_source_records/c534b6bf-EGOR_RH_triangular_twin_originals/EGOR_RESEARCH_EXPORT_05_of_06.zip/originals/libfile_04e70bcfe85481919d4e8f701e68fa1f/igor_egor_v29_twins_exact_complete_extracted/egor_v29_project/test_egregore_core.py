import copy
import json
import tempfile
import unittest
from pathlib import Path
from egregore_core import (N36,N37,STARTS,validate_n,dr,c_step,c_trace,grouped_fold,
    common_suffix,build,sha,save_report,verify,verify_events,write_edge_csv,add_review)

class EgregoreTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.p=build()
    def test_precise_widths(self):self.assertEqual((len(N36),len(N37)),(36,37))
    def test_positive_inputs(self):
        for x in ('0','0012','2.3','1e2','-5'):
            with self.assertRaises(ValueError):validate_n(x)
    def test_27(self):
        t=self.p['trajectories']['27'];self.assertEqual((t['steps'],int(t['peak'])),(111,9232))
    def test_704(self):
        t=self.p['trajectories']['704'];self.assertEqual((t['steps'],t['steps_to_2']),(20,19))
    def test_704_fold(self):self.assertEqual(self.p['decimal_group_folds']['704']['rows'],['704','74','11','2'])
    def test_source_zero_roots(self):self.assertEqual((self.p['trajectories']['number_36']['digit_root'],self.p['trajectories']['number_37']['digit_root']),(1,4))
    def test_36(self):
        t=self.p['trajectories']['number_36'];self.assertEqual((t['steps'],t['peak_step']),(737,5))
    def test_37(self):
        t=self.p['trajectories']['number_37'];self.assertEqual((t['steps'],t['peak_step']),(823,5))
    def test_36_37_join(self):self.assertEqual(self.p['shared_tails']['number_36|number_37']['first_shared_state'],'58')
    def test_27_704_join(self):self.assertEqual(self.p['shared_tails']['27|704']['first_shared_state'],'40')
    def test_36_704_join(self):self.assertEqual(self.p['shared_tails']['704|number_36']['first_shared_state'],'88')
    def test_37_704_join(self):self.assertEqual(self.p['shared_tails']['704|number_37']['first_shared_state'],'88')
    def test_matching_suffix_not_node(self):
        x=self.p['decimal_suffix_check']['number_37'];self.assertEqual(x,{'step_5_last_3':'704','exact_704_node':False})
    def test_fold_identity_all_4digit(self):
        for n in range(1,10000):
            f=grouped_fold(n);self.assertEqual(int(f['rows'][-1]),dr(n))
    def test_collatz_replay(self):
        for t in self.p['trajectories'].values():
            x=list(map(int,t['values']))
            self.assertTrue(all(c_step(a)==b for a,b in zip(x,x[1:])))
    def test_claims_fail_closed(self):
        statuses={v['id']:v['status'] for v in self.p['claims']}
        self.assertEqual((statuses['E003'],statuses['E004'],statuses['E005'],statuses['E006']),('REFUTED','REFUTED','UNPROVED','UNDEFINED'))
    def test_bounded(self):
        self.assertEqual(c_trace(27,max_steps=4)['status'],'BLOCKED_STEP_LIMIT')
        self.assertEqual(c_trace(65535,max_steps=100,max_bits=16)['status'],'BLOCKED_BIT_LIMIT')
    def test_tamper_digest(self):
        with tempfile.TemporaryDirectory() as d:
            record=save_report(self.p,Path(d)/'out.json')
            tampered=copy.deepcopy(record)
            tampered['payload']['trajectories']['704']['steps']=19
            with self.assertRaises(ValueError):verify(tampered)
    def test_tamper_rehash_still_fails(self):
        with tempfile.TemporaryDirectory() as d:
            record=save_report(self.p,Path(d)/'out.json')
            tampered=copy.deepcopy(record)
            tampered['payload']['trajectories']['704']['steps']=19
            tampered['payload_sha256']=sha(tampered['payload'])
            with self.assertRaisesRegex(ValueError,'rebuild'):verify(tampered)
    def test_event_chain(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/'out.json';log=Path(d)/'events.jsonl'
            record=save_report(self.p,out,log);self.assertEqual(verify_events(log,self.p)['events_verified'],len(self.p['typed_edges']))
            lines=log.read_text().splitlines();obj=json.loads(lines[0]);obj['edge']['to']='999';lines[0]=json.dumps(obj);log.write_text('\n'.join(lines)+'\n')
            with self.assertRaises(ValueError):verify_events(log,self.p)
    def test_review_governance(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/'audit.json';log=Path(d)/'review.jsonl';record=save_report(self.p,out)
            a=add_review(out,log,'E005','needs_evidence','No universal proof');self.assertEqual(a['index'],0)
            b=add_review(out,log,'E005','reject','No proof supplied');self.assertEqual(b['index'],1)
            self.assertEqual(len(log.read_text().splitlines()),2)
            self.assertEqual(verify(record)['status'],'VERIFIED_FINITE')
            with self.assertRaises(ValueError):add_review(out,log,'E999','reject','')
    def test_links_existing_genesis(self):
        from genesis_phase36_37digit_folding import fold_rows
        from genesis_phase37_macro_micro_collatz import collatz,dr as droot
        from genesis_three_number_engine import transfer
        self.assertEqual(collatz(13),40)
        self.assertEqual(droot(704),2)
        self.assertEqual(fold_rows((1,3,6))[-1],[10])
        self.assertEqual(transfer('123',2,0),(2,2,2))
    def test_edges(self):
        ops={e['operator'] for e in self.p['typed_edges']}
        self.assertTrue({'decimal_group_fold','collatz_odd_3n_plus_1','collatz_even_half'}.issubset(ops))
    def test_37_finishes(self):self.assertEqual(self.p['trajectories']['number_37']['values'][-1],'1')
    def test_all_edge_local_invariants(self):
        for e in self.p['typed_edges']:
            if e['operator']=='decimal_group_fold':self.assertEqual(int(e['to']),int(e['from'])//10+int(e['from'])%10)
    def test_first5_same_704_suffix(self):
        for name in ('number_36','number_37'):
            self.assertTrue(self.p['trajectories'][name]['values'][5].endswith('704'))
            self.assertNotIn('704',self.p['trajectories'][name]['values'])

if __name__=='__main__':unittest.main()
