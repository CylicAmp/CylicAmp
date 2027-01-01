#!/usr/bin/env python3
"""Egor v0.21 integrated verification coordinator."""
import json
from pathlib import Path
import egor_v20
import igor_commuting_orbits_v21 as ex

ROOT=Path(__file__).resolve().parent

def verify():
    old=egor_v20.verify()
    assert old['status']=='PASS'
    fresh=ex.build_audit(max_length=9,exhaustive_length=5)
    stored=json.loads((ROOT/'igor_v21_audit.json').read_text())
    assert {k:v for k,v in stored.items() if k!='source_sha256'}==fresh
    assert stored['source_sha256']==__import__('hashlib').sha256((ROOT/'igor_commuting_orbits_v21.py').read_bytes()).hexdigest()
    assert fresh['triple']['orbit_count']==29
    assert fresh['full_permutation_extension']['number_classes']==19
    return {'status':'PASS','version':'v0.21','prior_version':old['version'],
       'prior_status':old['status'],'triple_states':729,
       'rotation_only_classes':29,'all_permutation_classes':19,
       'lengths_exhaustively_enumerated':list(range(1,6)),
       'general_formula_verified_through_length':9,
       'source_hash_verified':True}

if __name__=='__main__':print(json.dumps(verify(),indent=2))
