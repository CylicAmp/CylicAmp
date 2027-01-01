import unittest
import collections
import itertools
from genesis_three_number_engine import (parse_triple, transfer, neighbors,
    sum_folds, target_balanced, minimal_transfer_path, reachable, analyze, audit_999,
    digital_root)

class ThreeNumberEngineTests(unittest.TestCase):
    def test_canonical_examples(self):
        self.assertEqual(transfer('123',2,0),(2,2,2))
        self.assertEqual(transfer('123',1,0),(2,1,3))
        self.assertEqual(transfer('123',1,2),(1,1,4))
        self.assertEqual({x['output'] for x in neighbors('123')},
                         {'024','033','114','132','213','222'})
    def test_negative_sources_fail(self):
        with self.assertRaises(ValueError):transfer('003',0,1)
    def test_overflow_fails(self):
        with self.assertRaises(ValueError):transfer('919',0,2)
    def test_invalid_positions_fail(self):
        for i,j in ((0,0),(0,3),(-1,2)):
            with self.subTest(i=i,j=j):
                with self.assertRaises(ValueError):transfer('123',i,j)
    def test_non_digits_fail(self):
        for invalid in ('12','1a3','1000',(-1,2,3),(1,2,10),(1,2,True)):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):parse_triple(invalid)
    def test_conservation_all_1000(self):
        for i in range(1000):
            s=f'{i:03d}'
            for step in neighbors(s):
                self.assertEqual(sum(map(int,step['output'])),sum(map(int,s)))
    def test_aggregations_all_1000(self):
        for i in range(1000):
            s=f'{i:03d}'; f=sum_folds(s)
            self.assertEqual(sum(f['left_aggregation']),sum(map(int,s)))
            self.assertEqual(sum(f['right_aggregation']),sum(map(int,s)))
    def test_balance_all_1000(self):
        for i in range(1000):
            s=f'{i:03d}'; t=target_balanced(s)
            self.assertEqual(sum(t),sum(map(int,s)))
            self.assertLessEqual(max(t)-min(t),1)
    def test_fold_222(self):
        self.assertEqual(sum_folds('222')['right_aggregation'],[2,4])
        self.assertEqual(sum_folds('222')['complete_total'],6)
    def test_fold_735(self):
        self.assertEqual(target_balanced('735'),(5,5,5))
        self.assertEqual(minimal_transfer_path('735'),['735','645','555'])
    def test_paths(self):
        self.assertEqual(minimal_transfer_path('123','222'),['123','222'])
        self.assertEqual(len(minimal_transfer_path('123','222',adjacent_only=True)),3)
    def test_connected_components_for_each_sum(self):
        for total in range(28):
            possible={f'{a}{b}{c}' for a,b,c in itertools.product(range(10),repeat=3) if a+b+c==total}
            self.assertEqual(set(reachable(next(iter(possible)))),possible)
    def test_sum6(self):
        self.assertEqual(len(reachable('123')),28)
        self.assertEqual(len(reachable('123',minimum=1)),10)
        self.assertEqual(sum(len(neighbors(s)) for s in reachable('123')),126)
    def test_symmetry(self):
        for i in range(1000):
            s=f'{i:03d}'
            mapped={x['output'][::-1] for x in neighbors(s)}
            self.assertEqual(mapped,{x['output'] for x in neighbors(s[::-1])})
    def test_total_and_dr_invariants(self):
        for i in range(1000):
            x=f'{i:03d}'
            for s in neighbors(x):
                self.assertEqual(digital_root(s['sum']),digital_root(sum(map(int,x))))
    def test_999_full_audit(self):
        result=audit_999()
        self.assertEqual(len(result['records']),999)
        self.assertEqual(sum(result['counts']['degree_distribution'].values()),999)
        self.assertIn('123 -> 313',result['undefined_operations'])
    def test_reverse(self):
        self.assertEqual(analyze('123')['reverse'],'321')
        self.assertEqual(analyze('033')['sum'],6)

if __name__=='__main__':unittest.main()
