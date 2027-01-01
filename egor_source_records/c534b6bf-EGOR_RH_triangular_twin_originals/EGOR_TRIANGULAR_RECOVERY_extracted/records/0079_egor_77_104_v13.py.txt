#!/usr/bin/env python3
"""Independent finite audit: arithmetic of 77/12/24, triangular triads,
Langton's-ant step markers modulo 13/37, and the conditional 10^18 count.

Use finite simulation for facts about trajectory; the large-step answer is
conditionally extrapolated, NOT a proof of infinite highway permanence.
Convention: x east+, y south+, ant starts at (0,0) heading north.
"""
from __future__ import annotations
import argparse
from hashlib import sha256
from pathlib import Path
import csv
import json

ONSET = 9976
PERIOD = 104
LARGE_N = 10**18


def dr(n: int) -> int:
    """Nonnegative integer digital root; maps zero to zero."""
    if not isinstance(n,int) or n<0:raise ValueError('nonnegative integer expected')
    return 0 if n==0 else 1+(n-1)%9


def triangular(n: int) -> int:
    if n<0:raise ValueError('n must be >=0')
    return n*(n+1)//2


def triad(n: int) -> int:
    return 3*(triangular(n)+1)


def triad_24_theorem(n: int) -> bool:
    return (triad(n)%24==0) == (n%16 in (5,10))


def triad_root_theorem(n: int) -> bool:
    expected=6 if n%3==1 else 3
    return dr(triad(n))==expected


def phase(n: int, k: int, modulus: int) -> int:
    return (n+PERIOD*k)%modulus


def simulate(steps: int, marks: set[int]) -> dict:
    """Independent ant implementation: complex coordinates/directions.

    With imaginary-positive as south, north is -1j. Turn-right multiplies
    heading by 1j, turn-left by -1j. Coordinates are always integral.
    """
    p=0j;direction=-1j;black=set(); sampled={}
    for t in range(1,steps+1):
        if p in black:
            black.remove(p);direction*=-1j
        else:
            black.add(p);direction*=1j
        p+=direction
        if t in marks:
            xy=[int(p.real),int(p.imag)]
            heading={-1j:'N',1:'E',1j:'S',-1:'W'}[direction]
            sampled[str(t)]={'position':xy,'heading':heading,'black':len(black)}
    return {'marks':sampled,'last_black':len(black),'last_position':[int(p.real),int(p.imag)],
            'last_heading':{-1j:'N',1:'E',1j:'S',-1:'W'}[direction]}


def calculate(experiment_steps: int=200000) -> dict:
    assert experiment_steps>=ONSET+PERIOD*38+48
    marks={ONSET,experiment_steps}
    for d in [13,26,39,52,65,72,77,78,91,96,104,104+48,208,208+48,104+37*104]:
        marks.add(ONSET+d)
    # 0 - 8 phase clock and 8x13 block partition
    for j in range(9):marks.add(ONSET+j*13)
    for k in range(10):marks.add(ONSET+k*PERIOD)
    for k in range(1,39):marks.add(ONSET+k*PERIOD)
    sim=simulate(experiment_steps,marks)
    observed=sim['marks']
    onset=observed[str(ONSET)]
    def diff(step):
        row=observed[str(ONSET+step)]
        return [row['position'][0]-onset['position'][0],row['position'][1]-onset['position'][1]]
    milestones={str(n):{'displacement':diff(n),'heading':observed[str(ONSET+n)]['heading'],
                       'black_gain_from_onset':observed[str(ONSET+n)]['black']-onset['black']}
                 for n in [0,72,77,96,104]}
    subblocks=[]
    for j in range(8):
        a,b=diff(13*j),diff(13*(j+1))
        subblocks.append({'index':j+1,'moves':13,'displacement':[b[0]-a[0],b[1]-a[1]]})
    starts=[observed[str(ONSET+PERIOD*k)]['black'] for k in range(39)]
    gains=[starts[j+1]-starts[j] for j in range(38)]
    assert gains[0]==10 and gains[1:]==[12]*37, gains
    assert milestones['104']['displacement']==[-2,2]
    assert observed[str(ONSET+PERIOD+48)]['black']-observed[str(ONSET+PERIOD)]['black']==10
    assert observed[str(ONSET+2*PERIOD+48)]['black']-observed[str(ONSET+2*PERIOD)]['black']==10
    assert all(triad_24_theorem(n) and triad_root_theorem(n) for n in range(10000))
    # Verified segment data (first cycle), not assumed geometric quadrants
    assert subblocks != [subblocks[0]]*8
    # CRT and exact arithmetic
    q,r=divmod(LARGE_N-ONSET,PERIOD)
    assert r==48 and q>1
    prefix48=observed[str(ONSET+PERIOD+48)]['black']-observed[str(ONSET+PERIOD)]['black']
    projected=onset['black']+10+12*(q-1)+prefix48
    assert projected==115384615384614952
    assert pow(10,18,13)==1 and pow(10,18,37)==1 and pow(10,18,481)==1
    assert pow(10,18,104)==40
    triad_rows=[{'n':n,'T':triangular(n),'apex':triangular(n)+1,'G':triad(n),
                 'remainder_12':triad(n)%12,'remainder_24':triad(n)%24,
                 'root':dr(triad(n)),'divisible_24':triad(n)%24==0} for n in range(2,55)]
    assert triad(15)==363 and triad(37)==2112 and triad(37)//24==88
    # 37 cycles from onset carry 10 + 36*12, but 37 stable cycles carry 37*12.
    assert starts[37]-starts[0]==442 and starts[38]-starts[1]==444
    grades={
      '77=3*24+5':'PROVED_ARITHMETIC',
      '104=77+27':'PROVED_ARITHMETIC',
      'triad_24_iff_n_mod16_in_5_10':'PROVED_ARITHMETIC',
      'triad_root_is_3_or_6':'PROVED_ARITHMETIC',
      'prime_gt3_square_mod24_1':'PROVED_ARITHMETIC_NECESSARY_NOT_SUFFICIENT_FOR_PRIMALITY',
      'onset_mod37_22':'REJECTED_REMAINDER_23',
      'n_mod5_in_0_5_is_triad24':'REJECTED_TRUE_PERIOD_16',
      'relative_72_returns_to_endpoint':'REJECTED_BY_SIMULATION',
      '13_step_blocks_are_equivalent_spatial_subcycles':'REJECTED_BY_DISPLACEMENT_TEST',
      'full_highway_permanent':'UNPROVED',
      'black_at_10^18':'CONDITIONAL_EXTRAPOLATION',
      'base10_2_5_digit_sum_7':'REPRESENTATION_DEPENDENT',
    }
    program=Path(__file__)
    return {
      'schema':'egor.77.104.v13',
      'evidence_grade':'FINITE_VERIFIED_AND_CONDITIONAL',
      'source_sha256':sha256(program.read_bytes()).hexdigest(),
      'model':'Independent complex-coordinate Langton ant, flip/turn/move, north=-1j',
      'simulation_steps':experiment_steps,
      'simulated_final_black_cells':sim['last_black'],
      'simulation_final_position':sim['last_position'],
      'onset':ONSET,'period':PERIOD,'onset_absolute':onset,
      'relative_milestones':milestones,
      'thirteen_step_segments':subblocks,
      'first_38_cycle_gains':gains,
      'steady_37_cycle_total_black_change':starts[38]-starts[1],
      'first_37_cycle_total_black_change':starts[37]-starts[0],
      'moduli':{'104_mod13':104%13,'104_mod37':104%37,
                '9976_mod13':ONSET%13,'9976_mod37':ONSET%37,
                '77_mod13':77%13,'77_mod37':77%37,
                '10^18_mod13':LARGE_N%13,'10^18_mod37':LARGE_N%37,
                '10^18_mod481':LARGE_N%481,'10^18_mod104':LARGE_N%104,
                '(10^18-onset)_mod13':(LARGE_N-ONSET)%13,
                '(10^18-onset)_mod37':(LARGE_N-ONSET)%37},
      'cross_module_37_cycle':{'observed_steady_37_cycle_gain':444,
                              'three_digit_orbit_sum':121+112+211,
                              'identity':'37*12 = 121+112+211 = 111*4 = 444',
                              'grade':'ARITHMETIC_EQUALITY_NOT_CAUSAL_LINK'},
      'triad':{'formula':'G_n = 3*(n*(n+1)//2+1)',
               'mod24_n_residues_mod16':[5,10],
               'root_by_n_mod3':{'0':3,'1':6,'2':3},
               'checked_range_n':[0,9999],
               '37_value':2112,'37_apex':704,'37_divisor_24':88,
               'rows':triad_rows},
      'extrapolation':{'target':LARGE_N,'complete_cycles':q,'remainder_steps':r,
                       'first_cycle_gain':10,'subsequent_cycle_gain':12,
                       'steady_prefix_48_gain':prefix48,
                       'onset_black_count':onset['black'],
                       'conditionally_predicted_black_count':projected,
                       'status':'CONDITIONAL: 200000-step simulation does not prove infinite highway'},
      'classifications':grades,
    }


def save(a:dict,output:str):
    p=Path(output);p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(a,indent=2,sort_keys=True)+'\n')
    with p.with_name(p.stem+'_triads.csv').open('w',newline='') as f:
        rows=a['triad']['rows'];w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    with p.with_name(p.stem+'_13segments.csv').open('w',newline='') as f:
        rows=a['thirteen_step_segments'];w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--steps',type=int,default=200000)
    parser.add_argument('--output',default='egor_77_104_v13_audit.json')
    args=parser.parse_args();a=calculate(args.steps);save(a,args.output)
    print(json.dumps({'status':'PASS_FINITE','onset_residues':{'mod13':a['moduli']['9976_mod13'],'mod37':a['moduli']['9976_mod37']},
                      'milestones':a['relative_milestones'],'triad37':a['triad']['37_value'],
                      'big_target':a['extrapolation']['conditionally_predicted_black_count']},indent=2))
