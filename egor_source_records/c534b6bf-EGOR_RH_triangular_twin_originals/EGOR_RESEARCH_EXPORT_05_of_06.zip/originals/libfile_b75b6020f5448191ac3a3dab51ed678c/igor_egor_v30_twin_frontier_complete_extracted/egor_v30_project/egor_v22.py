#!/usr/bin/env python3
"""Egor v0.22 verification coordinator. Previous releases untouched."""
import hashlib
import json
from pathlib import Path
import egor_v21
import igor_novelty_gate_v22 as discovery
import igor_recursive_novelty_v22 as policy
ROOT=Path(__file__).resolve().parent

def verify():
    prior=egor_v21.verify()
    assert prior['status']=='PASS'
    stored=json.loads((ROOT/'igor_v22_novelty_audit.json').read_text())
    fresh=discovery.discover(max_length=9)
    assert {k:v for k,v in stored.items() if k!='source_sha256'}==json.loads(json.dumps(fresh))
    assert stored['source_sha256']==hashlib.sha256((ROOT/'igor_novelty_gate_v22.py').read_bytes()).hexdigest()
    old=policy.replay_previous(ROOT/'igor_v20_state.json')
    regraded=json.loads((ROOT/'igor_v22_regraded_v20.json').read_text())
    assert regraded==dict(old,policy_comparison=policy.novelty_rewards(old))
    assert all(not c['may_claim_first_discovery'] for c in stored['claims'])
    assert discovery.burnside_counts(5,5)[:2]==(129,77)
    import igor_productive_recursive_v20 as v20
    active=v20.verify_state(json.loads((ROOT/'igor_v22_future_state.json').read_text()))
    assert active['rounds_total']==16
    assert all(not e['first_discovery_claim_allowed'] for e in active['v22_novelty_events'])
    assert discovery.burnside_counts(9,3)[:2]==(29,19)
    return {'version':'v0.22','status':'PASS','old_release_status':prior['status'],
            'search_grid_size':len(stored['records']),
            'internally_new_math_claims':sum(c['internal_newness']=='NEW_TO_EGOR' for c in stored['claims']),
            'certified_world_first_claims':0,
            'dihedral_classes_m5_n5':77,'v20_rounds_reclassified':old['events_available'],
            'novelty_aware_fresh_rounds':active['rounds_total'],
            'source_hash_verified':True}
if __name__=='__main__':print(json.dumps(verify(),indent=2))
