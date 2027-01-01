#!/usr/bin/env python3
"""Igor v0.20: productive, stack-safe, resumable research protocol.

Never calls itself recursively. Each finite evaluation executes in a subprocess,
with time/memory limits; only verified or falsified events change research policy.
State is atomic and size-bounded (fixed domain cursors + ring buffers). The fixed
candidate pools can be exhausted: --forever does NOT promise infinite novelty.
No neural network weights or source code are rewritten.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import multiprocessing as mp
import os
import random
import signal
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import igor_recursive_protocol_v19 as prior

SCHEMA = 'igor.productive-recursion.v20'
DOMAINS = tuple(prior.DOMAINS)
DEFAULT_RECENT = 40
DEFAULT_CLAIMS = 64


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=True)


def digest(obj):
    return hashlib.sha256(canonical(obj).encode('ascii')).hexdigest()


def seed_for(master_seed, label):
    return int.from_bytes(hashlib.sha256(f'{master_seed}/{label}'.encode()).digest()[:8], 'big')


def parameter_pools(master_seed, max_modulus=35, max_base=12):
    """Bounded complexity, deterministic nonrepeated trials, independent of resume.

    Ant parameter sets represent stronger finite observations, not new conjectures.
    """
    max_modulus = int(max_modulus)
    max_base = int(max_base)
    if not 6 <= max_modulus <= 80:
        raise ValueError('max_modulus must be 6..80')
    if not 3 <= max_base <= 14:
        raise ValueError('max_base must be 3..14')
    pools = {
        'triangular_modular': [{'modulus':m} for m in range(2,max_modulus+1)],
        'fibonacci_cubic': [{'modulus':m} for m in range(2,max_modulus+1)],
        'cyclic_blocks': [{'base':b,'width':w} for b in range(3,max_base+1) for w in (1,2,3)],
        'balancing_complements': [{'base':b} for b in range(3,max_base+1)],
        'ant_parity_mask': [{'holdout_cycles':v} for v in (18,40,100,200,400)],
        'counterexample_hunt': [
            {'kind':kind,'modulus':m}
            for kind in ('triangular_five_period','fibonacci_universal_six',
                         'cyclic_mean_always_integral')
            for m in range(3,max_modulus+1)],
    }
    for name, pool in pools.items():
        random.Random(seed_for(master_seed, f'pool/{name}')).shuffle(pool)
    return pools


def empty_policy():
    return {d:{'attempts':0,'proof_claims':0,'finite_verified':0,'refuted':0,
               'errors':0,'new_to_ledger':0} for d in DOMAINS}


def new_state(seed, max_modulus, max_base):
    state = {
        'schema':SCHEMA,'created_utc':datetime.now(timezone.utc).isoformat(),
        'master_seed':int(seed),'max_modulus':max_modulus,'max_base':max_base,
        'rounds_total':0,'generation_runs':0,
        'cursors':{d:0 for d in DOMAINS},'policy':empty_policy(),
        'totals':{'proof_claims':0,'finite_verified':0,'refuted':0,'errors':0,
                  'new_to_ledger':0,'previously_known':0},
        'recent_events':[],'claim_registry':{},
        'history_chain_sha256':'0'*64,
        'limitations':[
            'Finite parameter pools; explicit stop on exhaustion. No promise of infinite novelty.',
            'Fixed-size in-memory/persistent summaries; evicted events cannot be reconstructed.',
            'A v19 proof certificate is not independent peer review or literature novelty.',
            'Finite ant tests do not prove infinite Langton highway permanence.',
            'No model weight training and no automatic source rewriting.',
            'Host termination or loss of power can stop the process; resume from last checkpoint.',
        ],
    }
    state['content_sha256']=digest(state)
    return state


def verify_state(state):
    claimed=state.get('content_sha256')
    bare={k:v for k,v in state.items() if k!='content_sha256'}
    if state.get('schema') != SCHEMA or claimed != digest(bare):
        raise ValueError('checkpoint schema or integrity digest mismatch')
    for d in DOMAINS:
        if d not in state['cursors'] or d not in state['policy']:
            raise ValueError('checkpoint missing domain')
    return state


def atomic_json(path, obj):
    path=Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    bare={k:v for k,v in obj.items() if k!='content_sha256'}
    obj['content_sha256']=digest(bare)
    temp=path.with_name(path.name+f'.tmp-{os.getpid()}')
    try:
        with temp.open('w', encoding='utf8') as f:
            f.write(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=True)+'\n')
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp,path)
    finally:
        if temp.exists():temp.unlink()


def _worker(send, domain, params, trial_seed, max_mib):
    """Separate process: a hanging recursive/mathematical job cannot grow parent stack."""
    try:
        if os.name == 'posix':
            import resource
            cap=max_mib*1024*1024
            soft, hard=resource.getrlimit(resource.RLIMIT_AS)
            if hard>=0:
                cap=min(cap,hard)
            resource.setrlimit(resource.RLIMIT_AS,(cap,hard))
        result=prior.evaluate(domain, params, random.Random(trial_seed))
        send.send({'ok':True,'result':result})
    except BaseException as exc:
        try:send.send({'ok':False,'error':f'{type(exc).__name__}: {exc}'[:400]})
        except BaseException:pass
    finally:
        send.close()


def isolated_evaluate(domain, params, trial_seed, timeout_s=8.0, max_mib=768):
    """Use fresh spawned worker and hard deadline. Always reap child."""
    ctx=mp.get_context('spawn')
    recv,send=ctx.Pipe(duplex=False)
    worker=ctx.Process(target=_worker,args=(send,domain,params,trial_seed,max_mib))
    try:
        worker.start()
    finally:
        send.close()
    deadline=time.monotonic()+timeout_s
    payload=None
    try:
        while time.monotonic()<deadline:
            if recv.poll(min(.05,max(0.0,deadline-time.monotonic()))):
                try:payload=recv.recv()
                except EOFError:pass
                break
            if not worker.is_alive():break
        if payload is None:
            return {'ok':False,'error':('TIMEOUT' if worker.is_alive() else
                        f'WORKER_EXIT_{worker.exitcode}')}
        return payload
    finally:
        if worker.is_alive():
            worker.terminate()
            worker.join(1)
            if worker.is_alive():
                worker.kill()
        worker.join(1)
        recv.close()


def choose_domain(state, pools):
    """UCB adaptive policy; excludes exhausted pools, prevents nonproductive spin."""
    possible=[d for d in DOMAINS if state['cursors'][d]<len(pools[d])]
    if not possible:return None
    untested=[d for d in possible if state['policy'][d]['attempts']==0]
    rng=random.Random(seed_for(state['master_seed'],f'choose/{state["rounds_total"]}'))
    if untested:return rng.choice(untested)
    total=max(1,sum(p['attempts'] for p in state['policy'].values()))
    def score(d):
        p=state['policy'][d]
        if not p['attempts']:return float('inf')
        reward=(1.25*p['new_to_ledger'] + .4*p['proof_claims'] +
                .2*p['finite_verified'] + .5*p['refuted'] - p['errors'])/p['attempts']
        return reward+math.sqrt(2*math.log(total+1)/p['attempts'])
    scores={d:score(d) for d in possible}
    top=max(scores.values())
    return rng.choice([d for d in possible if abs(scores[d]-top)<1e-12])


def classify(evaluation, domain, params, state, elapsed_ms):
    if not evaluation.get('ok'):
        result={'domain':domain,'parameters':params,'grade':'EXECUTION_FAILURE',
                'key':f'{domain}:ERROR','error':evaluation.get('error','worker failed')}
    else:
        result=dict(evaluation['result'])
    grade=result.get('grade','UNDEFINED')
    if grade=='PROVED' and (not result.get('certificate') or result.get('counterexamples')):
        grade='UNDEFINED'
    if grade=='REJECTED' and not result.get('counterexamples'):
        grade='UNDEFINED'
    key=result.get('key',f'{domain}:UNKNOWN')
    known=key in prior.PREVIOUSLY_KNOWN or key in state['claim_registry']
    novel=grade in ('PROVED','FINITE_VERIFIED') and not known
    label=('PREVIOUSLY_KNOWN' if known else
           'NEW_TO_INTERNAL_LEDGER' if novel else 'NOT_ADMITTED')
    evt={
        'round':state['rounds_total']+1,'domain':domain,'parameters':params,
        'key':key,'grade':grade,'novelty':label,
        'elapsed_ms':round(elapsed_ms,2),
        'result_sha256':digest(result),
        'proof_type':result.get('certificate',{}).get('type'),
        'counterexample':(result.get('counterexamples') or [None])[0],
        'error':result.get('error'),
    }
    p=state['policy'][domain];p['attempts']+=1
    if grade=='PROVED':p['proof_claims']+=1;state['totals']['proof_claims']+=1
    elif grade=='FINITE_VERIFIED':p['finite_verified']+=1;state['totals']['finite_verified']+=1
    elif grade=='REJECTED':p['refuted']+=1;state['totals']['refuted']+=1
    else:p['errors']+=1;state['totals']['errors']+=1
    if novel:
        p['new_to_ledger']+=1;state['totals']['new_to_ledger']+=1
    if known:state['totals']['previously_known']+=1
    return evt,result,novel


def apply_event(state,event,result,novel,max_events,max_claims):
    prior_chain=state['history_chain_sha256']
    # Timing varies by run and must not affect deterministic replay integrity.
    stable_event={k:v for k,v in event.items() if k!='elapsed_ms'}
    state['history_chain_sha256']=hashlib.sha256(
        (prior_chain+digest(stable_event)).encode('ascii')).hexdigest()
    state['rounds_total']+=1
    state['recent_events'].append(event)
    del state['recent_events'][:-max_events]
    if novel:
        key=result['key'];reg=state['claim_registry']
        reg[key]={'grade':event['grade'], 'round':event['round'],
                  'hypothesis':str(result.get('hypothesis',''))[:240],
                  'proof_type':event['proof_type']}
        while len(reg)>max_claims:
            reg.pop(next(iter(reg)))


def run(steps=20, *, seed=20261009, state_path, max_modulus=35, max_base=12,
        timeout_s=8, max_mib=768, max_events=DEFAULT_RECENT,
        max_claims=DEFAULT_CLAIMS, forever=False, reset=False,
        emit_progress=True):
    if not 1<=max_events<=256 or not 1<=max_claims<=512:
        raise ValueError('history bounds must be within (events:1..256, claims:1..512)')
    if steps is not None and steps<1:raise ValueError('steps must be positive')
    if not .25<=timeout_s<=180:raise ValueError('timeout range .25..180 seconds')
    if not 128<=max_mib<=4096:raise ValueError('worker RAM limit 128..4096 MiB')
    path=Path(state_path)
    if reset or not path.exists():
        state=new_state(seed,max_modulus,max_base)
    else:
        state=verify_state(json.loads(path.read_text(encoding='utf8')))
        if (state['master_seed'],state['max_modulus'],state['max_base']) != \
           (seed,max_modulus,max_base):
            raise ValueError('resume seed or pool limits differ; use original flags or --reset')
    # Honor tightened retention limits even when a resumed run has no remaining tasks.
    del state['recent_events'][:-max_events]
    while len(state['claim_registry'])>max_claims:
        state['claim_registry'].pop(next(iter(state['claim_registry'])))
    pools=parameter_pools(seed,max_modulus,max_base)
    for d in DOMAINS:
        if not 0<=state['cursors'][d]<=len(pools[d]):
            raise ValueError('checkpoint cursor exceeds candidate pool')
    stop_requested=False
    def stop_handler(signum,frame):
        nonlocal stop_requested
        stop_requested=True
    signals=[signal.SIGINT]
    if hasattr(signal,'SIGTERM'):signals.append(signal.SIGTERM)
    previous={}
    for sig in signals:
        try:previous[sig]=signal.signal(sig,stop_handler)
        except ValueError:pass  # invoked from a thread or embedded environment
    before=state['rounds_total'];run_events=0;ended='round_limit'
    state['generation_runs']+=1
    atomic_json(path,state)
    try:
        while forever or run_events<steps:
            if stop_requested:
                ended='signal_interrupted';break
            domain=choose_domain(state,pools)
            if domain is None:
                ended='search_space_exhausted';break
            cursor=state['cursors'][domain]
            params=pools[domain][cursor]
            trial_seed=seed_for(seed,f'evaluate/{domain}/{cursor}')
            t0=time.perf_counter()
            evaluation=isolated_evaluate(domain,params,trial_seed,timeout_s,max_mib)
            elapsed=(time.perf_counter()-t0)*1000
            event,result,novel=classify(evaluation,domain,params,state,elapsed)
            state['cursors'][domain]+=1
            apply_event(state,event,result,novel,max_events,max_claims)
            atomic_json(path,state)
            run_events+=1
            if emit_progress:
                print(f'{event["round"]:04d} {domain:23s} {event["grade"]:17s}'
                      f' {event["novelty"]:23s} ({elapsed:.0f} ms)',flush=True)
    finally:
        atomic_json(path,state)
        for sig,handler in previous.items():signal.signal(sig,handler)
    return {'schema':'igor.productive-recursion.run.v20','state':str(path),
            'rounds_this_run':run_events,'rounds_total':state['rounds_total'],
            'start_round':before,'end_reason':ended,'totals':state['totals'],
            'remaining_experiments':sum(len(pools[d])-state['cursors'][d] for d in DOMAINS),
            'max_saved_events':max_events,'max_saved_claims':max_claims,
            'history_chain_sha256':state['history_chain_sha256'],
            'content_sha256':state['content_sha256']}


def main():
    ap=argparse.ArgumentParser(description='Igor: productive stack-safe bounded-state recursive learning')
    mode=ap.add_mutually_exclusive_group()
    mode.add_argument('--rounds',type=int,default=20)
    mode.add_argument('--forever',action='store_true',help='continue until stopped or search space exhausted')
    ap.add_argument('--seed',type=int,default=20261009)
    ap.add_argument('--state',default='igor_productive_v20_state.json')
    ap.add_argument('--max-modulus',type=int,default=35)
    ap.add_argument('--max-base',type=int,default=12)
    ap.add_argument('--timeout',type=float,default=8.0)
    ap.add_argument('--worker-mib',type=int,default=768)
    ap.add_argument('--recent',type=int,default=40)
    ap.add_argument('--claims',type=int,default=64)
    ap.add_argument('--reset',action='store_true',help='explicitly discard previous protocol state')
    ap.add_argument('--quiet',action='store_true')
    ap.add_argument('--report',default=None)
    args=ap.parse_args()
    report=run(args.rounds,seed=args.seed,state_path=args.state,max_modulus=args.max_modulus,
               max_base=args.max_base,timeout_s=args.timeout,max_mib=args.worker_mib,
               max_events=args.recent,max_claims=args.claims,forever=args.forever,
               reset=args.reset,emit_progress=not args.quiet)
    if args.report:atomic_json(args.report,report)
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
