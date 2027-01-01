import itertools
import json
import unittest
from pathlib import Path
import egor_three_slot_v15 as v

class ThreeSlotV15Tests(unittest.TestCase):
    def test_735(self):
        self.assertEqual([s['state'] for s in v.transfer_path((7,3,5))],[[7,3,5],[6,4,5],[5,5,5]])
    def test_123(self):
        self.assertEqual([s['state'] for s in v.transfer_path((1,2,3))], [[1,2,3],[2,2,2]])
    def test_222_folds(self):
        self.assertEqual(v.fold((2,2,2),'tail')['two_slots'],[2,4])
        self.assertEqual(v.fold((2,2,2),'head')['two_slots'],[4,2])
        self.assertEqual(v.fold((2,2,2),'tail')['one_slot'],6)
    def test_555_multidigit_fold(self):
        self.assertEqual(v.fold((5,5,5),'tail')['two_slots'],[5,10])
        self.assertIsNone(v.fold((5,5,5),'tail')['two_digit_decimal_representation'])
    def test_999_all(self):
        a=v.audit()
        self.assertEqual([a['classification'][f'remainder_{k}'] for k in range(3)],[333]*3)
        self.assertEqual(a['classification']['exact_three_slot_equal_count'],333)
    def test_all_1000_states_conservation_and_minimum(self):
        for state in itertools.product(range(10),repeat=3):
            path=v.transfer_path(state);final=tuple(path[-1]['state']);q,r=divmod(sum(state),3)
            self.assertEqual(sum(state),sum(final))
            self.assertEqual(sorted(final),[q]*(3-r)+[q+1]*r)
            self.assertEqual(v.energy3(final),r*(3-r))
            for a,b in zip(path,path[1:]):self.assertGreater(a['energy3'],b['energy3'])
    def test_nonconserving_examples(self):
        records={p['input']:p for p in v.audit()['user_transforms_relative_to_123']}
        self.assertEqual(records['313']['sum'],7)
        self.assertEqual(records['212']['sum'],5)
        self.assertEqual(records['114']['sum'],6)
        self.assertEqual(records['221']['sum'],5)
        self.assertEqual(records['132']['sum'],6)
    def test_exclusions_are_not_applied(self):
        a=v.exclusion_audit()
        self.assertIn('UNDEFINED',a['status'])
        self.assertIn(555,a['distinct_values'])
    def test_decimal_parity(self):
        self.assertEqual(v.digital_root(2+13),6)
        self.assertEqual(v.fold((2,2,2))['two_digit_decimal_representation'],'24')
    def test_saved_audit(self):
        path=Path(__file__).resolve().parent/'egor_three_slot_v15_audit.json'
        self.assertEqual(json.loads(path.read_text()),v.audit())

if __name__=='__main__':unittest.main()
