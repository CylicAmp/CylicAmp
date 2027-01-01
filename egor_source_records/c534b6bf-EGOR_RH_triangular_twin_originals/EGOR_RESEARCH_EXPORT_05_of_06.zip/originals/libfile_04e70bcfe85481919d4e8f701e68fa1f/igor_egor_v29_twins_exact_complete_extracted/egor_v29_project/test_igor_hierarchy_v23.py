"""Independent assertions for explicit Axioms 37--40 state semantics."""
import itertools
import unittest

import igor_hierarchy_v23 as h

class HierarchyAxiomTests(unittest.TestCase):
    def test_four_phase_orbit(self):
        w=h.word('2111')
        self.assertEqual([h.rotate(w,k) for k in range(5)],
                         [(2,1,1,1),(1,1,1,2),(1,1,2,1),(1,2,1,1),(2,1,1,1)])
        self.assertEqual(len(h.all_flat_rotations(w)),4)
        self.assertEqual({h.dr(sum(x)) for x in h.all_flat_rotations(w)}, {5})

    def test_three_phase_orbit(self):
        self.assertEqual(h.all_flat_rotations('211'),{(2,1,1),(1,1,2),(1,2,1)})
        self.assertEqual({h.dr(sum(x)) for x in h.all_flat_rotations('211')},{4})

    def test_all_binary_one_two_unique_two_orbits(self):
        for n in range(1,100):
            source=(2,)+(1,)*n
            self.assertEqual(len(h.all_flat_rotations(source)),n+1)
            self.assertEqual(sum(source),n+2)
            self.assertEqual({h.dr(sum(w)) for w in h.all_flat_rotations(source)}, {h.dr(n+2)})
        self.assertEqual(h.dr(2+7),9)
        self.assertEqual(h.dr(2+8),1)

    def test_hierarchy_is_lossless_when_indexed(self):
        for pos in range(4):
            w=tuple([1]*pos+[2]+[1]*(3-pos))
            cap=h.capture(w)
            self.assertEqual(h.parse_capture(cap.encode()).unpack(),w)
            self.assertEqual(cap.ones,'111')
            self.assertEqual(cap.level,1)
            self.assertEqual(sum(cap.unpack()),5)

    def test_unindexed_is_many_to_one(self):
        inscriptions=[h.capture(w).encode() for w in h.all_flat_rotations('2111')]
        self.assertEqual({s.split('@')[0] for s in inscriptions},{'1,111(2)'})
        self.assertEqual(len(set(inscriptions)),4)
        with self.assertRaises(ValueError):h.parse_capture('1,111(2)')

    def test_literal_numeric_interpretation_not_mass_preserving(self):
        self.assertEqual(sum(map(int,'11112')),6)
        self.assertNotEqual(sum(map(int,'11112')),sum((2,1,1,1)))

    def test_two_level_cuts_yield_three_other_flats(self):
        branches={h.flatten(h.swap_levels(h.split_at('2111',c))) for c in (1,2,3)}
        self.assertEqual(branches,h.all_flat_rotations('2111')-{(2,1,1,1)})

    def test_ambiguous_level_boundary(self):
        a=h.split_at('2111',1)
        b=h.split_at('2111',2)
        self.assertEqual(h.flatten(a),h.flatten(b))
        self.assertNotEqual(h.flatten(h.swap_levels(a)),h.flatten(h.swap_levels(b)))

    def test_all_hierarchies_count(self):
        for length in range(2,11):
            unique_two=(2,)+(1,)*(length-1)
            states={(w,mask) for w in h.all_flat_rotations(unique_two)
                    for mask in range(1<<(length-1))}
            self.assertEqual(len(states),h.hierarchical_state_count(length))
            self.assertTrue(all(h.flatten(h.partition_by_mask(w,mask))==w for w,mask in states))
        self.assertEqual(h.hierarchical_state_count(4),32)
        self.assertEqual([h.flatten(h.partition_by_mask('2111',m)) for m in range(8)], [(2,1,1,1)]*8)
        with self.assertRaises(ValueError):h.partition_by_mask('2111',8)

    def test_level_swap_involution(self):
        for n in range(2,7):
            w=(2,)+(1,)*(n-1)
            for c in range(1,n):
                p=h.split_at(w,c)
                self.assertEqual(h.swap_levels(h.swap_levels(p)),p)
                self.assertEqual(h.flatten(h.swap_levels(p)),h.rotate(w,c))

    def test_exhaustive_all_digit_alphabet(self):
        self.assertEqual(h.prove_cut_equivalence(max_length=5),257418)

    def test_user_defined_break_guard(self):
        self.assertEqual(h.flat_break_rule('2111').unpack(),(2,1,1,1))
        self.assertEqual(h.flat_break_rule('1112').unpack(),(1,1,1,2))
        self.assertIsNone(h.flat_break_rule('211'))
        self.assertIsNone(h.flat_break_rule('1111'))
        self.assertIsNone(h.flat_break_rule('311'))
        self.assertIsNone(h.flat_break_rule('2111',threshold=4))

    def test_invalid_capture_and_cut(self):
        for w in ('222','111','231'):
            with self.assertRaises(ValueError):h.capture(w)
        for c in (0,4,-1):
            with self.assertRaises(ValueError):h.split_at('2111',c)
        for s in ('1,111(2)','0,111(2)@0','1,111(2)@4','1,111(3)@0'):
            with self.assertRaises(ValueError):h.parse_capture(s)

    def test_hierarchical_state_and_involution_orbits(self):
        d=h.run_audit(max_length=4)
        self.assertEqual(d['word_family_4_with_two_level_cut_tag'],12)
        self.assertEqual(d['two_level_swap_orbits'],6)
        self.assertTrue(d['no_world_first_claims'])
        self.assertEqual(d['full_alphabet_cut_equivalence_checks'],21222)

if __name__=='__main__':unittest.main()
