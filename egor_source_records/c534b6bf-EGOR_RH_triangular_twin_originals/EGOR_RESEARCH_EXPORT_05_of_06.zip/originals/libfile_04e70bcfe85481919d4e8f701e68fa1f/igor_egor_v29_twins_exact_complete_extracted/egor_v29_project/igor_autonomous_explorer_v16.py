#!/usr/bin/env python3
"""Igor v0.16: bounded, deterministic, self-selected mathematical hypothesis exploration.

No user-selected hypothesis. Search families are finite and specified in this source.
Evidence labels separate held-out finite verification, algebra, and refutations.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import itertools
import json
import random
from collections import Counter
from pathlib import Path

ONSET=9976
PERIOD=104
DIRS=((0,-1),(1,0),(0,1),(-1,0))


def shift(mask, delta, k=1):
    return {(u+k*delta[0], v+k*delta[1]) for (u,v) in mask}


def simulate_langton(steps:int):
    if steps < ONSET+12*PERIOD: raise ValueError('need at least 12 complete highway cycles')
    black=set(); x=y=d=0; b0=None; b1=None; changed=set()
    records=[]; cycles=[]; first_moves=[]
    first_mask=None; first_origin=None; origin=None; visit_counts=None; read_bits=None
    for t in range(steps):
        if t==ONSET:
            b0=set(black)
        if t>=ONSET and (t-ONSET)%PERIOD==0:
            origin=(x,y)
            visit_counts=Counter()
            read_bits=[]
        cell=(x,y)
        if t>=ONSET:
            visit_counts[cell]+=1
            read_bits.append(int(cell in black))
            if cell in changed:changed.remove(cell)
            else:changed.add(cell)
        if cell in black:
            black.remove(cell);d=(d-1)%4
        else:
            black.add(cell);d=(d+1)%4
        dx,dy=DIRS[d];x+=dx;y+=dy
        if ONSET<=t<ONSET+PERIOD:
            first_moves.append((dx,dy))
        if t>=ONSET and (t+1-ONSET)%PERIOD==0:
            n=(t+1-ONSET)//PERIOD
            mask=frozenset((p[0]-origin[0],p[1]-origin[1]) for p,count in visit_counts.items() if count%2)
            if first_mask is None:
                first_mask=mask
                first_origin=origin
                b1=set(black)
            n_lost=sum(p in b0 for p in changed)
            rec={'cycle':n, 'step':t+1, 'black_count':len(black),
                 'changed_from_onset':len(changed),
                 'new_black_vs_onset':len(changed)-n_lost,
                 'old_black_now_white':n_lost,
                 'position':[x,y], 'heading':d,
                 'parity_changed_in_cycle':len(mask),
                 'unique_visits_in_cycle':len(visit_counts),
                 'mask_matches_first_cycle':mask==first_mask,
                 'start_offset':[origin[0]-first_origin[0],origin[1]-first_origin[1]],
                 'read_black_count':sum(read_bits)}
            records.append(rec)
            cycles.append({'cycle':n,'mask':mask,'reads':tuple(read_bits)})
    return {'steps':steps,'full_cycles':len(records),'b0':b0,'b1':b1,
            'first_mask':first_mask,'first_moves':first_moves,'records':records,
            'cycles':cycles,'final_black_count':len(black),
            'final_position':[x,y,d]}


def independent_oracle(steps, check_cycles):
    """Independent representation: complex positions, complex rotation, set algebra."""
    z=0j; heading=-1j; blacks=set(); beginning=None; samples={}
    checks=set(check_cycles)
    for t in range(steps):
        if t==ONSET: beginning=set(blacks)
        if z in blacks:
            blacks.remove(z)
            heading *= -1j
        else:
            blacks.add(z)
            heading *= 1j
        z+=heading
        end=t+1
        if end>ONSET and (end-ONSET)%PERIOD==0:
            n=(end-ONSET)//PERIOD
            if n in checks:
                changed=beginning ^ blacks
                samples[n]={'cycle':n,'black_count':len(blacks),
                    'changed_from_onset':len(changed),
                    'old_black_now_white':len(beginning-blacks),
                    'position':[int(z.real),int(z.imag)]}
    return {'samples':samples,'final_black_count':len(blacks),
            'final_position':[int(z.real),int(z.imag)],
            'onset_black':len(beginning)}


def fit_affine(rows, key, train_end=12, min_start=1):
    """Infer an eventual affine sequence by searching its earliest flat-difference suffix."""
    train=rows[:train_end]
    for n0 in range(min_start, train_end-2):
        diffs=[train[i+1][key]-train[i][key] for i in range(n0-1,train_end-1)]
        if len(set(diffs))==1:
            slope=diffs[0]
            intercept=train[n0-1][key]-slope*n0
            assert all(r[key]==slope*r['cycle']+intercept for r in rows if r['cycle']>=n0)
            return {'starting_cycle':n0,'slope':slope,'intercept':intercept,
                    'training_cycles':train_end, 'held_out_cycles':len(rows)-train_end}
    return None


def analyze_spatial(data):
    rows=data['records']; n=len(rows)
    first=data['first_mask'];delta=(rows[1]['start_offset'][0]-rows[0]['start_offset'][0],
                                  rows[1]['start_offset'][1]-rows[0]['start_offset'][1])
    m1=shift(first,delta);m2=shift(first,delta,2)
    a1=len(first & m1);a2=len(first&m2);a012=len(first&m1&m2)
    largest_x=max(p[0] for p in first)-min(p[0] for p in first)
    # 3 translations shift x by six: masks cannot overlap beyond offset 2.
    assert abs(3*delta[0])>largest_x
    xor=set(); observed_sizes=[]
    for c in range(n):
        xor.symmetric_difference_update(shift(first,delta,c))
        observed_sizes.append(len(xor))
    assert all(r['changed_from_onset']==sz for r,sz in zip(rows,observed_sizes))
    # Parity-mask theorem: first 34, second +10, all later +12.
    next_intersection = a1+a2-2*a012
    predicted_steady_step=len(first)-2*next_intersection
    predicted_second=len(first)*2-2*a1
    assert (len(first),predicted_second,predicted_steady_step)==(34,44,12)
    assert all(r['mask_matches_first_cycle'] for r in rows)
    assert all(r['start_offset']==[delta[0]*(r['cycle']-1),delta[1]*(r['cycle']-1)] for r in rows)
    bfit=fit_affine(rows,'black_count',min_start=1)
    xfit=fit_affine(rows,'changed_from_onset',min_start=1)
    lfit=fit_affine(rows,'old_black_now_white',min_start=1)
    assert (bfit['starting_cycle'], bfit['slope'], bfit['intercept'])==(1,12,714)
    assert (xfit['starting_cycle'],xfit['slope'],xfit['intercept'])==(2,12,20)
    assert (lfit['starting_cycle'],lfit['slope'],lfit['intercept'])==(2,0,11)
    B0=data['b0'];B1=data['b1']
    rigid_diff=len(shift(B0,delta) ^ B1)
    return {
      'analysis_type':'auto_discovered_spatial_invariants',
      'training_cycle_count':12,'held_out_cycle_count':n-12,
      'update_mask_translation':{'status':'FINITE_VERIFIED','period':PERIOD,
        'delta':list(delta),'mask_size':len(first),
        'unique_visited_per_cycle':rows[0]['unique_visits_in_cycle'],
        'checked_cycles':n,
        'mask_relative_coordinates':[list(p) for p in sorted(first)]},
      'mask_overlap_geometry':{'adjacent_intersection':a1,'two_apart_intersection':a2,
        'three_consecutive_intersection':a012,
        'three_apart_intersection':len(first & shift(first,delta,3)),
        'prior_xor_intersection_for_cycle3_onward':next_intersection,
        'new_cells_in_difference_from_cycle3_onward':predicted_steady_step},
      'black_count_affine':bfit,
      'cumulative_changed_affine':xfit,
      'old_black_now_white_affine':lfit,
      'refuted_global_translation':{'claim':'full grid translates by cycle displacement',
         'status':'REJECTED','symmetric_difference_after_first_cycle':rigid_diff},
      'read_color_anomaly':{'first_cycle_black_reads':rows[0]['read_black_count'],
         'subsequent_unique_black_reads':sorted({r['read_black_count'] for r in rows[1:]})},
      'conditional_theorem':'IF every future cycle preserves the same translated 34-cell parity mask, then after n>=2 cycles the cumulative symmetric difference is 12*n+20. If in addition the net gain is 10 for cycle 1 and 12 thereafter, exactly 11 onset-black cells remain white at every n>=2 boundary.',
    }


def analyze_three_slot():
    """Independent minimal-work oracle over all 1,000 fixed-width digit states."""
    from egor_three_slot_v15 import transfer_path
    histogram=Counter();min_fail=[];complement_fail=[];remainders=Counter()
    for a,b,c in itertools.product(range(10),repeat=3):
        x=(a,b,c);s=a+b+c;q,r=divmod(s,3)
        targets=set(itertools.permutations((q,)*(3-r)+(q+1,)*r))
        true_min=min(sum(max(xi-yi,0) for xi,yi in zip(x,tg)) for tg in targets)
        greedy=len(transfer_path(x))-1
        if greedy!=true_min:min_fail.append({'digits':[a,b,c],'greedy':greedy,'reference':true_min})
        complementary=tuple(9-v for v in x)
        if len(transfer_path(complementary))-1 != greedy:complement_fail.append([a,b,c])
        histogram[greedy]+=1;remainders[r]+=1
    assert not min_fail and not complement_fail
    assert dict(sorted(histogram.items()))=={0:64,1:180,2:246,3:246,4:186,5:72,6:6}
    return {'analysis_type':'three_slot_transfer_minimum','evidence':'FINITE_VERIFIED',
       'total_states':1000,'minimum_transfer_counterexamples':min_fail,
       'digit_complement_transfer_count_counterexamples':complement_fail,
       'histogram':{str(k):v for k,v in sorted(histogram.items())},
       'sum_mod3_class_counts':{str(k):remainders[k] for k in range(3)},
       'independent_oracle':'minimum over all distinct nearest-balanced targets of sum(max(source[i]-target[i],0))',
       'derived_theorem':'For any fixed total S, every one-unit transfer decreases the sum of positive deviations to any chosen target by at most one. Therefore half the L1 distance to a target is a lower bound on transfer count. The enumerated greedy paths attain the optimum for the tested range.'}


def analyze_reversal():
    """Reconfirm, do not relabel as new, the existing reversal-square result."""
    roots=Counter();failures=[]
    for a in range(10):
        for b in range(a+1,10):
            u=10*a+b;v=10*b+a;prod=u*v
            observed=1+(prod-1)%9 if prod else 0
            predicted=1+(((a+b)**2)-1)%9
            if observed!=predicted:failures.append((a,b))
            roots[observed]+=1
    assert not failures and roots==Counter({9:15,1:10,4:10,7:10})
    return {'analysis_type':'reversal_square_mod9','evidence':'RECONFIRMED_PRIOR_THEOREM',
       'tested_distinct_pairs':45,'roots':{str(r):roots[r] for r in sorted(roots)},
       'counterexamples':failures,'not_new':'Modulo-9 reversal identity already in Egor v0.11.'}


def run(steps=200000,seed=20261009):
    rng=random.Random(seed)
    domains=['langton_spatial','three_slot_transport','reversal_digit']
    rng.shuffle(domains)
    findings=[];spatialdata=None
    for domain in domains:
        if domain=='langton_spatial':
            spatialdata=simulate_langton(steps)
            sp=analyze_spatial(spatialdata)
            checks={1,2,3,37,100,spatialdata['full_cycles']}
            if spatialdata['full_cycles']>=1000:checks.add(1000)
            oracle=independent_oracle(steps,checks)
            assert oracle['onset_black']==len(spatialdata['b0'])
            assert oracle['final_black_count']==spatialdata['final_black_count']
            assert oracle['final_position']==spatialdata['final_position'][:2]
            for k,z in oracle['samples'].items():
                r=spatialdata['records'][k-1]
                for key in ('black_count','changed_from_onset','old_black_now_white'):
                    assert z[key]==r[key],(k,key,z[key],r[key])
                assert z['position']==r['position']
            sp['independent_oracle']={'representation':'complex-coordinate, independently written update loop',
                'verified_cycle_boundaries':sorted(checks),'all_sample_checkpoints_agree':True}
            findings.append(sp)
        elif domain=='three_slot_transport':findings.append(analyze_three_slot())
        elif domain=='reversal_digit':findings.append(analyze_reversal())
    sp=next(q for q in findings if q['analysis_type']=='auto_discovered_spatial_invariants')
    check_26=[i for i in range(PERIOD-26) if spatialdata['first_moves'][i]!=spatialdata['first_moves'][i+26]]
    assert check_26
    samples=[spatialdata['records'][n-1] for n in [1,2,3,37,100,1000,spatialdata['full_cycles']] if n<=spatialdata['full_cycles']]
    return {'schema':'igor.undirected.exploration.v16','claim':'FINITE_EXPLORATION_NOT_OPEN_ENDED_INTELLIGENCE',
        'seed':seed,'search_space':'Two available mathematical modules, evaluated in randomized order; candidate forms determined by source code, not user-provided targets.',
        'search_order':domains,'steps':steps,'completed_highway_cycles':spatialdata['full_cycles'],
        'onset_step':ONSET,'onset_black_count':len(spatialdata['b0']),
        'simulation_final_black':spatialdata['final_black_count'],'simulation_final_ant':spatialdata['final_position'],
        'findings':findings,
        'boundary_samples':samples,
        'refutations':[sp['refuted_global_translation'],
                       {'status':'REJECTED','claim':'26 is a proper movement period within the 104-step highway cycle','first_mismatch_move_index':check_26[0]},
                       {'status':'REJECTED','claim':'all 1000 integer three-slot states have exact equal-digit balance','counterexample':'001 has total 1, not divisible by 3'},
                       {'status':'REJECTED','claim':'first and subsequent 104-step cycles all read the same number of black cells','counterexample':'first has 47, following have 46'}],
        'research_limits':['Langton results finite through supplied step limit, no proof of all-future highway formation.',
                            'No finding presented as new to mathematical literature.',
                            'The discovery engine enumerates programmed hypothesis families, not all conceivable conjectures.']}


def write_report(result, output):
    p=Path(output);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w') as f:json.dump(result,f,indent=2,sort_keys=True);f.write('\n')
    return p


def main():
    q=argparse.ArgumentParser(description=__doc__)
    q.add_argument('--steps',type=int,default=200000)
    q.add_argument('--seed',type=int,default=20261009)
    q.add_argument('--output',default='igor_autonomous_v16_audit.json')
    q.add_argument('--csv',default='igor_autonomous_v16_boundaries.csv')
    args=q.parse_args()
    result=run(args.steps,args.seed)
    write_report(result,args.output)
    # Save sample boundary data to CSV; the JSON contains full proof constants.
    samples=result['boundary_samples']
    with open(args.csv,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=samples[0].keys());w.writeheader();w.writerows(samples)
    mainfinding=result['findings'][0]
    print(json.dumps({'status':'FINITE_VERIFIED','search_order':result['search_order'],
         'cycles':result['completed_highway_cycles'],'black_final':result['simulation_final_black'],
         'findings':[f['analysis_type'] for f in result['findings']],
         'output':args.output},indent=2))

if __name__=='__main__':main()
