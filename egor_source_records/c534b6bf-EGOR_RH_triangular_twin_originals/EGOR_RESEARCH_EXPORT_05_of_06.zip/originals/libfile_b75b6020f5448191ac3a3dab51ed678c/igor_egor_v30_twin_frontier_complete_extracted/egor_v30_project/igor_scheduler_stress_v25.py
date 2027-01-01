#!/usr/bin/env python3
"""Deterministic schedule MODEL checking plus real concurrent transaction stress.

MODEL: Enumerates all order-preserving interleavings of two finite clients;
  checks no-lost-update with and without the lock.
STRESS: Spawns independent processes, records seed + actual commit order;
  tests serialized writes on real POSIX filesystem. Absence of observed
  failures != absence of all possible races or a dedicated race detector.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import multiprocessing as mp
from pathlib import Path
import random
import tempfile
import time
import traceback

from igor_checkpoint_v25 import read, transact, chain_step, GENESIS

LOCKED=('prepare','acquire','read','commit','release','finish')
UNLOCKED=('prepare','read','commit','finish')


def enumerate_interleavings(locked=True,seed=20261009):
    """Bounded exhaustive state-space exploration with explicit lock semantics."""
    steps=LOCKED if locked else UNLOCKED
    total=0;failures=0;sample=None
    # two transactions with distinct immutable IDs
    def visit(pc,owner,value,reads,trace):
        nonlocal total,failures,sample
        if all(p==len(steps) for p in pc):
            total+=1
            if value!=2:
                failures+=1
                if sample is None:sample={'trace':list(trace),'observed_counter':value}
            return
        choices=[t for t in (0,1) if pc[t]<len(steps)]
        random.Random(seed+len(trace)*37+pc[0]*17+pc[1]*71).shuffle(choices)
        for t in choices:
            op=steps[pc[t]]
            if op=='acquire' and owner is not None:continue
            new_owner=owner;new_value=value;new_reads=list(reads)
            if op=='acquire':new_owner=t
            elif op=='read':new_reads[t]=value
            elif op=='commit':
                assert new_reads[t] is not None
                new_value=new_reads[t]+1
            elif op=='release':
                assert owner==t
                new_owner=None
            new_pc=list(pc);new_pc[t]+=1
            visit(tuple(new_pc),new_owner,new_value,tuple(new_reads),
                  (*trace,f'{t}:{op}'))
    visit((0,0),None,0,(None,None),())
    return {'mode':'with_exclusive_lock' if locked else 'unsafe_read_modify_write',
            'enumerated_interleavings':total,'lost_update_histories':failures,
            'counterexample':sample}


def _process_main(out_queue, store, worker_id, operations, seed):
    rng=random.Random(seed+worker_id*179)
    try:
        for ordinal in range(operations):
            # Seed determines *requested* yields, OS scheduler still nondeterministic.
            time.sleep(rng.randrange(0,5)*0.0002)
            eid=f'worker-{worker_id:02d}/event-{ordinal:05d}'
            result=transact(store,eid)
            out_queue.put(('ok',result))
        out_queue.put(('finished',worker_id))
    except BaseException as exc:
        out_queue.put(('error',worker_id,f'{type(exc).__name__}: {exc}',traceback.format_exc()[-1000:]))


def stress_one(workers=4,operations=60,seed=20261009):
    if not 1<=workers<=8 or not 1<=operations<=1000:
        raise ValueError('bounded stress: 1..8 processes, 1..1000 operations')
    ctx=mp.get_context('spawn')
    with tempfile.TemporaryDirectory(prefix='igor-v25-stress-') as tmp:
        path=Path(tmp)/'shared.json'
        q=ctx.Queue()
        processes=[ctx.Process(target=_process_main,args=(q,str(path),w,operations,seed))
                   for w in range(workers)]
        started=time.monotonic()
        for p in processes:p.start()
        total=workers*operations
        events=[];finished=set();errors=[]
        deadline=time.monotonic()+45
        while len(finished)+len(errors)<workers and time.monotonic()<deadline:
            try:msg=q.get(timeout=0.5)
            except Exception:
                if all(not p.is_alive() for p in processes):break
                continue
            if msg[0]=='ok':events.append(msg[1])
            elif msg[0]=='finished':finished.add(msg[1])
            elif msg[0]=='error':errors.append(msg[1:])
        for p in processes:p.join(timeout=2)
        for p in processes:
            if p.is_alive():p.terminate();p.join(timeout=3)
        elapsed=time.monotonic()-started
        exitcodes=[p.exitcode for p in processes]
        snapshot=read(path)
        ordered=sorted(events,key=lambda x:x['index'])
        expectedids={f'worker-{w:02d}/event-{i:05d}'
                     for w in range(workers) for i in range(operations)}
        seenids={e['event_id'] for e in ordered}
        checksum=GENESIS
        for index,e in enumerate(ordered,1):
            checksum=chain_step(checksum,index,e['event_id'])
            if checksum!=e['chain']:errors.append(('hash-chain-mismatch',index))
        valid=(not errors and len(finished)==workers and
               exitcodes==[0]*workers and len(events)==total and
               snapshot['counter']==total and seenids==expectedids and
               [e['index'] for e in ordered]==list(range(1,total+1)) and
               snapshot['chain']==checksum and len(snapshot['recent'])<=24)
        return {'status':'PASS' if valid else 'FAIL',
                'seed':seed,'workers':workers,'operations_per_worker':operations,
                'transactions':total,'committed':len(events),
                'counter':snapshot['counter'],'hash_chain_matches':snapshot['chain']==checksum,
                'unique_events':len(seenids),'worker_exit_codes':exitcodes,
                'errors':errors, 'duration_seconds':round(elapsed,5),
                'commit_order_sha256':hashlib.sha256(json.dumps(
                    [e['event_id'] for e in ordered],separators=(',',':')).encode()).hexdigest(),
                'recent_length':len(snapshot['recent']),
                'observed_order_first_12':[e['event_id'] for e in ordered[:12]]}


def audit(seed=20261009,ops=25,trials=10):
    if not 1<=trials<=30:raise ValueError("trials 1..30")
    locked=enumerate_interleavings(True,seed)
    unsafe=enumerate_interleavings(False,seed)
    assert locked['lost_update_histories']==0
    assert unsafe['lost_update_histories']>0
    real=[stress_one(workers,ops,seed+s) for workers in (2,4)
          for s in range(trials)]
    assert all(r['status']=='PASS' for r in real),real
    return {'schema':'igor.scheduler-stress.v25','status':'PASS',
            'method':'exhaustive two-client abstract interleavings + real spawned-process stress',
            'schedule_seed':seed,'requested_yield_seeded':True,
            'os_interleaving_deterministic':False,
            'locked_model':locked,'unlocked_negative_control':unsafe,
            'runs':real,'all_real_runs_passed':True,
            'observed_histories':sum(r['transactions'] for r in real),
            'limitations':['Only these two-client abstract schedules are exhaustively enumerated.',
                           'Real OS interleavings are sampled; not exhaustive.',
                           'This validates igor_checkpoint_v25, not legacy Igor state writers.',
                           'A seed controls requested yields, not OS scheduling.',
                           'POSIX advisory flock works only if every writer honors it.',
                           'Storage is disk-backed; bounded recent memory does not guarantee unlimited disk.',
                           'No claim of a dedicated instrumentation-based race detector.']}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--seed',type=int,default=20261009)
    ap.add_argument('--ops',type=int,default=25)
    ap.add_argument('--trials',type=int,default=10)
    ap.add_argument('--output',type=Path,default=Path('igor_scheduler_v25_audit.json'))
    ns=ap.parse_args()
    result=audit(ns.seed,ns.ops,ns.trials)
    result['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    ns.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':result['status'], 'checked_histories':
      result['locked_model']['enumerated_interleavings'],
      'unsafe_counterexample_histories':result['unlocked_negative_control']['lost_update_histories'],
      'actual_commits':result['observed_histories']}))

if __name__=='__main__': main()
