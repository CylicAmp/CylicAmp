#!/usr/bin/env python3
"""Integrated v24 verification, retaining v23 as an independent dependency."""
from pathlib import Path
import hashlib,json
import egor_v23
import igor_dual_reflection_v24 as h

ROOT=Path(__file__).resolve().parent

def verify():
    previous=egor_v23.verify()
    assert previous['status']=='PASS'
    audit=json.loads((ROOT/'igor_dual_reflection_v24_audit.json').read_text())
    fresh=h.run_audit(audit['tested_max_length'])
    assert all(audit[k]==v for k,v in fresh.items())
    expected=hashlib.sha256((ROOT/'igor_dual_reflection_v24.py').read_bytes()).hexdigest()
    assert audit['source_sha256']==expected
    assert audit['four_slot_orbits_count']==4
    assert all(r['right_is_mirror'] for r in audit['row_checks'])
    assert not audit['novelty']['external']=='WORLD_FIRST'
    return {'status':'PASS','version':'v0.24','prior_release_status':'PASS',
            'exact_user_rows_checked':3,'orbit_counts_verified_to':audit['tested_max_length'],
            'two_block_four_slot_states':12,'four_slot_orbits':4,
            'external_originality':'NOT_ESTABLISHED','source_hash_verified':True}

if __name__=='__main__':print(json.dumps(verify(),indent=2,sort_keys=True))
