"""Executable invariants for Igor's stack-safe recursive learning protocol."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import igor_productive_recursive_v20 as p


def fake_evaluator(domain, params, trial_seed, timeout_s, max_mib):
    key = f'{domain}:{p.digest(params)[:12]}'
    # Independently constructed positive and negative test outcomes.
    if domain == 'counterexample_hunt':
        return {'ok':True,'result':{
            'key':key,'domain':domain,'grade':'REJECTED',
            'hypothesis':'deliberately false for protocol unit testing',
            'counterexamples':[{'input':1,'actual':2,'predicted':3}],
            'certificate':{'type':'counterexample'}}}
    return {'ok':True,'result':{
        'key':key,'domain':domain,'grade':'PROVED',
        'hypothesis':'synthetic certified protocol input (unit test only)',
        'certificate':{'type':'unit_test_certificate'},'counterexamples':[]}}


class ProductiveRecursiveTests(unittest.TestCase):
    def test_candidate_pools_reproducible_and_finite(self):
        a=p.parameter_pools(12345, max_modulus=10,max_base=5)
        b=p.parameter_pools(12345, max_modulus=10,max_base=5)
        self.assertEqual(a,b)
        self.assertTrue(all(len(x)==len({p.canonical(z) for z in x}) for x in a.values()))
        self.assertGreater(sum(map(len,a.values())),20)

    def test_checkpoint_integrity_and_atomic_save(self):
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'state.json'
            s=p.new_state(4,10,5)
            p.atomic_json(f,s)
            self.assertEqual(p.verify_state(json.loads(f.read_text()))['master_seed'],4)
            altered=json.loads(f.read_text());altered['rounds_total']=333
            with self.assertRaisesRegex(ValueError,'integrity'):
                p.verify_state(altered)
            self.assertEqual(list(Path(tmp).glob('*.tmp-*')),[])

    def test_resume_equivalent_to_uninterrupted_run(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(p,'isolated_evaluate',fake_evaluator):
            x=Path(tmp)/'x.json';y=Path(tmp)/'y.json'
            config=dict(seed=20,max_modulus=8,max_base=4,max_events=5,max_claims=3,
                        emit_progress=False)
            one=p.run(steps=18,state_path=x,**config)
            p.run(steps=7,state_path=y,**config)
            second=p.run(steps=11,state_path=y,**config)
            a=json.loads(x.read_text());b=json.loads(y.read_text())
            self.assertEqual(one['rounds_total'],second['rounds_total'])
            self.assertEqual(a['cursors'],b['cursors'])
            self.assertEqual(a['policy'],b['policy'])
            self.assertEqual(a['totals'],b['totals'])
            self.assertEqual(a['history_chain_sha256'],b['history_chain_sha256'])
            self.assertLessEqual(len(a['recent_events']),5)
            self.assertLessEqual(len(a['claim_registry']),3)
            self.assertFalse(list(Path(tmp).glob('*.tmp-*')))

    def test_exhaustion_stops_forever_instead_of_spinning(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(p,'isolated_evaluate',fake_evaluator):
            path=Path(tmp)/'state.json'
            pools=p.parameter_pools(123,6,3)
            total=sum(len(v) for v in pools.values())
            outcome=p.run(steps=1,forever=True,state_path=path,seed=123,max_modulus=6,
                          max_base=3,emit_progress=False)
            self.assertEqual(outcome['end_reason'],'search_space_exhausted')
            self.assertEqual(outcome['rounds_this_run'],total)
            self.assertEqual(outcome['remaining_experiments'],0)
            outcome2=p.run(steps=10,state_path=path,seed=123,max_modulus=6,
                           max_base=3,emit_progress=False)
            self.assertEqual(outcome2['rounds_this_run'],0)
            self.assertEqual(outcome2['end_reason'],'search_space_exhausted')
            st=json.loads(path.read_text())
            self.assertLessEqual(len(st['recent_events']),40)
            self.assertLessEqual(len(st['claim_registry']),64)
            self.assertGreater(st['totals']['refuted'],0)

    def test_changed_seed_requires_explicit_reset(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(p,'isolated_evaluate',fake_evaluator):
            path=Path(tmp)/'state.json'
            p.run(steps=1,state_path=path,seed=10,max_modulus=7,max_base=4,
                  emit_progress=False)
            with self.assertRaisesRegex(ValueError,'seed'):
                p.run(steps=1,state_path=path,seed=11,max_modulus=7,max_base=4,
                      emit_progress=False)
            p.run(steps=1,state_path=path,seed=11,max_modulus=7,max_base=4,
                  reset=True,emit_progress=False)
            self.assertEqual(json.loads(path.read_text())['master_seed'],11)

    def test_counterexample_is_retained_not_promoted(self):
        s=p.new_state(3,10,5)
        ev,r,novel=p.classify({'ok':True,'result':{
            'key':'bad:claim','grade':'REJECTED',
            'counterexamples':[{'n':12}]}},'counterexample_hunt',{'modulus':12},s,1.0)
        p.apply_event(s,ev,r,novel,max_events=3,max_claims=3)
        self.assertFalse(novel)
        self.assertEqual(s['totals']['refuted'],1)
        self.assertEqual(s['claim_registry'],{})
        self.assertEqual(s['recent_events'][0]['counterexample'],{'n':12})

    def test_uncertified_positive_claim_is_not_promoted(self):
        s=p.new_state(3,10,5)
        ev,r,novel=p.classify({'ok':True,'result':{
            'key':'bad:proof','grade':'PROVED','counterexamples':[]}},
            'triangular_modular',{'modulus':12},s,1.0)
        self.assertEqual(ev['grade'],'UNDEFINED')
        self.assertFalse(novel)

    def test_worker_error_is_bounded_and_captured(self):
        response=p.isolated_evaluate('unknown_programmed_domain',{},1,timeout_s=5)
        self.assertFalse(response['ok'])
        self.assertIn('ValueError',response['error'])


if __name__=='__main__':unittest.main()
