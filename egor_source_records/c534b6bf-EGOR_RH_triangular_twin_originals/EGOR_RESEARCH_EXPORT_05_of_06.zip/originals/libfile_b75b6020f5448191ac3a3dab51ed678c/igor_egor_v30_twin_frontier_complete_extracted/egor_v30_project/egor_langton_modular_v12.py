#!/usr/bin/env python3
"""Finite, reproducible Langton-ant highway/modular audit.

Evidence classification: VERIFIED_FINITE for trajectory, arithmetic theorem
for congruence claims conditional on an observed displacement. Does NOT prove
highway permanence for an arbitrary unbounded future.

Convention: heading 0=N=(0,-1), 1=E, 2=S, 3=W. White turns right,
black turns left, flip current cell then move, destination records heading.
"""
from __future__ import annotations
from collections import Counter
from pathlib import Path
from hashlib import sha256
import argparse, csv, json

DIRS = ((0,-1),(1,0),(0,1),(-1,0))
ONSET = 9976
PERIOD = 104

def root(n:int)->int:
    """Ordinary digital root of a nonnegative integer (0 maps to 0)."""
    if n<0: raise ValueError('root requires nonnegative integer')
    return 0 if n==0 else 1+(n-1)%9

def residue_as_root(r:int)->int:
    """Represent residue class 0 mod 9 by 9; *not* dr(0)."""
    return 9 if r%9==0 else r%9

def find_onset(seq, period, min_cycles=2):
    """First periodic suffix with at least min_cycles observed periods."""
    if len(seq)<period*min_cycles:return None
    last_bad=max((i for i in range(len(seq)-period) if seq[i]!=seq[i+period]),default=-1)
    s=last_bad+1
    return s if len(seq)-s>=period*min_cycles else None

def audit(steps=200000):
    if steps<ONSET+2*PERIOD:raise ValueError('need at least two complete highway cycles')
    x=y=d=0
    black=set()
    trail=[(0,0,0)]
    moves=[]
    count_at={}
    cycles=[]
    positions=[]
    parity=set()
    was_black={}
    visits=Counter()
    gross_white_black=0
    gross_black_white=0
    black_at_onset=None
    black_at_first_end=None
    for i in range(steps):
        cell=(x,y)
        if i>=ONSET:
            visits[cell]+=1
            if cell not in was_black: was_black[cell]=cell in black
            if cell in parity: parity.remove(cell)
            else: parity.add(cell)
        if cell in black:
            if i>=ONSET:gross_black_white+=1
            black.remove(cell)
            d=(d-1)%4
        else:
            if i>=ONSET:gross_white_black+=1
            black.add(cell)
            d=(d+1)%4
        dx,dy=DIRS[d]
        x+=dx; y+=dy
        moves.append((dx,dy))
        trail.append((x,y,d))
        if i+1==ONSET:
            black_at_onset=set(black)
        if i+1==ONSET+PERIOD:
            black_at_first_end=set(black)
        if i+1>=ONSET and (i+1-ONSET)%PERIOD==0:
            t=i+1
            count_at[t]=len(black)
            positions.append((t,x,y,d))
            if t>ONSET:
                start=trail[t-PERIOD]
                net_white_black=sum(not was_black[cell] for cell in parity)
                net_black_white=sum(was_black[cell] for cell in parity)
                unique_cells=len(visits)
                odd=len(parity)
                cycles.append(dict(start=t-PERIOD,end=t,
                                   displacement=[x-start[0],y-start[1]],
                                   flips=PERIOD,odd_changed_cells=odd,
                                   gross_white_to_black=gross_white_black,
                                   gross_black_to_white=gross_black_white,
                                   net_white_to_black=net_white_black,
                                   net_black_to_white=net_black_white,
                                   net_gain=net_white_black-net_black_white,
                                   distinct_visited=unique_cells,
                                   visits_histogram={str(k):v for k,v in sorted(Counter(visits.values()).items())}))
                assert gross_white_black+gross_black_white==PERIOD
                assert gross_white_black-gross_black_white==net_white_black-net_black_white
                parity.clear(); was_black.clear(); visits.clear()
                gross_white_black=gross_black_white=0
    assert black_at_onset is not None and black_at_first_end is not None
    period_onset=find_onset(moves,PERIOD)
    direction_onset=find_onset([p[2] for p in trail],PERIOD)
    complete=(steps-ONSET)//PERIOD
    assert len(cycles)==complete
    blocks=[]
    for j in range(4):
        block=moves[ONSET+j*26:ONSET+(j+1)*26]
        assert len(block)==26
        blocks.append(dict(index=j+1,start_step=ONSET+j*26,
                           end_step=ONSET+(j+1)*26,
                           displacement=[sum(u[0] for u in block),sum(u[1] for u in block)],
                           counts={str(u):block.count(u) for u in DIRS},
                           start_heading=trail[ONSET+j*26][2],
                           end_heading=trail[ONSET+(j+1)*26][2]))
    cycle_moves=moves[ONSET:ONSET+PERIOD]
    proper_divisors=[p for p in range(1,PERIOD) if PERIOD%p==0]
    false_periods=[p for p in proper_divisors if all(cycle_moves[i]==cycle_moves[i%p] for i in range(PERIOD))]
    assert not false_periods
    boundary_residues=[]
    for k in range(10):
        t=ONSET+k*PERIOD
        a,b,_=trail[t]
        boundary_residues.append(dict(k=k,step=t,x=a,y=b,
            time_root=root(t),x_plus_y=a+b,x_plus_y_residue=(a+b)%9,
            x_minus_y=a-b,x_minus_y_residue=(a-b)%9,
            invariant_diff_minus_time=(a-b-t)%9))
    source_file=Path(__file__)
    result={
      'schema':'egor.langton.modular.v12',
      'evidence_grade':'VERIFIED_FINITE',
      'model':'Langton left on black/right on white; flip then move; x east, y south',
      'steps':steps,'onset_moves':period_onset,'onset_heading':direction_onset,
      'onset_coords':list(trail[ONSET][:2]),'period':PERIOD,
      'period_root':root(PERIOD),'full_cycles':complete,
      'remaining_moves':(steps-ONSET)%PERIOD,
      'cycle_displacement':cycles[0]['displacement'],
      'manhattan_norm':sum(map(abs,cycles[0]['displacement'])),
      'squared_euclidean_norm':sum(v*v for v in cycles[0]['displacement']),
      'coordinate_sum_invariant_at_cycle_boundaries':sum(trail[ONSET][:2]),
      'coordinate_difference_step_mod9':(cycles[0]['displacement'][0]-cycles[0]['displacement'][1])%9,
      'period_step_mod9':PERIOD%9,
      'time_and_diff_same_mod9_increment':(cycles[0]['displacement'][0]-cycles[0]['displacement'][1]-PERIOD)%9==0,
      'cycle_movement_minimal_proper_periods':false_periods,
      'subblocks_26':blocks,
      'cycle_gain_counts':dict(sorted(Counter(c['net_gain'] for c in cycles).items())),
      'steady_cycle_count':sum(c['net_gain']==12 for c in cycles[1:]),
      'cycle_total_operations':104,'net_odd_cells_per_cycle':dict(sorted(Counter(c['odd_changed_cells'] for c in cycles).items())),
      'first_cycle_cell_changes':{k:cycles[0][k] for k in ('gross_white_to_black','gross_black_to_white','net_white_to_black','net_black_to_white','net_gain','distinct_visited','visits_histogram')},
      'steady_cycle_cell_changes':{k:cycles[1][k] for k in ('gross_white_to_black','gross_black_to_white','net_white_to_black','net_black_to_white','net_gain','distinct_visited','visits_histogram')},
      'snapshot_symmetric_difference':len({(a-2,b+2) for a,b in black_at_onset} ^ black_at_first_end),
      'last_black':len(black),'last_ant':[x,y,d],
      'black_at_onset':len(black_at_onset),'black_at_first_cycle_end':len(black_at_first_end),
      'remainder_gain':len(black)-count_at[ONSET+complete*PERIOD],
      'boundary_modular_residues':boundary_residues,
      'hypotheses':{'periodic_movement_for_all_future_steps':'NOT_PROVED',
                    'four_congruent_quadrants':'REJECTED_BY_26_STEP_DISPLACEMENTS',
                    'whole_grid_rigidly_translates_each_cycle':'REJECTED_BY_SNAPSHOT'},
      'source_sha256':sha256(source_file.read_bytes()).hexdigest(),
    }
    assert period_onset==ONSET and direction_onset==ONSET+1
    assert all(c['displacement']==[-2,2] for c in cycles)
    assert all(c['odd_changed_cells']==34 for c in cycles)
    assert cycles[0]['net_gain']==10
    assert cycles[0]['gross_white_to_black']==57 and cycles[0]['gross_black_to_white']==47
    assert all(c['gross_white_to_black']==58 and c['gross_black_to_white']==46 for c in cycles[1:])
    assert all(c['net_gain']==12 for c in cycles[1:])
    assert all(c['net_white_to_black']==23 and c['net_black_to_white']==11 for c in cycles[1:])
    assert result['coordinate_sum_invariant_at_cycle_boundaries']==-24
    assert all(x['x_plus_y']==-24 and x['invariant_diff_minus_time']==1 for x in boundary_residues)
    return result

def save(result, output):
    dest=Path(output); dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    with dest.with_name(dest.stem+'_26step.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['index','start_step','end_step','dx','dy','start_heading','end_heading'])
        w.writeheader()
        for b in result['subblocks_26']:
            w.writerow({'index':b['index'],'start_step':b['start_step'],'end_step':b['end_step'],
                        'dx':b['displacement'][0],'dy':b['displacement'][1],
                        'start_heading':b['start_heading'],'end_heading':b['end_heading']})
    with dest.with_name(dest.stem+'_mod9.csv').open('w',newline='') as f:
        rows=result['boundary_modular_residues']; w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--steps',type=int,default=200000)
    parser.add_argument('--output',default='egor_langton_modular_v12_audit.json')
    a=parser.parse_args(); r=audit(a.steps);save(r,a.output)
    print(json.dumps({k:r[k] for k in ('steps','onset_moves','onset_heading','period','cycle_displacement','full_cycles','steady_cycle_count','cycle_gain_counts','last_black','last_ant','snapshot_symmetric_difference')},indent=2))
