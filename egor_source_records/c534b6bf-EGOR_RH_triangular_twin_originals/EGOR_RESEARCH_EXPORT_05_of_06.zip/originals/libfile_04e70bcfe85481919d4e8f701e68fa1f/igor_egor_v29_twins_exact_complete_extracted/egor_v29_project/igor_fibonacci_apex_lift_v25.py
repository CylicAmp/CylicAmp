#!/usr/bin/env python3
"""One explicit and falsifiable *candidate* extension of Axiom 49.

This optional lift is not forced by the two pyramids. It embeds them into
consecutive additive/Fibonacci triples, using ordinary integer slots (not
modulo-nine digit-value rotation) once entries exceed 9.
"""
from __future__ import annotations
from math import gcd
from pathlib import Path
from hashlib import sha256
import argparse
import json


def rotate_left(t):
    a,b,c=t
    return b,c,a


def is_additive(t):
    a,b,c=t
    return c==a+b


def lift(t):
    """Fibonacci step on a positive additive triple."""
    if len(t)!=3 or any(not isinstance(d,int) or d<=0 for d in t) or not is_additive(t):
        raise ValueError('requires positive additive triple (a,b,a+b)')
    a,b,c=t
    return b,c,b+c


def generate(length=12):
    if not 2<=length<=100:raise ValueError('length 2..100')
    seed=(2,1,1)
    start=rotate_left(seed)  # (1,1,2) : positive additive triple
    rows=[];t=start
    for n in range(length):
        a,b,c=t
        assert is_additive(t)
        assert gcd(a,b)==gcd(start[0],start[1])==1
        assert a+b+c==2*c
        rows.append({'level':n,'slots':list(t),'total_mass':sum(t),
                     'gcd_adjacent':gcd(a,b),
                     'nondecimal_digit_slots':any(x>9 for x in t),
                     'base_sum_of_pivot_orientation':b+c})
        t=lift(t)
    assert rows[0]['slots']==[1,1,2]
    assert rows[1]['slots']==[1,2,3]
    assert rows[2]['slots']==[2,3,5]
    assert rows[3]['slots']==[3,5,8]
    assert rows[4]['slots']==[5,8,13]
    return rows


def audit(length=12):
    rows=generate(length)
    return {'schema':'igor.fibonacci-apex-lift.v25','status':'PASS',
            'given_seed_pyramid':[2,1,1],
            'given_next_pyramid':[1,2,3],
            'composition':['position rotation: (2,1,1)->(1,1,2)',
                           'candidate Fibonacci lift: (1,1,2)->(1,2,3)'],
            'candidate_operator':'L(a,b,c)=(b,c,b+c) if c=a+b',
            'not_entailed_by_two_examples':True,
            'verified_properties':['positive additive constraint preserved',
                                   'total mass=2*largest slot',
                                   'gcd(a,b) invariant (unimodular update matrix det=-1)'],
            'integer_slots_not_digit_rotation_after_9':True,
            'rows':rows,'external_originality':'KNOWN_FIBONACCI_RECURRENCE'}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--levels',type=int,default=12)
    p.add_argument('--output',type=Path,default=Path('igor_fibonacci_apex_lift_v25_audit.json'))
    args=p.parse_args()
    r=audit(args.levels)
    r['source_sha256']=sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':r['status'],'levels':len(r['rows']),
                      'first_four':[x['slots'] for x in r['rows'][:4]]}))

if __name__=='__main__':main()
