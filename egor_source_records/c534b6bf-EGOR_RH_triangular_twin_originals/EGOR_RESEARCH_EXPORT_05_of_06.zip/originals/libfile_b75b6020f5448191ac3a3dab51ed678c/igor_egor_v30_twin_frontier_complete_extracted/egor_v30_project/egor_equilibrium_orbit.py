#!/usr/bin/env python3
"""Egor v0.5: cyclic positional-orbit and exact one-unit equilibrium transfers.

A three-entry consecutive arithmetic progression (m-1,m,m+1) has
three cyclic orientations with inward vectors summing to zero. Its
three opposite orientations give a second C3 orbit; the six total
permutations form a regular hexagon in the sum-3m plane.

This is distinct from coordinatewise modulo-9 digit advancement.
There is no claim that equilibrium transfers establish primality.
"""
from __future__ import annotations
import argparse, csv, hashlib, json
from collections import Counter
from datetime import datetime, timezone
from itertools import permutations
from pathlib import Path

SCHEMA='egor.equilibrium_orbit.v0.5'
ROOT=Path(__file__).resolve().parent
DEFAULT_SOURCE=ROOT/'twin_midpoints_user_99.csv'

def triple(values):
    values=tuple(values)
    if len(values)!=3 or any(type(x) is not int for x in values):
        raise ValueError('exactly 3 integers required')
    return values

def rotate_positions(values):
    a,b,c=triple(values)
    return (c,a,b)

def cyclic_orbit(values):
    a=triple(values)
    return [a,rotate_positions(a),rotate_positions(rotate_positions(a))]

def reflect(values):
    return tuple(reversed(triple(values)))

def inward_transfer(values):
    x=triple(values)
    m=min(x)+1
    if sorted(x)!=[m-1,m,m+1]:
        raise ValueError('one-unit balance requires three consecutive integers')
    v=tuple((1 if t==m-1 else (-1 if t==m+1 else 0)) for t in x)
    out=tuple(t+d for t,d in zip(x,v))
    assert out==(m,m,m) and sum(v)==0
    return v,out

def square_distance(x,y):
    return sum((a-b)**2 for a,b in zip(triple(x),triple(y)))

def dot(a,b):
    return sum(x*y for x,y in zip(triple(a),triple(b)))

def dr(n):
    if n<=0:raise ValueError('positive total required for digital root')
    return 1+(n-1)%9

def average_orbit(values):
    orbit=cyclic_orbit(values)
    counts=[sum(s[i] for s in orbit) for i in range(3)]
    assert len(set(counts))==1
    return tuple(counts),3 # exact rational vector: each numerator /3

def record(idx,p,q):
    if type(idx) is not int or idx<1 or type(p) is not int or type(q) is not int or q!=p+2 or p<3:
        raise ValueError('expected positive index and a positive pair (p,p+2)')
    m=p+1
    states=cyclic_orbit((p,m,q))
    mirrored=cyclic_orbit(reflect((p,m,q)))
    allstates=states+mirrored
    if set(allstates)!=set(permutations((p,m,q))):
        raise AssertionError('six-permutation orbit incomplete')
    transfers=[inward_transfer(s)[0] for s in allstates]
    cores=[inward_transfer(s)[1] for s in allstates]
    assert len(set(cores))==1 and cores[0]==(m,m,m)
    assert all(sum(v)==0 for v in transfers)
    assert all(square_distance(s,cores[0])==2 for s in allstates)
    assert all(dot(transfers[i],transfers[j])==-1 for i in range(3) for j in range(i+1,3))
    assert tuple(map(sum,zip(*transfers[:3])))==(0,0,0)
    assert tuple(map(sum,zip(*transfers[3:])))==(0,0,0)
    nums,den=average_orbit(states[0])
    assert nums==(3*m,3*m,3*m) and den==3
    return {
        'index':idx,'endpoint_pair':[p,q], 'middle':m, 'core':[m,m,m],
        'cyclic_orbit':[list(x) for x in states],
        'cyclic_transfer_vectors':[list(v) for v in transfers[:3]],
        'reflected_orbit':[list(x) for x in mirrored],
        'reflected_transfer_vectors':[list(v) for v in transfers[3:]],
        'first_orbit_transfer_sum':[0,0,0],
        'second_orbit_transfer_sum':[0,0,0],
        'orbit_mean_numerators':list(nums),'orbit_mean_denominator':den,
        'sum_before':3*m,'sum_after':3*m,
        'sum_digital_root':dr(3*m),
        'initial_squared_distance_to_core':2,
        'post_transfer_squared_distance_to_core':0,
        'individual_transfer_squared_norm':2,
        'within_orbit_pairwise_transfer_dot':-1,
        'prime_status':'NOT_EVALUATED_BY_FOLD_OPERATOR',
    }

def read_pairs(source=DEFAULT_SOURCE):
    pairs=[]
    with Path(source).open(encoding='utf-8',newline='') as f:
        r=csv.DictReader(f)
        if not {'index','p','middle','q'}.issubset(r.fieldnames or []):
            raise ValueError('source CSV needs index,p,middle,q')
        for row in r:
            idx,p,m,q=(int(row[key]) for key in ('index','p','middle','q'))
            if m!=p+1 or q!=p+2:
                raise ValueError('not a centered twin candidate')
            pairs.append((idx,p,q))
    if not pairs:raise ValueError('empty source')
    if any(i!=j for j,(i,p,q) in enumerate(pairs,1)):
        raise ValueError('nonsequential indices')
    return pairs

def audit(source=DEFAULT_SOURCE):
    rows=[record(*pair) for pair in read_pairs(source)]
    if len(rows)!=99 or rows[0]['endpoint_pair']!=[3,5] or rows[80]['endpoint_pair']!=[2969,2971]:
        raise AssertionError('expected original 99-pair input with row 81 = 2969,2971')
    for r in rows[1:]:
        if r['middle']%6 or r['sum_digital_root']!=9:
            raise AssertionError('ordinary twin midpoint constraint failed')
    return {'schema':SCHEMA,'pair_count':len(rows),
            'cyclic_state_count':len(rows)*3,
            'both_orbit_state_count':len(rows)*6,
            'inward_transfer_edges':len(rows)*6,
            'positional_cycle_edges':len(rows)*6,
            'total_new_typed_edges':len(rows)*12,
            'sum_root_counts':{str(k):v for k,v in sorted(Counter(r['sum_digital_root'] for r in rows).items())},
            'records':rows,
            'exact_theorems':{
                'orbit_period':'C^3=I, where C(a,b,c)=(c,a,b)',
                'cyclic_centroid':'(I+C+C^2)x/3 = (s/3,s/3,s/3)',
                'inward_transfer':'v=(m,m,m)-x with one +1 and one -1 for every permutation of (m-1,m,m+1)',
                'transfer_sum':'v+Cv+C^2v=(0,0,0)',
                'vector_geometry':'||v_i||^2=2 and v_i dot v_j=-1 for i != j, angle=120 degrees',
                'hexagonal_geometry':'all six permutations of (m-1,m,m+1) make a regular hexagon in x+y+z=3m',
                'energy':'sum((x_i-m)^2) falls from 2 to 0 by one inward unit transfer',
                'twin_primes':'every twin prime pair yields a centered triple; balancing works for nonprime candidates too',
                'mod9':'for ordinary twin primes m=6k, DR(3m)=9',
                'rotation_distinction':'slot permutation C is not modulo-9 digit increment R',
            },
            'evidence_limits':{'prime_infinity':'OPEN','equilibrium_implies_prime':'FALSE','unique_physical_water_equilibrium':'NOT_MODELED'}}

def graph_edges(a):
    edges=[]
    for r in a['records']:
        idx=r['index'];m=r['middle']
        for name,orbs,vs in [
            ('cyclic',r['cyclic_orbit'],r['cyclic_transfer_vectors']),
            ('reflected',r['reflected_orbit'],r['reflected_transfer_vectors']),
        ]:
            for j,(state,v) in enumerate(zip(orbs,vs)):
                source=f'triple:{state[0]},{state[1]},{state[2]}'
                target=f'triple:{m},{m},{m}'
                edges.append({'source':source,'target':target,'operation':'INWARD_UNIT_TRANSFER',
                              'vector':v,'pair_index':idx,'orbit':name,'evidence':'EXACT'})
                nxt=orbs[(j+1)%3]
                edges.append({'source':source,'target':f'triple:{nxt[0]},{nxt[1]},{nxt[2]}',
                              'operation':'CYCLIC_POSITION_ROTATION','pair_index':idx,
                              'orbit':name,'evidence':'EXACT'})
    assert len(edges)==a['total_new_typed_edges']
    return edges

def checksum(payload):
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode('utf-8')).hexdigest()

def save(source,path):
    body=audit(source)
    env={'schema':SCHEMA,'created_utc':datetime.now(timezone.utc).isoformat(),
         'sha256':checksum(body),'payload':body}
    Path(path).write_text(json.dumps(env,indent=2)+'\n',encoding='utf-8')

def verify(source,path):
    obj=json.loads(Path(path).read_text(encoding='utf-8'))
    if obj['schema']!=SCHEMA or obj['sha256']!=checksum(obj['payload']) or obj['payload']!=audit(source):
        raise AssertionError('equilibrium orbit audit mismatch')
    return {'status':'PASS','pairs':obj['payload']['pair_count'],
            'new_edges':obj['payload']['total_new_typed_edges']}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=['run','verify'])
    ap.add_argument('--source',type=Path,default=DEFAULT_SOURCE)
    ap.add_argument('--out',type=Path,default=ROOT/'egor_equilibrium_v05_audit.json')
    args=ap.parse_args()
    if args.command=='run':save(args.source,args.out)
    print(json.dumps(verify(args.source,args.out),indent=2))

if __name__=='__main__':main()
