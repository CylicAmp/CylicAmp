#!/usr/bin/env python3
"""Verify previous Egor project and recompute Igor's video-triggered math hypotheses."""
import json
from pathlib import Path
import egor_v16
import igor_fibonacci_geometry_v17 as f
ROOT=Path(__file__).resolve().parent

def verify():
    prior=egor_v16.verify()
    if prior['status']!='PASS':raise AssertionError('Prior project failed')
    expected=json.loads((ROOT/'igor_fibonacci_v17_audit.json').read_text())
    actual,_=f.build_report(expected['n_tested'])
    original=dict(expected)
    recorded_source=dict(original['source'])
    for p in ('bytes','sha256','video_file'):
        original['source'].pop(p,None)
    if original!=actual:raise AssertionError('Fibonacci audit has changed')
    if recorded_source.get('sha256'):
        assert len(recorded_source['sha256'])==64
    assert expected['n_tested']==200 and expected['three_slot_equal_count']==50
    return {'status':'PASS','version':'v0.17','prior_version':prior['version'],
            'prior_status':prior['status'],'fibonacci_triples_tested':expected['n_tested'],
            'three_slot_equal_count':expected['three_slot_equal_count'],
            'mod24_six_phase':expected['mod24_residue_sequence_n1_to_12'][:6],
            'observed_video_theorems':False}

if __name__=='__main__':print(json.dumps(verify(),indent=2))
