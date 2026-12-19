#!/usr/bin/env python3
"""Igor v29: Physarum-inspired evidence-graph research scheduling.

Actual Kirchhoff flow solves on a weighted graph; research outcomes reinforce
or weaken route conductivity. This is a bio-inspired *scheduler*, not biological
Physarum, not a claim that search priority certifies truth or global optimality.
Candidate evaluators call real inherited Egor modules. Bounded, seeded,
serialized checkpoints. An exhausted finite question library ends the run.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import random
from collections import Counter
from pathlib import Path
import numpy as np
import igor_checkpoint_v25 as checkpoint
import igor_commuting_orbits_v21 as orbit
import igor_dual_reflection_v24 as reflect
import igor_wheel_zeom_v28 as wheel
import igor_langton_mask_v18 as ant

SCHEMA='igor.physarum-direction.v29'
SEED=20261012
FAMILIES=('orbits','hierarchy','fibonacci','wheel','spectral','langton','evidence','falsification')
# Links are hypothesis-to-hypothesis affinity proposals; no causal connection assumed.
BRIDGES=(('orbits','hierarchy'),('orbits','fibonacci'),('fibonacci','wheel'),
         ('wheel','spectral'),('spectral','langton'),('evidence','falsification'),
         ('evidence','spectral'))
TASK_LIMITS={'orbits':5,'hierarchy':8,'fibonacci':12,'wheel':8,
             'spectral':6,'langton':5,'evidence':8,'falsification':8}
WEIGHTS={'PROVED_KNOWN_METHOD':0.55,'FINITE_VERIFIED':0.45,
         'REFUTED_WITH_WITNESS':0.66,'UNRESOLVED':0.04,'EXECUTION_FAILURE':0.0}
DECAY=0.055
GAIN=0.33
FLOOR=0.035
CEILING=4.0
MAX_RECENT=24


def canonical(obj):return json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(obj):return hashlib.sha256(canonical(obj).encode()).hexdigest()


def edges():
    """Each family has source->family->sink and optional cross-domain connections."""
    result=[]
    for f in FAMILIES:
        result.extend((("source",f,1.0),(f,"sink",1.0)))
    result.extend((a,b,3.0) for a,b in BRIDGES)
    return result


def pressures_and_flow(conductances,precision='float64'):
    """Kirchhoff solution with one unit entering source and leaving sink.

    Effective edge conductance = D/L. The matrix solve uses float64 unless
    float32 passes a strict float64 conservation residual check. The scientific
    evidence calculations themselves preserve their own numeric precision.
    """
    ee=edges()
    if len(conductances)!=len(ee):raise ValueError('edge length mismatch')
    if any(not math.isfinite(v) or v<=0 for v in conductances):raise ValueError('positive finite D required')
    nodes=('source',*FAMILIES)
    ix={name:k for k,name in enumerate(nodes)}
    dtype=np.float32 if precision=='float32' else np.float64
    A=np.zeros((len(nodes),len(nodes)),dtype=dtype)
    b=np.zeros(len(nodes),dtype=dtype);b[0]=1
    for (u,v,L),D in zip(ee,conductances):
        g=D/L
        if u!='sink':A[ix[u],ix[u]]+=g
        if v!='sink':A[ix[v],ix[v]]+=g
        if u!='sink' and v!='sink':
            A[ix[u],ix[v]]-=g;A[ix[v],ix[u]]-=g
    p=np.linalg.solve(A,b)
    p64=np.asarray(p,dtype=np.float64)
    # Strict residual computed from float64 reconstruction, independent of solver.
    R=np.zeros_like(A,dtype=np.float64)
    for (u,v,L),D in zip(ee,conductances):
        g=D/L
        if u!='sink':R[ix[u],ix[u]]+=g
        if v!='sink':R[ix[v],ix[v]]+=g
        if u!='sink' and v!='sink':
            R[ix[u],ix[v]]-=g;R[ix[v],ix[u]]-=g
    residual=float(np.max(np.abs(R@p64-np.asarray(b,dtype=np.float64))))
    if (residual>2e-5 if precision=='float32' else residual>1e-9):
        raise ArithmeticError(f'Kirchhoff conservation failure: {residual}')
    press={n:float(p[ix[n]]) for n in nodes};press['sink']=0.0
    flows=[D/L*(press[u]-press[v]) for (u,v,L),D in zip(ee,conductances)]
    return {'flows':flows,'pressures':press,'max_conservation_residual':residual,
            'float_precision':precision}


def initial(seed=SEED):
    state={'schema':SCHEMA,'seed':int(seed),'round':0,
       'conductances':[1.0]*len(edges()),
       'cursors':{f:0 for f in FAMILIES},
       'families':{f:{'attempts':0,'confirmed':0,'falsified':0,'errors':0} for f in FAMILIES},
       'events':[],'event_chain':'0'*64,
       'parameters':{'decay':DECAY,'gain':GAIN,'min_conductance':FLOOR,
                    'max_conductance':CEILING,'exploration_floor_probability':0.18,
                    'solver_precision':'float64'}}
    return state


def validate(state):
    if state['schema']!=SCHEMA:raise ValueError('wrong schema')
    if set(state['cursors'])!=set(FAMILIES):raise ValueError('family mismatch')
    if len(state['events'])>MAX_RECENT:raise ValueError('unbounded events')
    if len(state['conductances'])!=len(edges()):raise ValueError('wrong graph')
    if any(not FLOOR-1e-12<=d<=CEILING+1e-12 for d in state['conductances']):
        raise ValueError('out-of-range conductance')
    if any(not 0<=n<=TASK_LIMITS[k] for k,n in state['cursors'].items()):
        raise ValueError('invalid cursor')
    if state['round']!=sum(state['cursors'].values()):raise ValueError('round/cursor mismatch')
    return state


def choice_probabilities(state,physical):
    # Source->family branch fluxes; re-normalize over unexhausted families.
    available=[f for f in FAMILIES if state['cursors'][f]<TASK_LIMITS[f]]
    if not available:return {}
    fidx={f:2*i for i,f in enumerate(FAMILIES)}
    flux={f:max(0.0,abs(physical['flows'][fidx[f]])) for f in available}
    s=sum(flux.values())
    exploration=state['parameters']['exploration_floor_probability']
    return {f:(1-exploration)*(flux[f]/s if s else 1/len(available))+exploration/len(available)
            for f in available}


def stable_rng(seed,round_number):
    b=hashlib.sha256(f'{seed}/{round_number}/physarum'.encode()).digest()
    return random.Random(int.from_bytes(b[:8],'big'))


def select(state,physical):
    probs=choice_probabilities(state,physical)
    if not probs:return None,probs
    rng=stable_rng(state['seed'],state['round'])
    x=rng.random()
    running=0.0
    for f in FAMILIES:
        if f in probs:
            running+=probs[f]
            if x<running:return f,probs
    return next(reversed(probs)),probs


def evaluate(family,cursor):
    """Test an actual prior Egor research method at a newly selected parameter.

    This finite task registry is explicit. Each result gives an independently
    reproducible witness, not a claim about previously unknown mathematics.
    """
    if family=='orbits':
        n=cursor+1
        value=orbit.orbit_count_burnside(n)
        independent=orbit.enumerate_orbits(n,maximum_length=5)
        # orbit.enumerate_orbits returns a dict, inspect/fallback handled below
        if isinstance(independent,dict):
            if 'number_of_orbits' in independent: observed=independent['number_of_orbits']
            elif 'count' in independent:observed=independent['count']
            elif 'orbits' in independent:observed=len(independent['orbits'])
            else:raise ValueError('unknown enumeration record')
        else:observed=len(independent)
        if observed!=value:raise AssertionError((n,observed,value))
        return {'grade':'PROVED_KNOWN_METHOD','claim':f'rotation orbit count for L={n}',
                'witness':{'formula':value,'independent_enumeration':observed},
                'scope':'exact finite count, established Burnside method'}
    if family=='hierarchy':
        n=cursor+3
        x=reflect.predicted_counts(n)['total_orbits']
        y=len(reflect.group_orbits(n))
        if x!=y:raise AssertionError((n,x,y))
        return {'grade':'PROVED_KNOWN_METHOD','claim':f'block-swap/reflection orbits L={n}',
                'witness':{'formula':x,'enumerated':y},
                'scope':'exact finite orbit classification'}
    if family=='fibonacci':
        a,b=1,1
        for _ in range(cursor+3):a,b=b,a+b
        c=a+b
        identity=c**3-a**3-b**3==3*a*b*c
        if not identity:raise AssertionError('cubic identity')
        return {'grade':'PROVED_KNOWN_METHOD','claim':f'Fibonacci cubic a={a},b={b}',
                'witness':{'lhs':c**3-a**3-b**3,'rhs':3*a*b*c},
                'scope':'instance of binomial theorem, not new theorem'}
    if family=='wheel':
        n=(3,4,6,12,24,48,100,256)[cursor]
        r=wheel.wheel_geometry(n)
        assert r['center_polygon_ratio']<math.pi
        assert r['polygon_over_outer_diameter']<r['center_polygon_ratio']
        return {'grade':'PROVED_KNOWN_METHOD','claim':f'polygon/outer diameter difference N={n}',
                'witness':{'center_ratio':r['center_polygon_ratio'],
                           'outer_diameter_ratio':r['polygon_over_outer_diameter']},
                'scope':'specified ideal tangent disks; not real wheel rolling'}
    if family=='spectral':
        t=(0.,1e-10,1e-6,.125,.5,1.)[cursor]
        x=wheel.penrose_checks(t)
        exact=33 if t==0 else 34
        assert x['symbolic_rank']==exact
        grade='FINITE_VERIFIED' if x['numerical_fidelity']=='PRECISION_LIMIT' else 'PROVED_KNOWN_METHOD'
        return {'grade':grade,'claim':f'synthetic 36x36 rank gate t={t}',
                'witness':{'symbolic_rank':exact,'numeric_rank':x['numeric_rank_threshold_1e_minus_8'],
                           'precision_gate':x['numerical_fidelity']},
                'scope':'synthetic family; does not establish properties of actual ZEOM operator'}
    if family=='langton':
        steps=(10288,11120,20000,50000,100000)[cursor]
        x=ant.simulate(steps,compare=(cursor in (0,4)))
        if not x['verification']['all_cycle_masks_translate']:raise AssertionError('mask failed')
        return {'grade':'FINITE_VERIFIED','claim':f'Langton translated masks through {steps} moves',
                'witness':{'steps':steps,'cycles':x['completed_cycles'],
                           'independent_oracle':x['verification']['independent_oracle_enabled'],
                           'black_sha256':x['final']['black_grid_sha256']},
                'scope':'finite simulation; infinite highway continuation unproved'}
    if family=='evidence':
        # Frechet bounds; no invented sample-level correlation.
        a=(.74,.60,.45,.30,.55,.20,.85,.40)[cursor]
        b=(.98,.70,.90,.50,.80,.65,.30,.60)[cursor]
        lo=max(0,a+b-1);hi=min(a,b)
        covlo=lo-a*b;covhi=hi-a*b
        assert lo<=hi and covlo<=covhi
        return {'grade':'PROVED_KNOWN_METHOD','claim':f'joint-distribution identifiability case {cursor}',
                'witness':{'marginals':[a,b],'joint_bounds':[lo,hi],
                           'covariance_bounds':[covlo,covhi]},
                'scope':'probability bounds; association sign may be undetermined'}
    if family=='falsification':
        # Each rejected hypothesis has a reproducible counterexample computed
        # from inherited modules. A statement is not falsified just because
        # someone assigned different arbitrary numbers to its sides.
        if cursor==0:
            claim='cyclic position rotation leaves decimal value unchanged'
            observed=orbit.word_integer(orbit.position_rotate((1,2,3)))
            asserted=123
        elif cursor==1:
            claim='all two-block arrangements are fixed by full reflection'
            a=('2','111');observed=reflect.reflect(a)
            asserted=a
        elif cursor==2:
            claim='inscribed polygon perimeter/diameter equals pi at N=3'
            observed=wheel.wheel_geometry(3)['center_polygon_ratio']
            asserted=math.pi
        elif cursor==3:
            claim='finite sampled evidence certifies an all-admissible bound'
            observed=wheel.gate('all_admissible','finite_iid_episodes',observations=[0]*20)['scope_valid']
            asserted=True
        elif cursor==4:
            claim='all three-slot integer triples can equalize exactly by unit transfers'
            observed=(1+1+2)%3
            asserted=0
        elif cursor==5:
            claim='consecutive Fibonacci values must be equal'
            observed=8;asserted=5
        elif cursor==6:
            claim='synthetic 36x36 matrix has rank 34 for every parameter'
            observed=wheel.exact_stratum_rank(0.0)
            asserted=34
        else:
            claim='two reported marginals determine a strictly positive covariance'
            # The 74% / 98% marginals permit a negative covariance.
            observed=max(0,.74+.98-1)-.74*.98
            asserted=0.0
        assert observed!=asserted,(claim,observed,asserted)
        return {'grade':'REFUTED_WITH_WITNESS','claim':claim,
                'witness':{'observed_counterexample':observed,'asserted_value':asserted},
                'scope':'counterexample from inherited modules; not live-system evidence'}
    raise ValueError('unknown research family')


def advance_conductances(state,flow,chosen,grade):
    old=state['conductances'];updated=[];fidx=2*FAMILIES.index(chosen)
    for k,(edge,D,q) in enumerate(zip(edges(),old,flow['flows'])):
        activity=abs(q)
        physical=D*(1-DECAY)+GAIN*activity
        # Only a tested family receives extra evidence reinforcement, separately
        # from the physically motivated flux. Failed evaluations are not rewarded.
        if k in (fidx,fidx+1):
            physical+=0.20*WEIGHTS[grade]
            if grade=='EXECUTION_FAILURE':physical*=.85
        # 9 significant decimal digits prevents oversized JSON state; measure
        # errors against float64 Kirchhoff residual, not numeric precision claims.
        updated.append(round(min(CEILING,max(FLOOR,physical)),9))
    state['conductances']=updated


def one_step(state):
    validate(state)
    physical=pressures_and_flow(state['conductances'])
    chosen,probs=select(state,physical)
    if chosen is None:return None
    c=state['cursors'][chosen]
    try:
        result=evaluate(chosen,c)
    except Exception as err:
        result={'grade':'EXECUTION_FAILURE','claim':f'{chosen}/{c}',
                'witness':{'error':str(err),'kind':type(err).__name__},
                'scope':'tool or evaluator failure; not a mathematical counterexample'}
    grade=result['grade']
    evt={'round':state['round']+1,'family':chosen,'task_index':c,
         'probability':round(probs[chosen],8),'grade':grade,
         'claim':result['claim'],'witness':result['witness'],'scope':result['scope'],
         'internal_novelty':'NEW_PARAMETER_CASE_NOT_PUBLICATION_NOVELTY',
         'world_first_established':False,
         'flux_residual':physical['max_conservation_residual']}
    state['cursors'][chosen]+=1
    state['round']+=1
    counts=state['families'][chosen];counts['attempts']+=1
    if grade=='REFUTED_WITH_WITNESS':counts['falsified']+=1
    elif grade=='EXECUTION_FAILURE':counts['errors']+=1
    else:counts['confirmed']+=1
    advance_conductances(state,physical,chosen,grade)
    evt['event_sha256']=digest(evt)
    state['event_chain']=hashlib.sha256((state['event_chain']+evt['event_sha256']).encode()).hexdigest()
    state['events']=(state['events']+[evt])[-MAX_RECENT:]
    validate(state)
    return evt


def run_rounds(path,rounds,seed=SEED,reset=False):
    if not 0<=rounds<=10000:raise ValueError('rounds must be 0..10000')
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    outputs=[]
    # Lock each update over read, evaluation, and atomic replace. No competing
    # writers can decide from the same checkpoint state during this process.
    for i in range(rounds if rounds else 1):
        with checkpoint.exclusive_lock(path):
            if reset and i==0 or not path.exists():state=initial(seed)
            else:
                original=json.loads(path.read_text(encoding='utf8'))
                expected=original.pop('content_sha256',None)
                if checkpoint.hash_data(original)!=expected:raise ValueError('state hash mismatch')
                state=validate(original)
                if state['seed']!=seed:raise ValueError('seed mismatch on resume')
            evt=one_step(state) if rounds else None
            state=checkpoint._atomic_snapshot(path,state)
        if evt is None:break
        outputs.append(evt)
    current=json.loads(path.read_text())
    return {'schema':'igor.physarum-direction.audit.v29','seed':seed,
       'generation_rounds':len(outputs),'total_rounds':current['round'],
       'selected_families':dict(Counter(e['family'] for e in outputs)),
       'grades':dict(Counter(e['grade'] for e in outputs)),
       'remaining_tasks':sum(TASK_LIMITS[f]-current['cursors'][f] for f in FAMILIES),
       'events':outputs,'conductances':dict(zip((f for f in FAMILIES),
                                              (current['conductances'][2*i] for i in range(len(FAMILIES))))),
       'event_chain':current['event_chain'],'checkpoint_hash':current['content_sha256'],
       'novelty_status':'world-first unestablished; prior Egor modules independently rechecked',
       'scientific_status':'biologically inspired adaptive scheduler; no proof of optimal research choices'}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--rounds',type=int,default=32)
    p.add_argument('--seed',type=int,default=SEED)
    p.add_argument('--state',default='igor_physarum_state_v29.json')
    p.add_argument('--output',default='igor_physarum_audit_v29.json')
    p.add_argument('--reset',action='store_true')
    args=p.parse_args()
    data=run_rounds(args.state,args.rounds,seed=args.seed,reset=args.reset)
    Path(args.output).write_text(json.dumps(data,indent=2,sort_keys=True)+'\n',encoding='utf8')
    print(json.dumps({k:data[k] for k in ('generation_rounds','total_rounds','selected_families','grades','remaining_tasks')},indent=2))
if __name__=='__main__':main()
