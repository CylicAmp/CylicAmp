#!/usr/bin/env python3
"""Bounded hypothesis discovery: exact residue theorems vs finite evidence.

Never classifies a frequent match as an independently proved theorem.
"""
from __future__ import annotations
import argparse
import json
import random
import time
from datetime import datetime, timezone
from pathlib import Path
from skill_orchestrator import (prime_fast, forbidden_residues, locally_excluded,
                                 twin_midpoints)


class DiscoveryProcess:
    def __init__(self, learner=None, *, seed: int=37, workdir: str | Path | None=None):
        self.learner = learner
        self.rng = random.Random(seed)
        self.discoveries: list[dict] = []
        self.workdir = Path(workdir) if workdir else None

    def _generate_candidate(self, search_space='small') -> dict:
        if search_space not in ('small', 'medium', 'large', 'infinite'):
            raise ValueError('invalid search space')
        # Valid mathematical hypotheses, including ones that should be rejected.
        q = self.rng.choice((5,7,11,13,17,19,23))
        r = self.rng.randrange(q)
        return {'type':'twin_local_obstruction','q':q,'residue':r,
                'claim':f'q={q} always divides a 6k±1 endpoint for k≡{r} (mod {q})'}

    def _test_candidate(self, cand:dict, *, training_limit:int=450, holdout_limit:int=900) -> dict:
        q,r = cand['q'],cand['residue']
        if not prime_fast(q) or q < 5 or not (0<=r<q):
            raise ValueError('malformed candidate')
        # Modular proof is exhaustive over residue classes, no statistical inference.
        r_is_forbidden = ((6*r - 1)%q==0 or (6*r + 1)%q==0)
        witnesses = []
        counterexamples = []
        for k in range(1,holdout_limit+1):
            if k % q != r:
                continue
            if 6*k-1 == q or 6*k+1 == q:
                continue # A prime is divisible by itself; this is an endpoint exception
            divides = (6*k-1)%q==0 or (6*k+1)%q==0
            (witnesses if divides else counterexamples).append(k)
        assert len(witnesses)+len(counterexamples) > 0
        if r_is_forbidden:
            assert not counterexamples
        else:
            assert not witnesses
        return {'classification':'EXACT_MODULAR_THEOREM' if r_is_forbidden else 'REJECTED',
                'proven':r_is_forbidden,'proof':{
                    'lo_mod_q':(6*r-1)%q,'hi_mod_q':(6*r+1)%q,
                    'all_in_residue_class_have_same_endpoint_residues':True,
                    'endpoint_equals_q_exceptions_are_excluded':True},
                'training_limit':training_limit,'holdout_limit':holdout_limit,
                'witness_count':len(witnesses),'counterexample_count':len(counterexamples),
                'sample_witnesses':witnesses[:5],
                'sample_counterexamples':counterexamples[:5]}

    def discover_patterns(self, search_space='small', duration=2.0,
                          *, max_candidates=70, output: str|Path|None=None) -> list[dict]:
        if not 0 <= duration <= 30:
            raise ValueError('duration limit 0..30 seconds')
        if not 1 <= max_candidates <= 500:
            raise ValueError('candidate limit 1..500')
        deadline = time.monotonic() + duration
        unique = set()
        tested = 0
        # Ensure all core q get a chance, then seeded exploration; finite work budget.
        pool = ([{'type':'twin_local_obstruction','q':q,'residue':r,
                  'claim':f'q={q} divides 6k±1 at k≡{r} (mod {q})'}
                  for q in (5,7,11,13) for r in forbidden_residues(q)] +
                [self._generate_candidate(search_space) for _ in range(max_candidates)])
        for candidate in pool:
            if tested >= max_candidates or time.monotonic()>deadline:
                break
            key=(candidate['q'],candidate['residue'])
            if key in unique: continue
            unique.add(key)
            tested += 1
            evidence = self._test_candidate(candidate)
            record={'timestamp_utc':datetime.now(timezone.utc).isoformat(),
                    'candidate':candidate,'evidence':evidence}
            self.discoveries.append(record)
            if self.learner:
                self.learner.learn_from_execution('discovery',candidate,
                    {'success':True,'checked':evidence['witness_count']+evidence['counterexample_count'],
                     'hypothesis_status':evidence['classification']}, 0.0)
        if output:
            p = Path(output)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps({'schema':'egor.discovery.v0.11','tested':tested,
                'records':self.discoveries},indent=2)+'\n',encoding='utf-8')
        return self.discoveries


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--duration',type=float,default=2.)
    parser.add_argument('--max-candidates',type=int,default=70)
    parser.add_argument('--out',default='egor_discovery_audit.json')
    args=parser.parse_args()
    records=DiscoveryProcess().discover_patterns(duration=args.duration,
                max_candidates=args.max_candidates, output=args.out)
    print(json.dumps({'tested':len(records), 'theorems':sum(r['evidence']['proven'] for r in records),
          'rejected':sum(not r['evidence']['proven'] for r in records), 'file':args.out},indent=2))

if __name__=='__main__':main()
