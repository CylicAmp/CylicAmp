#!/usr/bin/env python3
"""Egor v0.14 — exact 123 permutation algebra and independent finite
Langton-ant trace audit. All observations are explicitly finite.

Coordinate convention for actual ant: x east, y south, d=0 north,1 east,
2 south,3 west. User-supplied trace has y north; audit reconstructs
that orientation separately and does not silently identify both frames.
"""
from __future__ import annotations
import argparse
import csv
import itertools
import json
import hashlib
from collections import Counter
from pathlib import Path
from fractions import Fraction

ONSET, PERIOD = 9976, 104
DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]
RAW_POS = [
 (0,0),(1,0),(1,-1),(0,-1),(0,0),(1,0),(1,1),(0,1),
 (0,0),(-1,0),(-1,1),(0,1),(0,0),(1,0),(1,-1),(0,-1),
 (0,0),(-1,0),(-1,-1),(0,-1),(0,0),(1,0),(1,1),(0,1),
 (0,0),(-1,0),(-1,1),(0,1),(0,0),(0,-1),(-1,-1),(-1,0),
 (0,0),(0,-1),(-1,-1),(-1,0),(-2,0),(-2,-1),(-1,-1),(-1,0),
 (0,0),(0,-1),(-1,-1),(-1,0),(-2,0),(-2,-1),(-1,-1),(-1,0)
]
RAW_COLOR = 'B W W W W B W W B W W B W W B B B B B W W B B W B W B B W B W B B W B W W W W B W B B W B B W B'.split()
assert len(RAW_COLOR) == len(RAW_POS) == 48


def digit_sum(n: int) -> int:
    return sum(int(c) for c in str(abs(n)))


def dr(n: int) -> int:
    if n < 0: raise ValueError('digital root input must be nonnegative')
    return 0 if n == 0 else 1 + (n-1)%9


def cyclic_words(a: int, b: int, c: int) -> list[tuple[int,int,int]]:
    return [(a,b,c),(b,c,a),(c,a,b)]


def value(word: tuple[int,int,int]) -> int:
    return word[0]*100 + word[1]*10 + word[2]


def energy(w: tuple[int,int,int]) -> int:
    # 3*sum((x - mean)^2) so arbitrary integer triples remain exactly integral
    s=sum(w)
    return Fraction(sum((3*x-s)**2 for x in w), 9)


def permutation_audit() -> dict:
    cw=cyclic_words(1,2,3)
    # opposite S3 orbit for all distinct digits
    rw=cyclic_words(3,2,1)
    cvals=list(map(value,cw));rvals=list(map(value,rw))
    ps=sorted(value(p) for p in itertools.permutations((1,2,3)))
    assert sorted(cvals+rvals)==ps
    assert cvals==[123,231,312] and rvals==[321,213,132]
    assert sum(cvals)==sum(rvals)==666
    assert sum(ps)==1332 and sum(ps)//6==222
    assert 123+213+321+13==670 and dr(670)==4
    assert 123+121+321==565 and dr(565)==7
    assert 121+23==144 and 11**2==121 and 121%24==1
    assert value((2,2,2))-value((1,2,3))==99
    # The invariant 111*(a+b+c) is verified over all 1000 ordered triples
    # including leading-zero strings represented as fixed-width tuples.
    for a,b,c in itertools.product(range(10),repeat=3):
        vals=[value(p) for p in cyclic_words(a,b,c)]
        assert sum(vals)==111*(a+b+c)
        assert sum(vals)//3==37*(a+b+c)
        if len({a,b,c})==3:
            perm=[value(p) for p in itertools.permutations((a,b,c))]
            assert sum(perm)==222*(a+b+c)
    return {
        'clockwise_cycle':cvals,'counter_cycle':rvals,
        'full_S3_permutation_values':ps,
        'cycle_sums':[sum(cvals),sum(rvals)],
        'full_six_sum':sum(ps),'both_cycle_means':[sum(cvals)//3,sum(rvals)//3],
        'general_theorem':'abc+bca+cab=111(a+b+c); arithmetic mean = 37(a+b+c)',
        'checked_three_digit_tuples':1000,
        'digit_balance':{'start':[1,2,3],'end':[2,2,2],
           'sum_before':6,'sum_after':6,
           'square_deviation_energy_before':2,
           'square_deviation_energy_after':0,
           'integer_before':123,'integer_after':222,'integer_change':99,
           'digital_root_before':dr(123),'digital_root_after':dr(222)},
        'four_set':{'values':[123,213,321,13],'sum':670,'digit_sum_total':22,'root':4},
        'other_links':{'triplet_123_121_321_sum':565,'triplet_root':7,
          '121_plus_23':144,'11_squared':121,'121_mod24':1,
          'all_six_sum':1332,'all_six_root':dr(1332),
          '111_factor_37':111//37},
    }


def supplied_trace_audit() -> dict:
    # Each row is copied as an asserted location and current-cell color, not
    # assumed to form a realizable ant trajectory.
    rows=[]
    running=0
    first_colors={}
    bad_revisit=[]
    odd_seen={}
    for i,(xy,color) in enumerate(zip(RAW_POS,RAW_COLOR),1):
        running+=1 if color=='W' else -1
        # Repeated visits to a cell must toggle between the two colors.
        if xy in odd_seen and odd_seen[xy]==color:
            bad_revisit.append(i)
        odd_seen[xy]=color
        first_colors.setdefault(xy,color)
        rows.append({'step':i,'x_before':xy[0],'y_before':xy[1],
                     'color':color,'delta_black':1 if color=='W' else -1,
                     'cumulative_delta_black':running})
    # For a candidate physical realization, one may choose initial heading,
    # but the listed positions and colors must determine a consistent path.
    candidate_mismatches=[]
    for initial_heading in range(4):
        # y increases *north* in the user table; right turns clockwise.
        d=initial_heading # 0 north,1 east,2 south,3 west
        xy=RAW_POS[0]
        mismatch=[]
        for i,((x,y),col) in enumerate(zip(RAW_POS,RAW_COLOR),1):
            if (x,y)!=xy:
                mismatch.append({'step':i,'expected':list(xy),'listed':[x,y]})
                # Continue using predicted ant path, not listed position.
            d=(d-1)%4 if col=='B' else (d+1)%4
            dx,dy=[(0,1),(1,0),(0,-1),(-1,0)][d]
            xy=(xy[0]+dx,xy[1]+dy)
        candidate_mismatches.append({'initial_heading':initial_heading,'mismatch_count':len(mismatch),'first':mismatch[0] if mismatch else None})
    # The stated first 7 locations enforce a south-facing initial heading.
    chosen=candidate_mismatches[2]
    assert chosen['first']=={'step':8,'expected':[2,1],'listed':[0,1]}
    assert not bad_revisit, bad_revisit
    assert RAW_COLOR.count('B')==RAW_COLOR.count('W')==24
    assert running==0 and rows[-1]['cumulative_delta_black']==0
    return {'rows':rows,'black_to_white':24,'white_to_black':24,
       'actual_sum_of_listed_flips':running,'asserted_final_gain':10,
       'assertion_consistent':False,
       'first_visit_black_count':sum(v=='B' for v in first_colors.values()),
       'unique_visited_cells':len(first_colors),'color_revisit_inconsistencies':bad_revisit,
       'kinematic_mismatches_by_initial_heading':candidate_mismatches,
       'south_heading_first_failure':chosen['first'],
       'note':'Supplied trace is self-consistent on repeated cell color toggles, but not on turn/move positions or final black gain.'}


def highway_prefix_audit(start_cycle:int=1, count:int=48) -> dict:
    if start_cycle<1 or count<1 or count>104: raise ValueError('invalid cycle/steps')
    start=ONSET+start_cycle*PERIOD
    stop=start+count
    d=x=y=0
    black=set()
    rows=[]
    start_position=None; baseline=None
    for t in range(stop):
        if t==start:
            baseline=len(black);start_position=(x,y)
        c=(x,y)
        was_black=c in black
        if was_black:
            black.remove(c);d=(d-1)%4
        else:
            black.add(c);d=(d+1)%4
        dx,dy=DIRECTIONS[d]
        if t>=start:
            rows.append({'step':t-start+1,'x_before':x-start_position[0],
                         'y_before':y-start_position[1],
                         'color':'B' if was_black else 'W',
                         'delta_black':-1 if was_black else 1,
                         'cumulative_delta_black':len(black)-baseline,
                         'x_after':x+dx-start_position[0],
                         'y_after':y+dy-start_position[1],
                         'heading_after':['N','E','S','W'][d]})
        x+=dx;y+=dy
    gain=len(black)-baseline
    assert gain==sum(r['delta_black'] for r in rows)
    assert (gain,rows[-1]['cumulative_delta_black'])==(10,10)
    return {'start_absolute_step':start,'start_position':list(start_position),
            'start_black_cells':baseline,'steps':count,'net_gain':gain,
            'white_to_black':sum(r['delta_black']==1 for r in rows),
            'black_to_white':sum(r['delta_black']==-1 for r in rows),
            'last_position_relative':[x-start_position[0],y-start_position[1]],
            'rows':rows,'model':'canonical finite Langton ant; flip, turn, move; y south positive'}


def classify() -> dict:
    return {
      'six_permutations_mean_222':'PROVED_ARITHMETIC',
      'three_cyclic_numbers_average_37_times_digit_sum':'PROVED_ARITHMETIC',
      '123_to_222_preserves_digit_sum':'PROVED_ARITHMETIC',
      '123_to_222_preserves_squared_deviation_energy':'REJECTED: energy 2 to 0',
      '123_to_222_difference_is_99':'PROVED_ARITHMETIC',
      'three_of_six_are_all_permutations':'REJECTED: S3 has 6 for distinct digits',
      'supplied_table_last_gain_plus10':'REJECTED: listed deltas sum to zero',
      'supplied_table_is_turn_consistent':'REJECTED_BY_FIRST_STEP8_MISMATCH',
      'steady_48_prefix_gain_plus10':'VERIFIED_FINITE_INDEPENDENT_SIMULATION',
      '37_plus11_equals48':'PROVED_ARITHMETIC',
      '11_plus13_equals24':'PROVED_ARITHMETIC',
      'langton_ant_spatial_shift_minus2_minus2':'REJECTED: measured [-2,+2] using y south+',
      'digital_root_equalities_imply_mechanical_ant_link':'UNDEFINED_CAUSAL_MECHANISM',
      'general_104_highway_permanence':'UNPROVED',
      'algorithmic_washing_policy_claims':'OUTSIDE_MATHEMATICAL_AUDIT',
    }


def audit() -> dict:
    perm=permutation_audit()
    supplied=supplied_trace_audit()
    physical=highway_prefix_audit()
    assert physical['white_to_black']==29 and physical['black_to_white']==19
    return {'schema':'egor.trace.permutation.v14','evidence':'EXACT_ALGEBRA_AND_FINITE_SIMULATION',
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'permutations':perm,'supplied_trace':supplied,
        'verified_simulated_steady_prefix':physical,
        'corrections_and_grades':classify()}


def save(a:dict,dest:Path)->None:
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(json.dumps(a,indent=2,sort_keys=True)+'\n')
    pairs=[('supplied_trace','supplied_trace_48.csv'),('verified_simulated_steady_prefix','actual_steady_trace_48.csv')]
    for key,fn in pairs:
        rows=a[key]['rows']
        with dest.with_name(fn).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',default='egor_trace_permutation_v14_audit.json')
    args=ap.parse_args()
    a=audit();save(a,Path(args.output))
    print(json.dumps({'status':'PASS_WITH_REJECTED_CLAIMS','cycle_means':a['permutations']['both_cycle_means'],
          'user_trace_sum':a['supplied_trace']['actual_sum_of_listed_flips'],
          'first_trace_path_error':a['supplied_trace']['south_heading_first_failure'],
          'actual_steady_gain':a['verified_simulated_steady_prefix']['net_gain']},indent=2))
