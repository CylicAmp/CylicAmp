#!/usr/bin/env python3
"""Egor v0.23 coordinator: verify old release and new hierarchy evidence."""
import hashlib
import json
from pathlib import Path
import egor_v22
import igor_hierarchy_v23 as h

ROOT=Path(__file__).resolve().parent

def verify():
    previous=egor_v22.verify()
    assert previous['status']=='PASS'
    stored=json.loads((ROOT/'igor_hierarchy_v23_audit.json').read_text())
    fresh=h.run_audit(stored['max_exhaustive_length'])
    assert all(stored[k]==v for k,v in fresh.items())
    assert stored['source_sha256']==hashlib.sha256((ROOT/'igor_hierarchy_v23.py').read_bytes()).hexdigest()
    assert h.hierarchical_state_count(4)==32
    assert all(not x.get('may_claim_first_discovery',False) for x in stored['evidence'])
    return {'version':'v0.23','status':'PASS','old_release_status':previous['status'],
            'exhaustive_split_checks':fresh['full_alphabet_cut_equivalence_checks'],
            'flat_states_2111':4,'tagged_hierarchical_states_2111':32,
            'two_level_swap_orbits':6,'world_first_discoveries':0,
            'source_hash_verified':True}

if __name__=='__main__':print(json.dumps(verify(),indent=2))
