#!/usr/bin/env python3
"""Egor v26 coordinator: complete prior-suite validation plus S8 evidence audit."""
import hashlib
import json
from pathlib import Path
import egor_v25
import igor_s8_recursive_inquiry_v26 as s8
from igor_checkpoint_v25 import read

ROOT=Path(__file__).resolve().parent


def verify():
    old=egor_v25.verify()
    assert old['status']=='PASS'
    audit=json.loads((ROOT/'igor_s8_v26_audit.json').read_text())
    generated=s8.run(seed=audit['seed'],rounds=50)
    # Check content with the independently regenerated source fixture.
    for key in ('events','grade_counts','status','rounds_completed'):
        assert generated[key]==audit[key],key
    checkpoint=read(ROOT/'igor_s8_v26_checkpoint.json')
    assert checkpoint['counter']==20
    assert checkpoint['chain']==audit['checkpoint']['hash_chain_sha256']
    assert not any(e['novelty']=='WORLD_FIRST' for e in audit['events'])
    return {'schema':'igor.s8.coordinator.v26','status':'PASS','prior_release':'PASS',
            'recursive_questions':len(audit['events']),
            'grades':audit['grade_counts'],
            'checkpoint_count':checkpoint['counter'],
            'external_world_first_claims':0}

if __name__=='__main__':print(json.dumps(verify(),indent=2,sort_keys=True))
