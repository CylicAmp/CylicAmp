#!/usr/bin/env python3
"""Egor v0.14 verifier; previous releases preserved without re-generation."""
from pathlib import Path
import hashlib, json
import egor_trace_permutation_v14 as v14
ROOT=Path(__file__).resolve().parent

def verify():
    saved=json.loads((ROOT/'egor_trace_permutation_v14_audit.json').read_text())
    generated=v14.audit()
    if generated!=saved:raise AssertionError('v0.14 audit differs from source')
    previous=json.loads((ROOT/'egor_77_104_v13_audit.json').read_text())
    prefix=generated['verified_simulated_steady_prefix']
    if previous['extrapolation']['steady_prefix_48_gain']!=prefix['net_gain']:
        raise AssertionError('v0.13 steady-prefix mismatch')
    if previous['relative_milestones']['104']['displacement']!=[-2,2]:
        raise AssertionError('v0.13 displacement mismatch')
    return {'status':'PASS','version':'v0.14',
        'prior_v13_prefix_gain':previous['extrapolation']['steady_prefix_48_gain'],
        'new_verified_prefix_gain':prefix['net_gain'],
        'supplied_trace_net_gain':generated['supplied_trace']['actual_sum_of_listed_flips'],
        'proved_mean_of_123_orbit':generated['permutations']['both_cycle_means'][0]}

if __name__=='__main__':print(json.dumps(verify(),indent=2))
