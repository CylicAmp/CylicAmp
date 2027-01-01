#!/usr/bin/env python3
"""Igor v0.18: translated finite-support parity-mask theorem and extended Langton test.

Two separately written update loops compare full terminal black sets.
No finite run is a proof that Langton's highway lasts forever.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

ONSET = 9976
PERIOD = 104
D = (-2, 2)
DIRS = ((0, -1), (1, 0), (0, 1), (-1, 0))


def translate(S, j):
    return {(x + j*D[0], y + j*D[1]) for x, y in S}


def fingerprint(S):
    h = hashlib.sha256()
    for x, y in sorted(S):
        h.update(f'{x},{y}\n'.encode('ascii'))
    return h.hexdigest()


def independent_complex(steps, boundaries):
    """Different state encoding and update: complex arithmetic, direction rotation."""
    z = 0j
    direction = -1j
    B = set()
    samples = {}
    for t in range(steps):
        if z in B:
            B.remove(z)
            direction *= -1j
        else:
            B.add(z)
            direction *= 1j
        z += direction
        if t+1 in boundaries:
            samples[t+1] = {'black_count':len(B),'x':int(z.real),'y':int(z.imag)}
    return {(int(z.real),int(z.imag)) for z in B}, (int(z.real),int(z.imag)), samples


def possible_translations_intersecting(A, M):
    """Exhaust ALL nonnegative j with (M+jD) intersecting finite A.

    Every intersection requires exactly b=m+jD for some b in A and m in M.
    A finite Cartesian-product enumeration therefore proves absence for ALL
    subsequent nonnegative translations, without extrapolating a finite range.
    """
    hist = Counter()
    for mx, my in M:
        for bx, by in A:
            v = mx-bx
            if v % 2: continue
            j = v//2
            if j >= 0 and by-my == 2*j:
                hist[j] += 1
    return dict(sorted(hist.items()))


def theorem_constants(B0, M):
    assert len(B0)==716 and len(M)==34
    shifted1 = translate(M,1)
    shifted2 = translate(M,2)
    overlap = {str(k):len(M & translate(M,k)) for k in range(1,5)}
    assert overlap=={'1':12,'2':3,'3':0,'4':0},overlap
    triple = len(M & shifted1 & shifted2)
    assert triple==2,triple
    hits = possible_translations_intersecting(B0,M)
    assert hits=={0:12,1:3},hits
    B0M01 = len(B0 & M & shifted1)
    assert B0M01==2,B0M01
    # For j>=3, supports have disjoint x-ranges: M's x-span is 5 and
    # |3*D_x|=6 > 5; so only two prior translates affect a new mask.
    width = max(x for x,y in M)-min(x for x,y in M)
    assert width==5 and abs(3*D[0])>width
    prior_xor_intersection = overlap['1']+overlap['2']-2*triple
    assert prior_xor_intersection==11
    first_changed = len(M)
    second_changed = 2*len(M)-2*overlap['1']
    later_increment = len(M)-2*prior_xor_intersection
    lost_after_second = hits[0]+hits[1]-2*B0M01
    assert (first_changed,second_changed,later_increment,lost_after_second)==(34,44,12,11)
    return {
        'period':PERIOD,'shift':list(D),'mask_size':len(M),
        'max_mask_x_span':width,
        'mask_overlap_at_shift_k':overlap,
        'triple_consecutive_mask_intersection':triple,
        'initial_black_intersections_all_nonnegative_shifts':{str(k):v for k,v in hits.items()},
        'onset_black_both_first_two_masks':B0M01,
        'new_mask_intersection_with_prior_xor_for_n_ge_3':prior_xor_intersection,
        'first_changed':first_changed,'second_changed':second_changed,
        'increment_changed_per_later_cycle':later_increment,
        'old_black_now_white_for_n_ge_2':lost_after_second,
        'conditional_changed_formula':'12*n+20 for n>=2',
        'conditional_black_formula':'714+12*n for n>=1',
        'conditional_claim':'For every n if the actual ant continues to have cycle parity masks M+j*(-2,2); not a proof of future highway persistence.',
        'proof_of_no_future_B0_overlap':'Exhaustive finite b-m=j*(-2,2) test for every b in B0, m in M.'
    }


def simulate(steps:int=1000000, compare=True):
    if steps < ONSET + 3*PERIOD:
        raise ValueError('need at least 3 complete highway cycles')
    black = set()
    x=y=d=0
    B0 = None
    M = None
    start_x=start_y=0
    per_cycle_mask=set()
    changed=set()
    old_black_lost=0
    sample_ks={1,2,3,37,100,1000}
    completed=(steps-ONSET)//PERIOD
    sample_ks.add(completed)
    samples=[]
    rejected=Counter()
    hist=Counter()
    for t in range(steps):
        if t==ONSET:
            B0=set(black)
        if t >= ONSET and (t-ONSET)%PERIOD==0:
            start_x,start_y=x,y
            per_cycle_mask.clear()
        cell=(x,y)
        prior=cell in black
        if t>=ONSET:
            if cell in per_cycle_mask: per_cycle_mask.remove(cell)
            else: per_cycle_mask.add(cell)
            if cell in changed:changed.remove(cell)
            else:changed.add(cell)
            if cell in B0:old_black_lost += 1 if prior else -1
        if prior:
            black.remove(cell)
            d=(d-1)%4
        else:
            black.add(cell)
            d=(d+1)%4
        dx,dy=DIRS[d]
        x+=dx;y+=dy
        if t>=ONSET and (t+1-ONSET)%PERIOD==0:
            k=(t+1-ONSET)//PERIOD
            if M is None:
                M=set(per_cycle_mask)
            expected=translate(M,k-1)
            if per_cycle_mask != expected:rejected['mask_translation']+=1
            if (x-start_x,y-start_y)!=D:rejected['displacement']+=1
            if len(black)!=714+12*k:rejected['black_affine']+=1
            if k>=2:
                if len(changed)!=12*k+20:rejected['difference_affine']+=1
                if old_black_lost!=11:rejected['old_black_invariant']+=1
            if k in sample_ks:
                samples.append({'cycle':k,'time':t+1,'black':len(black),'changed_from_onset':len(changed),
                                'onset_black_now_white':old_black_lost,'mask_cells':len(per_cycle_mask),
                                'x':x,'y':y,'heading':d})
            hist[old_black_lost]+=1
    assert B0 is not None and M is not None
    assert not rejected,dict(rejected)
    const=theorem_constants(B0,M)
    sample_times={ONSET+PERIOD*k for k in sample_ks}
    sample_times.add(steps)
    if compare:
        second_B, second_pos, second_samples=independent_complex(steps,sample_times)
        assert black==second_B,'independent full final black set differs'
        assert (x,y)==second_pos
        for r in samples:
            q=second_samples[r['time']]
            assert (q['black_count'],q['x'],q['y'])==(r['black'],r['x'],r['y'])
    else:
        second_samples={}
    return {
      'schema':'igor.langton.paritymask.v18',
      'evidence_grade':'CONDITIONAL_THEOREM_PLUS_FINITE_SIMULATION',
      'actual_steps_simulated':steps,'onset':ONSET,'onset_black_count':len(B0),
      'completed_cycles':completed,'remaining_moves':(steps-ONSET)%PERIOD,
      'verification':{'all_cycle_masks_translate':not bool(rejected),
         'rejected_cycles':dict(rejected),'independent_oracle_enabled':compare,
         'independent_full_final_grid_equal':True if compare else None,
         'independent_sample_count':len(second_samples)},
      'theorem_constants':const,
      'final':{'black':len(black),'x':x,'y':y,'heading':d,
               'black_grid_sha256':fingerprint(black)},
      'boundary_black_lost_histogram':{str(k):v for k,v in sorted(hist.items())},
      'sample_boundaries':samples,
      'limits':['Mask recurrence checked only in the simulated window.',
                'The all-n algebra is conditional on continuing recurrence.',
                'No simulated finite run proves Langton highway permanence.']
    }


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--steps',type=int,default=1000000)
    ap.add_argument('--out',default='igor_langton_mask_v18_audit.json')
    ap.add_argument('--csv',default='igor_langton_mask_v18_boundaries.csv')
    ap.add_argument('--no-second-oracle',action='store_true')
    args=ap.parse_args()
    r=simulate(args.steps,compare=not args.no_second_oracle)
    Path(args.out).write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
    with open(args.csv,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(r['sample_boundaries'][0]));w.writeheader();w.writerows(r['sample_boundaries'])
    print(json.dumps({'status':'PASS', 'steps':r['actual_steps_simulated'],
      'cycles':r['completed_cycles'],'black_final':r['final']['black'],
      'independent_equal':r['verification']['independent_full_final_grid_equal'],
      'mask_formula':'12*n+20','black_formula':'714+12*n'},indent=2))

if __name__=='__main__':main()
