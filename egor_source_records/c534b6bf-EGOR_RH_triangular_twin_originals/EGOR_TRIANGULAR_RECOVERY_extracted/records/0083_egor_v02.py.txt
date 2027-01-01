#!/usr/bin/env python3
"""Egor (Egregore) integrated v0.2 audit runner.

Connects the reproducible Egregore v0.1 report to exact cup-capacity,
modular twin-prime candidate, and bounded empirical primality analyses.
A graph link is a typed mathematical transformation, not a claim of causation.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from datetime import datetime,timezone
from pathlib import Path

import egregore_core as foundation
import egor_capacity_twin as extension

SCHEMA='egor.unified.v0.2'

def digest_bytes(b:bytes)->str:
    return hashlib.sha256(b).hexdigest()

def _typed_links(tri_rows:list[dict])->list[dict]:
    out=[]
    for r in tri_rows:
        n,k,m,a,b=r['n'],r['threshold'],r['center'],r['left'],r['right']
        out.extend([
          {'source':f'cup:{n}','target':f'volume:{k}','operation':'triangular_capacity','status':'EXACT'},
          {'source':f'volume:{k}','target':f'center:{m}','operation':'multiply_by_6_CHOSEN_BRIDGE','status':'EXACT_CHOSEN_SAMPLING'},
          {'source':f'center:{m}','target':f'integer:{a}','operation':'subtract_one','status':'EXACT'},
          {'source':f'center:{m}','target':f'integer:{b}','operation':'add_one','status':'EXACT'},
          {'source':f'integer:{a}','target':f'residue:{extension.dr(a)}','operation':'digital_root','status':'EXACT'},
          {'source':f'integer:{b}','target':f'residue:{extension.dr(b)}','operation':'digital_root','status':'EXACT'},
        ])
    return out

def build(previous:dict, enhanced:dict)->dict:
    foundation.verify(previous)
    extension.verify_audit(enhanced)
    ep=enhanced['payload'];tr=ep['twin_primes']['triangular_samples']
    n5=sum((not x['sieve_mod_5_survives']) for x in tr)
    n210=sum(1 for x in tr if x['left']%2 and all(x['left']%p and x['right']%p for p in (3,5,7)))
    return {'schema':SCHEMA, 'project':'Egor / Egregore',
      'foundation_schema':previous['schema'], 'foundation_sha256':previous['payload_sha256'],
      'extension_schema':enhanced['schema'], 'extension_sha256':enhanced['sha256'],
      'foundation_typed_edges':len(previous['payload']['typed_edges']),
      'foundation_collatz_inputs':list(previous['payload']['input_sources']),
      'extension_typed_edges':_typed_links(tr[:100]),
      'new_math':{
        'capacity_threshold_formula':'T_n=n(n+1)/2',
        'candidate_pair_formula':'6*T_n - 1, 6*T_n + 1',
        'sampling_not_implied_by_capacity_law':True,
        'n_triangular_tested':len(tr),
        'n_blocked_by_prime_5_within_triangular_test':n5,
        'n_210_wheel_survivors_among_triangular_test':n210,
        'n_twins_within_triangular_test':sum(r['both_prime'] for r in tr),
        'twin_pairs_in_100k':ep['twin_primes']['finite_twin_pairs_count_including_3_5_and_5_7'],
        'root_pair_counts':ep['twin_primes']['root_pair_counts_ge7'],
        'wheel30_residues':ep['twin_primes']['mod30_lower_residues'],
        'wheel210_residues':ep['twin_primes']['mod210_lower_residues']},
      'claims':[
       {'id':'EGOR-020','status':'EXACT','claim':'Cup capacity sum has triangular thresholds'},
       {'id':'EGOR-021','status':'EXACT','claim':'p>=7 twin-prime starts have p mod30 in {11,17,29}'},
       {'id':'EGOR-022','status':'FINITE_VERIFIED','claim':'Observed prime pairs at sampled triangular centers'},
       {'id':'EGOR-023','status':'UNPROVED','claim':'Infinitely many twin primes exist'},
       {'id':'EGOR-024','status':'UNDEFINED','claim':'Hydraulic pressure-dependent flow dynamics'},
       {'id':'EGOR-025','status':'REFUTED','claim':'1/2+1/3=88/100','witness':'1/2+1/3=5/6'},
      ],
      'research_boundary':'A candidate lattice, modular sieve, and numerical sample do not prove prime infinitude or physical causation.'}

def canonical_hash(obj:dict)->str:
    return digest_bytes(json.dumps(obj,sort_keys=True,separators=(',',':')).encode('utf8'))

def record(p:dict)->dict:
    return {'schema':SCHEMA,'generated_utc':datetime.now(timezone.utc).isoformat(),
            'sha256':canonical_hash(p),'payload':p}

def verify(unified:dict, foundation_report:dict, extension_report:dict)->dict:
    if unified.get('schema')!=SCHEMA or unified.get('sha256')!=canonical_hash(unified['payload']):
        raise ValueError('unified report schema/hash mismatch')
    expected=build(foundation_report,extension_report)
    if unified['payload']!=expected:
        raise ValueError('recomputed unified payload differs')
    return {'status':'PASS','schema':SCHEMA,'foundation_edges':expected['foundation_typed_edges'],
           'new_edges':len(expected['extension_typed_edges']),
           'total_claims':len(expected['claims']), 'sha256':unified['sha256']}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='cmd',required=True)
    for name in ('run','verify'):
        p=sub.add_parser(name)
        p.add_argument('--foundation',type=Path,default=Path('egregore_audit.json'))
        p.add_argument('--extension',type=Path,default=Path('egor_capacity_twin_audit.json'))
        if name=='run':p.add_argument('--out',type=Path,default=Path('egor_unified_v02_audit.json'))
        else:p.add_argument('report',type=Path)
    args=parser.parse_args()
    foundation_report=json.loads(args.foundation.read_text())
    extension_report=json.loads(args.extension.read_text())
    if args.cmd=='run':
        r=record(build(foundation_report,extension_report))
        args.out.write_text(json.dumps(r,indent=2)+'\n')
    else:r=json.loads(args.report.read_text())
    print(json.dumps(verify(r,foundation_report,extension_report),indent=2))
if __name__=='__main__':main()
