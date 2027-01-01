#!/usr/bin/env python3
"""Langton highway audit: 200,000 steps, independent sparse-set and dict/complex engines.
Initial state all-white at (0,0), heading north (0); turn R on white,
L on black; toggle current square, then move one step; direction stored on arrival.
"""
from __future__ import annotations
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json

P = 104
N = 200000
S = 9976
DIRS = [(0,-1),(1,0),(0,1),(-1,0)]

def drun(n=N, onset=S, period=P):
    x=y=d=0; black=set(); trail=[(x,y,d)]; moves=[]
    snaps={}; blackcounts={0:0}; fgroups=[]
    period_boundaries=set(range(onset, n+1, period))
    wanted=period_boundaries|{onset,onset+period,15000,n,0}
    if 0 in wanted: snaps[0]=set()
    # recorded flips in each window, preserve parity
    block_parity=set()
    for i in range(n):
        p=(x,y)
        if p in black:
            black.remove(p)
            d=(d-1)%4
        else:
            black.add(p)
            d=(d+1)%4
        dx,dy=DIRS[d]
        x+=dx; y+=dy
        moves.append((dx,dy)); trail.append((x,y,d))
        # odd-multiplicity changed since onset or current block
        if i>=onset:
            if p in block_parity: block_parity.remove(p)
            else: block_parity.add(p)
        if i+1 in wanted:
            blackcounts[i+1]=len(black)
            if i+1 in (onset, onset+period, n): snaps[i+1]=set(black)
        if i+1>=onset+period and (i+1-onset)%period==0:
            fgroups.append(len(block_parity))
            block_parity.clear()
    onset_mismatch=max((i for i in range(n-P) if moves[i]!=moves[i+P]),default=-1)+1
    dir_mismatch=max((i for i in range(len(trail)-P) if trail[i][2]!=trail[i+P][2]),default=-1)+1
    full=(n-onset)//P
    rem=(n-onset)%P
    gains=[blackcounts[onset+(k+1)*P]-blackcounts[onset+k*P] for k in range(full)]
    assert len(fgroups)==full and all(z==34 for z in fgroups), Counter(fgroups)
    shifted={(a-2,b+2) for a,b in snaps[onset]}
    sym=len(shifted^snaps[onset+P])
    assert all(sum(moves[onset+k*P+i][0] for i in range(P))==-2 for k in range(full))
    assert all(sum(moves[onset+k*P+i][1] for i in range(P))==2 for k in range(full))
    return dict(engine='set',steps=n,period=P,onset_moves=onset_mismatch,onset_direction=dir_mismatch,cycles=full,remainder=rem,cycle_displacement=[-2,2],black_at_onset=blackcounts[onset],black_at_next=blackcounts[onset+P],first_cycle_gain=gains[0],remaining_cycle_gains=Counter(gains[1:]),all_cycle_gains=Counter(gains),net_odd_flips_per_cycle=Counter(fgroups),snapshot_translated_symmetric_diff=sym,final_black=len(black),final_ant=[x,y,d],final_black_cells=black,trail=trail,blackcounts=blackcounts, moves=moves)

def irun(n=N):
    """Independent representation: complex-coordinate dictionary; orientation complex * +/-1j."""
    pos=0j; heading=-1j; tape={}; trail=[(0,0,0)]; totals={0:0};
    wanted={S+k*P for k in range((n-S)//P+1)}|{n}
    for tick in range(1,n+1):
        black=tape.pop(pos,None)
        if black is None:
            tape[pos]=True
            heading*=1j  # north(-i)->east(+1)
        else:
            heading*=-1j # north(-i)->west(-1)
        pos+=heading
        if heading==-1j: d=0
        elif heading==1: d=1
        elif heading==1j: d=2
        elif heading==-1: d=3
        else: raise AssertionError(heading)
        trail.append((int(pos.real),int(pos.imag),d))
        if tick in wanted: totals[tick]=len(tape)
    return {'engine':'dict_complex','final_ant':list(trail[-1]),'final_black':len(tape),'final_black_cells':{(int(z.real),int(z.imag)) for z in tape},'trail':trail,'blackcounts':totals}

def main():
    import argparse
    a=argparse.ArgumentParser(); a.add_argument('--steps',type=int,default=N);a.add_argument('--output',default='/mnt/data/egor_langton_200k_audit.json')
    args=a.parse_args()
    assert args.steps>=S+2*P
    a=drun(args.steps); b=irun(args.steps)
    assert a['trail']==b['trail'], 'complete trajectories differ'
    assert a['final_black_cells']==b['final_black_cells'], 'final tape differs'
    assert all(b['blackcounts'][t]==a['blackcounts'][t] for t in b['blackcounts']), 'aligned black count differs'
    assert a['onset_direction']==a['onset_moves']+1
    # independent cycle endpoint counts and gain audit
    assert Counter([b['blackcounts'][S+(k+1)*P]-b['blackcounts'][S+k*P] for k in range(a['cycles'])])==a['all_cycle_gains']
    summary={k:v for k,v in a.items() if k not in ('final_black_cells','trail','blackcounts','moves')}
    summary['remaining_cycle_gains']={str(k):v for k,v in summary['remaining_cycle_gains'].items()}
    summary['all_cycle_gains']={str(k):v for k,v in summary['all_cycle_gains'].items()}
    summary['net_odd_flips_per_cycle']={str(k):v for k,v in summary['net_odd_flips_per_cycle'].items()}
    summary['checkpoints']={str(k):v for k,v in a['blackcounts'].items() if k in (S,S+P,args.steps) or (k>=S and (k-S)%P==0 and (k-S)//P % 100 ==0)}
    summary['independent_crosscheck']={'second_engine':'complex-coordinate/dict','trajectory_equal':True,'final_tape_equal':True,'aligned_blackcounts_equal':True}
    summary['algorithm']='standard Langton left black/right white, toggle then move, heading N E S W, origin white'
    summary['timestamp_utc']=datetime.now(timezone.utc).isoformat()
    summary['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    Path(args.output).write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
    print(json.dumps(summary,indent=2,sort_keys=True))
if __name__=='__main__':main()
