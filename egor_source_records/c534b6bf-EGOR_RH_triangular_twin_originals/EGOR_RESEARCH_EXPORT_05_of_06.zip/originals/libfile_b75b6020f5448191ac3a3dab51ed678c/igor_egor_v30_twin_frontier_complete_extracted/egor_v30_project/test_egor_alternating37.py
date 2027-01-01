import json
import tempfile
import unittest
from pathlib import Path
import egor_alternating37 as m

class TestAlternating37(unittest.TestCase):
    def test_example_branches(self):
        self.assertEqual(m.grow_terminal('1',6),['1','21','121','2121','12121','212121'])
        self.assertEqual(m.grow_terminal('2',6),['2','12','212','1212','21212','121212'])
    def test_four_paths(self):
        for x in '12':
            for y in '12':
                r=m.entry_path(x,y)
                self.assertEqual(r['rows'][0]['word'],x)
                self.assertEqual(r['rows'][1]['word'],m.grow_terminal(y)[1])
                self.assertEqual(r['rows'][-1]['word'],m.grow_terminal(y)[-1])
    def test_first_step_labels(self):
        self.assertEqual(m.entry_path('1','2')['initial_edge_operator'],'APPEND_OPPOSITE')
        self.assertEqual(m.entry_path('2','1')['initial_edge_operator'],'APPEND_OPPOSITE')
        self.assertEqual(m.entry_path('1','1')['initial_edge_operator'],'PREPEND_OPPOSITE')
        self.assertEqual(m.entry_path('2','2')['initial_edge_operator'],'PREPEND_OPPOSITE')
    def test_seed_11(self):
        self.assertEqual(m.report()['two_digit_seed_11']['flip_first_digit']['result'],'21')
        self.assertEqual(m.report()['two_digit_seed_11']['flip_last_digit']['result'],'12')
    def test_37_length(self):
        p=m.identity_proof(37)
        self.assertEqual(len(p['terminal_1']['digits']),37)
        self.assertEqual(p['terminal_1']['digit_sum'],55)
        self.assertEqual(p['terminal_2']['digit_sum'],56)
        self.assertTrue(p['both_palindromes'])
    def test_flip_every_length(self):
        for n in range(1,111):
            a=m.grow_terminal('1',n)[-1]
            b=m.grow_terminal('2',n)[-1]
            self.assertEqual(m.flip(a),b)
    def test_reverse_parity_every_length(self):
        for n in range(1,111):
            p=m.identity_proof(n)
            self.assertEqual(p['both_palindromes'], bool(n%2))
    def test_sum_formula_exhaustive_widths(self):
        for n in range(1,111):
            p=m.identity_proof(n)
            self.assertEqual(int(p['terminal_1']['integer'])+int(p['terminal_2']['integer']), (10**n-1)//3)
    def test_difference_formula_all_widths(self):
        for n in range(1,111):
            p=m.identity_proof(n)
            self.assertEqual(int(p['terminal_2']['integer'])-int(p['terminal_1']['integer']),int(p['signed_terminal2_minus_terminal1']))
    def test_mod37_999(self):
        p=m.identity_proof(37)
        for last in ('1','2'):
            self.assertEqual(p['terminal_'+last]['mod_37'],int(last))
            self.assertEqual(p['terminal_'+last]['mod_999'],int(last))
    def test_folds(self):
        r=m.report()
        for last in '12':
            f=r['folding'][f'terminal_{last}']
            self.assertEqual(len(f['left_37_rows']),37)
            self.assertEqual(len(f['right_37_rows']),37)
            self.assertEqual(f['left_37_rows'][-1],[54+int(last)])
            self.assertEqual(f['right_37_rows'][-1],[54+int(last)])
    def test_rotation(self):
        r=m.report()
        self.assertEqual([x['digit_root'] for x in r['nine_digit_rotations']['terminal_1']],list(range(1,10)))
        self.assertEqual([x['digit_root'] for x in r['nine_digit_rotations']['terminal_2']],list(range(2,10))+[1])
    def test_flipping_not_reversal(self):
        p=m.identity_proof(37)
        a=p['terminal_1']['digits'];b=p['terminal_2']['digits']
        self.assertEqual(a[::-1],a)
        self.assertEqual(m.flip(a),b)
        self.assertNotEqual(a,b)
    def test_bad_inputs(self):
        for x in ('','0','3','123'):
            with self.assertRaises(ValueError):m.flip(x)
        with self.assertRaises(ValueError):m.grow_terminal('0')
        with self.assertRaises(ValueError):m.entry_path('3','1')
    def test_verify_tamper(self):
        s=m.save()
        self.assertEqual(m.verify()['status'],'PASS')
        s['payload']['width']=38
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'bad.json';f.write_text(json.dumps(s))
            with self.assertRaises(AssertionError):m.verify(f)

if __name__=='__main__':unittest.main()
