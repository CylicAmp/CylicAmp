#!/usr/bin/env python3
"""Full Egor v0.25 coordinator: preserve v24; verify new audit proofs and stress."""
import hashlib
import json
from pathlib import Path
import egor_v24
import igor_apex_recursion_v25 as a
import igor_fibonacci_apex_lift_v25 as f

ROOT=Path(__file__).resolve().parent


def verify():
    inherited=egor_v24.verify()
    assert inherited['status']=='PASS'
    math=json.loads((ROOT/'igor_apex_recursion_v25_audit.json').read_text())
    assert math['source_sha256']==hashlib.sha256((ROOT/'igor_apex_recursion_v25.py').read_bytes()).hexdigest()
    fresh=a.explore()
    assert all(math[k]==v for k,v in fresh.items())
    lift=json.loads((ROOT/'igor_fibonacci_apex_lift_v25_audit.json').read_text())
    assert lift['source_sha256']==hashlib.sha256((ROOT/'igor_fibonacci_apex_lift_v25.py').read_bytes()).hexdigest()
    candidate=f.audit(len(lift['rows']))
    assert all(lift[k]==v for k,v in candidate.items())
    assert lift['not_entailed_by_two_examples']
    stress=json.loads((ROOT/'igor_scheduler_v25_audit.json').read_text())
    assert stress['source_sha256']==hashlib.sha256((ROOT/'igor_scheduler_stress_v25.py').read_bytes()).hexdigest()
    assert stress['status']=='PASS' and stress['all_real_runs_passed']
    assert stress['locked_model']['lost_update_histories']==0
    assert stress['unlocked_negative_control']['lost_update_histories']>0
    assert len(stress['runs'])==20 and len([r for r in stress['runs'] if r['workers']==2])==10
    assert len([r for r in stress['runs'] if r['workers']==4])==10
    assert all(r['status']=='PASS' and r['hash_chain_matches'] for r in stress['runs'])
    assert stress['observed_histories']==sum(r['transactions'] for r in stress['runs'])==1500
    return {'schema':'igor.v25.coordinator','status':'PASS',
            'prior_release':'PASS',
            'pyramids':{'base_masses':[2,5],'total_masses':[4,6],
                        'distinct_rotations_each':3},
            'optional_fibonacci_lift':{'tested_levels':len(lift['rows']),
                                       'originality':'KNOWN_FIBONACCI_RECURRENCE',
                                       'not_entailed_by_examples':True},
            'scheduler':{'seed':stress['schedule_seed'],
                         'locked_model_histories':stress['locked_model']['enumerated_interleavings'],
                         'locked_model_failures':stress['locked_model']['lost_update_histories'],
                         'negative_control_unsafe_histories':stress['unlocked_negative_control']['lost_update_histories'],
                         'real_process_trials':len(stress['runs']),
                         'observed_commits':stress['observed_histories']},
            'external_originality':'NOT_ESTABLISHED'}

if __name__=='__main__':print(json.dumps(verify(),indent=2,sort_keys=True))
