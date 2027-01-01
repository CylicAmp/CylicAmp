"""Unit tests for Axiom 40's dual reflection action (Igor v24)."""
import unittest
import igor_dual_reflection_v24 as a

class DualReflection(unittest.TestCase):
    def test_rows_exact(self):
        data=a.check_user_rows()
        self.assertEqual([(r['output_left'],r['output_right']) for r in data],
                         [('1112','2111'),('1121','1211'),('1211','1121')])
        self.assertEqual([r['right_operator'] for r in data],['SWAP','REVERSE','SWAP'])
        self.assertEqual([r['right_relation_to_left'] for r in data],
                         [['S','R'],['S'],['R']])

    def test_group_axioms(self):
        for L in range(2,10):
            for s in a.state_universe(L):
                self.assertEqual(a.swap(a.swap(s)),s)
                self.assertEqual(a.reflect(a.reflect(s)),s)
                self.assertEqual(a.reflect(a.swap(s)),a.swap(a.reflect(s)))
                self.assertEqual(a.flat(a.swap_reflect(s)),
                                 a.flat(a.swap(s))[::-1])

    def test_full_four_slot_orbits(self):
        c=[list(map(a.tagged,orbit)) for orbit in a.group_orbits(4)]
        self.assertEqual(sorted(map(len,c)),[2,2,4,4])
        self.assertIn(['111|2','2|111'], c)
        self.assertIn(['1|121','121|1'], c)

    def test_new_general_orbit_count(self):
        summary=a.check_all_labels(15)
        self.assertEqual([s['total_orbits'] for s in summary],
                         [1,2,4,6,9,12,16,20,25,30,36,42,49,56])
        self.assertEqual([s['two_state_orbits'] for s in summary],
                         [1,1,2,2,3,3,4,4,5,5,6,6,7,7])

    def test_middle_row_requires_reflection_not_swap(self):
        supplied=a.parse('11|21')
        self.assertEqual(a.flat(a.swap(supplied)),'2111')
        self.assertEqual(a.flat(a.reflect(supplied)),'1211')
        self.assertNotEqual(a.flat(a.swap(supplied)),'1211')

    def test_maximal_audit(self):
        report=a.run_audit(15)
        self.assertEqual(report['status'],'PASS')
        self.assertEqual(report['four_slot_orbits_count'],4)
        self.assertEqual(report['two_missing_from_three_source_orbits'],['121|1','1|121'])
        self.assertTrue(report['established_group_theory_not_world_first'])

    def test_bad_input(self):
        for bad in ['2111','2|','|111','2||111','0|111','1|a2']:
            with self.assertRaises(ValueError):a.parse(bad)

if __name__=='__main__':unittest.main()
