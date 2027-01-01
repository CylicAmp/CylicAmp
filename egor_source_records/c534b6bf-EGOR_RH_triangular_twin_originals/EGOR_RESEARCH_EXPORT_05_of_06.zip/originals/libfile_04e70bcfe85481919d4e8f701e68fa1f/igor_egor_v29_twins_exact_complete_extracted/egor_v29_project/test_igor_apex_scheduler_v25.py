"""Igor v25: apex/base and bounded race-test assertions."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

import igor_apex_recursion_v25 as a
import igor_checkpoint_v25 as ck
import igor_scheduler_stress_v25 as ss
import igor_fibonacci_apex_lift_v25 as f


class ApexBaseArithmetic(unittest.TestCase):
    def test_seed(self):
        self.assertEqual(a.SEED.digits,(2,1,1))
        self.assertEqual((a.SEED.base,a.SEED.mass),(2,4))

    def test_pivot(self):
        self.assertEqual(a.PIVOT.digits,(1,2,3))
        self.assertEqual((a.PIVOT.base,a.PIVOT.mass),(5,6))

    def test_base_root_is_not_total_root(self):
        r=a.explore()
        self.assertEqual((r['seed']['base_digital_root'],r['seed']['total_digital_root']),(2,4))
        self.assertEqual((r['pivot']['base_digital_root'],r['pivot']['total_digital_root']),(5,6))

    def test_typed_role_not_action(self):
        self.assertEqual(a.SEED.apex_role,'payload')
        self.assertEqual(a.PIVOT.apex_role,'rotor-marker')
        self.assertIn('semantics of rotor acting on operators',a.explore()['undefined'])

    def test_no_general_lift_assumed(self):
        self.assertEqual(a.proposed_level_lift(a.SEED),a.PIVOT)
        with self.assertRaises(NotImplementedError):a.proposed_level_lift(a.PIVOT)

    def test_rotation_states_not_four_distinct(self):
        for p in (a.SEED,a.PIVOT):
            self.assertEqual(len(set(p.rotations())),3)
            self.assertEqual(len(p.closed_frames()),4)
            self.assertEqual(p.closed_frames()[0],p.closed_frames()[-1])
            self.assertEqual({sum(v) for v in p.rotations()},{p.mass})

    def test_previous_cyclic_average_law(self):
        for p in (a.SEED,a.PIVOT):
            vals=[sum(d*10**e for d,e in zip(triplet,(2,1,0)))
                  for triplet in p.rotations()]
            self.assertEqual(sum(vals),111*p.mass)
            self.assertEqual(sum(vals)//3,37*p.mass)
        self.assertEqual(37*(a.PIVOT.mass-a.SEED.mass),74)

    def test_decimal_digits(self):
        with self.assertRaises(ValueError):a.Pyramid(10,2,3)
        with self.assertRaises(ValueError):a.Pyramid(1,2,3,'unknown')


class CheckpointSchedule(unittest.TestCase):
    def test_model_with_lock(self):
        v=ss.enumerate_interleavings(True)
        self.assertEqual(v['lost_update_histories'],0)
        self.assertEqual(v['enumerated_interleavings'],74)

    def test_model_unsafe_negative_control(self):
        v=ss.enumerate_interleavings(False)
        self.assertEqual(v['lost_update_histories'],36)
        self.assertEqual(v['counterexample']['observed_counter'],1)

    def test_atomic_update(self):
        with tempfile.TemporaryDirectory() as folder:
            f=Path(folder)/'ledger.json'
            a0=ck.transact(f,'claim/seed')
            a1=ck.transact(f,'claim/pivot')
            self.assertEqual((a0['index'],a1['index']),(1,2))
            self.assertEqual(ck.read(f)['counter'],2)
            self.assertEqual(ck.read(f)['chain'],a1['chain'])

    def test_fault_does_not_replace_state(self):
        with tempfile.TemporaryDirectory() as folder:
            f=Path(folder)/'ledger.json'
            ck.transact(f,'event0')
            before=f.read_bytes()
            with self.assertRaisesRegex(OSError,'INJECTED_FAILURE'):
                ck.transact(f,'event1',inject_fault=True)
            self.assertEqual(f.read_bytes(),before)
            self.assertEqual(ck.read(f)['counter'],1)
            self.assertEqual(len(list(Path(folder).glob('*.tmp-*'))),0)

    def test_corruption_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            f=Path(folder)/'ledger.json'
            ck.transact(f,'event0')
            v=json.loads(f.read_text());v['counter']=999
            f.write_text(json.dumps(v))
            with self.assertRaisesRegex(ValueError,'hash mismatch'):
                ck.read(f)

    def test_research_claim_classification(self):
        with tempfile.TemporaryDirectory() as folder:
            f=Path(folder)/'ledger.json'
            receipt=ck.record_research_event(f,'pyramids','base masses 2,5','PROVED',
                                 'NEW_TO_EGOR',hashlib.sha256(b'evidence').hexdigest())
            self.assertEqual(receipt['index'],1)
            self.assertEqual(receipt['novelty'],'NEW_TO_EGOR')
            self.assertTrue(ck.read(f)['recent'][0]['id'].startswith('claim:'))

    def test_invalid_ledger_classification(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                ck.record_research_event(Path(folder)/'a','x','x','WORLD_FIRST','KNOWN','0'*64)

    def test_bounded_checkpoint_recent(self):
        with tempfile.TemporaryDirectory() as folder:
            f=Path(folder)/'ledger.json'
            for i in range(70):ck.transact(f,f'e{i}')
            state=ck.read(f)
            self.assertEqual(state['counter'],70)
            self.assertEqual(len(state['recent']),24)
            self.assertEqual(state['recent'][0]['index'],47)

    def test_real_process_contention(self):
        v=ss.stress_one(workers=2,operations=4,seed=7919)
        self.assertEqual(v['status'],'PASS')
        self.assertEqual(v['counter'],8)
        self.assertEqual(v['unique_events'],8)


class CandidateFibonacciLift(unittest.TestCase):
    def test_fits_both_given_examples(self):
        self.assertEqual(f.rotate_left((2,1,1)),(1,1,2))
        self.assertEqual(f.lift((1,1,2)),(1,2,3))

    def test_known_progression(self):
        self.assertEqual([x['slots'] for x in f.generate(5)],
                         [[1,1,2],[1,2,3],[2,3,5],[3,5,8],[5,8,13]])

    def test_additivity_and_gcd_invariants(self):
        for row in f.generate(100):
            a,b,c=row['slots']
            self.assertEqual(c,a+b)
            self.assertEqual(row['gcd_adjacent'],1)
            self.assertEqual(row['total_mass'],2*c)

    def test_not_all_entries_are_digits(self):
        self.assertFalse(f.generate(5)[0]['nondecimal_digit_slots'])
        self.assertTrue(f.generate(5)[4]['nondecimal_digit_slots'])

    def test_invalid_nonadditive_rejected(self):
        with self.assertRaises(ValueError):f.lift((2,1,1))
        with self.assertRaises(ValueError):f.lift((1,2,4))

    def test_novelty_classified_known(self):
        r=f.audit(7)
        self.assertTrue(r['not_entailed_by_two_examples'])
        self.assertEqual(r['external_originality'],'KNOWN_FIBONACCI_RECURRENCE')


if __name__=='__main__':unittest.main()
