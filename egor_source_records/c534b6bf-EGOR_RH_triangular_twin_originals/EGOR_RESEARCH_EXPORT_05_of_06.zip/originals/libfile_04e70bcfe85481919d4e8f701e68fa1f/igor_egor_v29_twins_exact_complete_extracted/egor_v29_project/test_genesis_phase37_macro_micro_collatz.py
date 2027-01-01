import unittest
from genesis_phase37_macro_micro_collatz import (dr,macro,micro,collatz,root_shadow,
    residue_graph,exact_three_coloring,row_details,collatz_path,run,torus_nine_coloring)
class TestMacroMicroCollatz(unittest.TestCase):
    def test_digital_roots(self):
        self.assertEqual([dr(x) for x in [10,11,12,13,20,30,31,38,39,40]], [1,2,3,4,2,3,4,2,3,4])
    def test_macro(self):
        for n in range(1,50):
            for k in range(6): self.assertEqual(dr(macro(n,k)),dr(n))
    def test_micro(self):
        for n in range(1,50):
            for j in range(50): self.assertEqual(dr(micro(n,j)),dr(n))
    def test_bridge(self):
        for n in range(1,50):
            for k in range(5):
                self.assertEqual(macro(n,k),micro(n,n*(10**k-1)//9))
    def test_micro_rows(self):
        self.assertEqual([r['root'] for r in row_details()],[1,2,3,4])
    def test_nonuniform(self):
        self.assertEqual(row_details()[1]['adjacent_differences'],[9,9,18])
    def test_3n_plus_1_is_not_collatz_even(self):
        self.assertEqual(3*10+1,31)
        self.assertEqual(collatz(10),5)
    def test_actual_collatz_micro(self):
        self.assertEqual((collatz(3),collatz(13),collatz(40)),(10,40,20))
    def test_root_even(self):
        for n in range(2,2002,2):
            self.assertEqual(dr(collatz(n)),root_shadow(dr(n))['if_even'])
    def test_root_odd(self):
        for n in range(1,2002,2):
            self.assertEqual(dr(collatz(n)),root_shadow(dr(n))['if_odd'])
    def test_parity_required(self):
        self.assertEqual(dr(10),dr(19))
        self.assertNotEqual(dr(collatz(10)),dr(collatz(19)))
    def test_graph_edges(self):
        edges,loops=residue_graph()
        self.assertEqual(len(edges),13)
        self.assertEqual(loops,[4,9])
    def test_three_color(self):
        edges,_=residue_graph()
        k, colors=exact_three_coloring(edges)
        self.assertEqual(k,3)
        self.assertTrue(all(colors[a]!=colors[b] for a,b in edges))
    def test_triangle_lower_bound(self):
        edges,_=residue_graph()
        for a,b in [(1,2),(1,4),(2,4)]:
            self.assertIn((a,b),edges)
    def test_path_13(self):
        self.assertEqual(collatz_path(13),[13,40,20,10,5,16,8,4,2,1])
    def test_3_loop(self):
        self.assertEqual(collatz_path(3),[3,10,5,16,8,4,2,1])
    def test_reject_bad_inputs(self):
        for x in [0,-1]:
            with self.assertRaises(ValueError): collatz(x)
    def test_torus_colors(self):
        g=torus_nine_coloring()
        self.assertEqual((g['chromatic_number'],g['vertex_count'],g['edge_count']),(3,81,162))
    def test_torus_edge_wrap(self):
        g=torus_nine_coloring()['color_grid']
        for r in range(9):
            self.assertNotEqual(g[r][0],g[r][8])
            self.assertNotEqual(g[0][r],g[8][r])
    def test_phase36_cross_module(self):
        from genesis_phase36_37digit_folding import dr as dr36
        for n in range(1,2000):
            self.assertEqual(dr(n),dr36(n))
    def test_integration(self):
        res=run(1000)
        self.assertTrue(res['bounded_collatz']['all_reached_one'])
        self.assertFalse(res['bounded_collatz']['conjecture_proved'])
if __name__=='__main__':unittest.main()
