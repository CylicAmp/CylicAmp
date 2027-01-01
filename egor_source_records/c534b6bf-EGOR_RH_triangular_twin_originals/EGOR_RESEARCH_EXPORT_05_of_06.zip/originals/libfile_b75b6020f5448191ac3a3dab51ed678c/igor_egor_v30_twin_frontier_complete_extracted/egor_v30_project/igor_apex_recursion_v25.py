#!/usr/bin/env python3
"""Igor v25: typed apex/base structures, rotation, and *partial* level lift.

'Rotor' is a syntactic role, not an autonomously acting function.  The
proposed lift has only one given input/output pair; arbitrary extrapolation
would be unsupported. An 'orbit' here is cyclic rotation of the three digits.
"""
from __future__ import annotations
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
from typing import Literal

Role = Literal['payload', 'rotor-marker']


def dr(n: int) -> int:
    if n < 0: raise ValueError('nonnegative mass required')
    return 0 if n == 0 else 1 + (n - 1) % 9


@dataclass(frozen=True)
class Pyramid:
    apex: int
    left: int
    right: int
    apex_role: Role = 'payload'

    def __post_init__(self):
        if any(not (isinstance(v, int) and 0 <= v <= 9) for v in (self.apex,self.left,self.right)):
            raise ValueError('digits must lie in 0..9')
        if self.apex_role not in ('payload','rotor-marker'):
            raise ValueError('unrecognized apex type')

    @property
    def base(self) -> int: return self.left + self.right

    @property
    def mass(self) -> int: return self.apex + self.base

    @property
    def digits(self) -> tuple[int, int, int]:
        return self.apex,self.left,self.right

    def rotations(self) -> tuple[tuple[int,int,int], ...]:
        a,b,c=self.digits
        return (a,b,c),(b,c,a),(c,a,b)

    def closed_frames(self) -> tuple[tuple[int,int,int], ...]:
        r=self.rotations()
        return (*r, r[0])

    def report(self) -> dict:
        orbit=self.rotations()
        return {'apex':self.apex, 'base_pair':[self.left,self.right],
                'apex_role':self.apex_role, 'base_mass':self.base,
                'total_mass':self.mass, 'base_digital_root':dr(self.base),
                'total_digital_root':dr(self.mass),
                'base_minus_apex':self.base-self.apex,
                'rotation_states':[list(v) for v in orbit],
                'distinct_rotation_states':len(set(orbit)),
                'frames_including_return':len(self.closed_frames()),
                'closure_is_duplicate':self.closed_frames()[-1]==orbit[0]}

SEED = Pyramid(2,1,1,'payload')
PIVOT = Pyramid(1,2,3,'rotor-marker')


def proposed_level_lift(p: Pyramid) -> Pyramid:
    """The supplied one-case mapping only, with no assumed general law."""
    if p != SEED:
        raise NotImplementedError('No rule for lifting arbitrary pyramids was provided')
    return PIVOT


def explore() -> dict:
    a,b=SEED.report(),PIVOT.report()
    assert a['base_mass']==2 and a['total_mass']==4
    assert b['base_mass']==5 and b['total_mass']==6
    assert a['distinct_rotation_states']==3 and b['distinct_rotation_states']==3
    assert b['frames_including_return']==4 and a['frames_including_return']==4
    assert proposed_level_lift(SEED)==PIVOT
    # Distinguish typed structure from flat sequence, with the total preserved on mere rotation
    for p in (SEED,PIVOT):
        assert len({sum(v) for v in p.rotations()})==1
    return {
        'status':'PASS','schema':'igor.apex-recursion.v25',
        'axioms':{'48':'two three-node apex/base structures have the same shape',
                  '49':'provided SEED to PIVOT mapping is a one-case, non-mass-preserving lift',
                  '50':'apex may be tagged rotor-marker; acting-on-operator semantics not defined'},
        'seed':a,'pivot':b,
        'level_lift_delta':{'apex':-1,'left':1,'right':2,'base':3,'total':2},
        'three_distinct_rotations_but_four_frames_with_repeated_return':True,
        'apex_seed_vs_pivot':{'seed_base_mass':2,'pivot_base_mass':5,
                              'seed_total_mass':4,'pivot_total_mass':6},
        'known_math':'finite cyclic rotation, arithmetic sums, tagged syntax',
        'external_novelty':'NOT_ESTABLISHED',
        'undefined':['general level lift operator','semantics of rotor acting on operators',
                     'dynamical consequence of base mass 5']}


def main():
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,default=Path('igor_apex_recursion_v25_audit.json'))
    ns=ap.parse_args()
    a=explore()
    a['source_sha256']=sha256(Path(__file__).read_bytes()).hexdigest()
    ns.output.write_text(json.dumps(a,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':a['status'], 'seed_total':4, 'pivot_total':6,
                      'distinct_rotation_states_each':3},sort_keys=True))

if __name__=='__main__':main()
