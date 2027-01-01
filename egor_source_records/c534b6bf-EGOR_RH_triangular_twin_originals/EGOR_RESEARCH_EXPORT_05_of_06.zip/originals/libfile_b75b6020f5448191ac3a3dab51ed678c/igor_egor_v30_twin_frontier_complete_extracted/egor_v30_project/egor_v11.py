#!/usr/bin/env python3
"""Integrated Egor v0.11 verification coordinator (v0.10 preserved)."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import egor_v10
import egor_reversal_grid_v11 as grid
import parallel_orchestrator as parallel

ROOT=Path(__file__).resolve().parent
SCHEMA='egor.integrated.v0.11'

def stable_hash(payload):
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def build(root=ROOT):
    root=Path(root)
    old=egor_v10.verify(root=root)
    new=grid.audit()
    saved_grid=json.loads((root/'egor_reversal_grid_v11_audit.json').read_text())
    if saved_grid != new:raise AssertionError('reversal-grid artifact differs from calculated result')
    run=parallel.verify(root/'egor_run_v11'/'parallel_audit.json')
    return {'schema':SCHEMA,'project':'Egor (Egregore)',
            'upstream_v10_status':old,
            'new_components':{
                'unordered_distinct_pairs':new['unordered_distinct_including_zero']['count'],
                'pair_root_distribution':new['unordered_distinct_including_zero']['distribution'],
                'discovery_tested':run['tasks']['discover_task']['tested'],
                'proven_modular_obstructions':run['tasks']['discover_task']['proved_modular_obstructions'],
                'rejected_candidates':run['tasks']['discover_task']['rejected'],
                'safe_learning_iterations':run['tasks']['learn_task']['iterations'],
                'finite_twin_candidates_checked':run['tasks']['scale_task']['limit'],
                'matching_twin_pairs':run['tasks']['scale_task']['reference_count'],
                'parallel_status':run['status']},
            'mathematical_disposition':{'modular_obstructions':'PROVEN_IDENTITIES',
                'finite_prime_search':'FINITE_VERIFIED','observed_performance':'ENVIRONMENT_DEPENDENT',
                'infinitely_many_twin_primes':'UNPROVED',
                'autonomous_model_weight_learning':'NOT_IMPLEMENTED'},
            'codebase_policy':'No original source module overwritten; learning writes separate config.'}

def write(root=ROOT):
    root=Path(root)
    data=build(root)
    wrapper={'schema':SCHEMA,'sha256':stable_hash(data),'payload':data}
    (root/'egor_unified_v11_audit.json').write_text(json.dumps(wrapper,indent=2)+'\n')
    return wrapper

def verify(root=ROOT):
    root=Path(root)
    data=json.loads((root/'egor_unified_v11_audit.json').read_text())
    expected=build(root)
    if data['sha256']!=stable_hash(expected) or data['payload']!=expected:
        raise AssertionError('integrated audit mismatch')
    return {'status':'PASS',**expected['new_components']}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('cmd',choices=['run','verify'],nargs='?',default='run')
    args=ap.parse_args()
    if args.cmd=='run':write()
    print(json.dumps(verify(),indent=2))
if __name__=='__main__':main()
