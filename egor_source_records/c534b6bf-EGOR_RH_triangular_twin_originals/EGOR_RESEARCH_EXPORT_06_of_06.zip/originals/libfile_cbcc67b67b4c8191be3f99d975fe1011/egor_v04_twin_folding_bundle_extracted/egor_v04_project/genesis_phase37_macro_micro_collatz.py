#!/usr/bin/env python3
"""Genesis Phase 37: macro ×10, micro +9, Collatz, and residue-color graph.

Exact arithmetic identities are distinguished from finite Collatz observations.
The 4-color theorem is NOT used to prove Collatz convergence.
Pure Python standard library, deterministic results.
"""
import argparse
from collections import Counter
from functools import lru_cache
import itertools
import json
from pathlib import Path

MICRO_ROWS = ((10, 10, 10, 10), (2, 11, 20, 38),
              (3, 12, 30, 39), (4, 13, 31, 40))


def dr(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError('digital root requires nonnegative integer')
    return 0 if n == 0 else 1 + ((n - 1) % 9)


def macro(n, scale):
    if n < 0 or scale < 0:
        raise ValueError('expected nonnegative integers')
    return n * (10 ** scale)


def micro(n, steps=1):
    if n < 0 or steps < 0:
        raise ValueError('expected nonnegative integers')
    return n + 9 * steps


def row_details():
    out = []
    for row in MICRO_ROWS:
        roots = list(map(dr, row))
        base = roots[0]
        assert all(r == base for r in roots)
        out.append({'entries': list(row), 'digital_roots': roots,
                    'root': base, 'steps_of_9': [None if x < base else (x-base)//9 for x in row],
                    'adjacent_differences': [row[j+1]-row[j] for j in range(len(row)-1)],
                    'uniform_step_size': len(set(row[j+1]-row[j] for j in range(len(row)-1))) == 1})
    return out


def collatz(n):
    if not isinstance(n, int) or n < 1:
        raise ValueError('Collatz defined here for positive integers')
    return (n // 2) if (n % 2 == 0) else (3*n + 1)


def root_shadow(r):
    if not (1 <= r <= 9):
        raise ValueError('1..9')
    return {'root': r,
            'if_even': dr(5*r),  # 2^-1 = 5 modulo 9
            'if_odd': dr(3*r+1)}


def residue_graph():
    edges = set()
    loops = set()
    for r in range(1,10):
        for dest in (root_shadow(r)['if_even'], root_shadow(r)['if_odd']):
            if dest == r:
                loops.add(r)
            else:
                edges.add(tuple(sorted((r,dest))))
    return sorted(edges), sorted(loops)


def exact_three_coloring(edges):
    """Brute-force the finite 9-vertex graph and return a minimal coloring."""
    for count in range(1,5):
        for vals in itertools.product(range(1,count+1),repeat=9):
            colors = dict(zip(range(1,10), vals))
            if len(set(vals)) < count:
                continue
            if all(colors[a] != colors[b] for a,b in edges):
                return count, colors
    raise AssertionError('No coloring using <=4 colors')


def collatz_path(n, max_steps=2000):
    trail = [n]
    seen = {n}
    for _ in range(max_steps):
        if trail[-1] == 1:
            return trail
        nxt = collatz(trail[-1])
        if nxt in seen:
            raise RuntimeError('repeat outside terminal 1 at n='+str(n))
        trail.append(nxt)
        seen.add(nxt)
    raise RuntimeError('unresolved within bound for n='+str(n))


def torus_nine_coloring():
    """Natural four-neighbor adjacency on C_9 square C_9 (toroidal)."""
    palette = [[(r+c) % 3 for c in range(9)] for r in range(9)]
    edges = set()
    for r in range(9):
        for c in range(9):
            for rr,cc in [((r+1)%9,c),(r,(c+1)%9)]:
                a,b = sorted(((r,c),(rr,cc)))
                edges.add((a,b))
                assert palette[r][c] != palette[rr][cc]
    assert len(edges)==162
    # Each row contains a 9-cycle; odd cycle -> at least three colors.
    return {'size':[9,9], 'topology':'C9_cartesian_C9_torus',
            'adjacency':'up_down_left_right_with_wraparound',
            'chromatic_number':3,'vertex_count':81,'edge_count':len(edges),
            'color_grid':palette,
            'lower_bound':'each 9-cycle is odd; needs >=3 colors',
            'upper_bound':'(row+column)%3 is a proper 3-coloring',
            'four_color_theorem_used':False}

def run(limit=10000, max_steps=2000):
    if limit < 1:
        raise ValueError('limit must be positive')
    rows = row_details()
    for x in range(1,1001):
        for k in range(5):
            assert macro(x, k) == micro(x, x*((10**k-1)//9))
            assert dr(macro(x,k)) == dr(x)
    assert [dr(x) for x in (10,20,30,31)] == [1,2,3,4]
    assert 10+10+10+1 == 31 and collatz(10) == 5
    assert collatz(3) == 10 and collatz(13) == 40
    edges, loops = residue_graph()
    chromatic, colors = exact_three_coloring(edges)
    assert chromatic == 3 and (1,2) in edges and (1,4) in edges and (2,4) in edges
    for n in range(1, 10001):
        assert dr(collatz(n)) == root_shadow(dr(n))['if_even' if n%2 == 0 else 'if_odd']
    maxlen, arglen = -1, None
    maxpeak, argpeak = -1, None
    for n in range(1, limit+1):
        path = collatz_path(n, max_steps=max_steps)
        if len(path)-1 > maxlen:
            maxlen, arglen = len(path)-1, n
        peak = max(path)
        if peak > maxpeak:
            maxpeak, argpeak = peak, n
    return {
        'schema':'genesis.phase37.macro_micro_collatz.v1',
        'definitions':{'macro':'M_k(n)=10^k*n', 'micro':'T(n)=n+9',
                       'macro_micro_identity':'M_k(n)=T^((10^k-1)*n/9)(n)',
                       'digital_root':'dr(n)=1+(n-1)%9 for n>=1',
                       'collatz':'C(n)=n/2 if n even; 3n+1 if n odd'},
        'micro_rows':rows,
        'macro_rows':[[n*10**k for k in range(4)] for n in (1,2,3,4)],
        'explained_10_sequence':{'running_values':[10,20,30,31],
            'digital_roots':[1,2,3,4], 'formal_3n_plus_1':'3*10+1=31',
            'actual_collatz_10_to':5, 'actual_collatz_3_to':10,
            'actual_collatz_13_to':40, 'actual_collatz_40_to':20},
        'residue_shadow': [root_shadow(r) for r in range(1,10)],
        'nine_by_nine_torus':torus_nine_coloring(),
        'residue_graph':{'vertices':list(range(1,10)),
             'undirected_edges': [list(e) for e in edges],
             'suppressed_self_loops':loops,
             'chromatic_number':chromatic,
             'three_coloring':{str(r):c for r,c in colors.items()},
             'triangle_witness':[1,2,4],
             'planarity_claim':'NOT_REQUIRED_FOR_3_COLOR_CERTIFICATE'},
        'bounded_collatz':{'starts_tested':limit, 'all_reached_one':True,
              'max_steps':maxlen,'max_steps_start':arglen,
              'max_peak':maxpeak,'max_peak_start':argpeak,
              'conjecture_proved':False},
        'proof_disposition':{'macro_micro_dr':'EXACT',
              'mod9_collatz_branch_quotient':'EXACT',
              'finite_residue_graph_3_coloring':'EXACT_BY_EXHAUSTION_AND_TRIANGLE',
              'collatz_all_positive':'UNPROVED',
              'four_color_theorem_implies_collatz':'FALSE_INFERENCE',
              'micro_row_ordering_law':'UNDEFINED_NONUNIFORM_INCREMENTS'}}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--limit',type=int,default=10000)
    p.add_argument('--json',default='/mnt/data/genesis_phase37_macro_micro_collatz.json')
    args=p.parse_args()
    report=run(args.limit)
    Path(args.json).write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
    print('MICRO ROOTS:', [v['root'] for v in report['micro_rows']])
    print('COLLATZ ROOT GRAPH:', len(report['residue_graph']['undirected_edges']), 'edges; chromatic',report['residue_graph']['chromatic_number'])
    print('BOUNDED ORBITS:',report['bounded_collatz'])
    print('OUTPUT:',args.json)
if __name__=='__main__': main()
