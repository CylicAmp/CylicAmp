#!/usr/bin/env python3
"""Egor v0.15 integrated audit (earlier files preserved)."""
import json
from pathlib import Path
import egor_three_slot_v15 as v15
import egor_v14

ROOT=Path(__file__).resolve().parent

def verify():
    earlier=egor_v14.verify()
    saved=json.loads((ROOT/'egor_three_slot_v15_audit.json').read_text())
    computed=v15.audit()
    assert saved==computed, 'v0.15 audit mismatch'
    return {'status':'PASS','prior_status':earlier['status'],'version':'v0.15',
            'tested_numbers':999,'balance_classes':computed['classification'],
            'proposed_exclusion_status':computed['user_exclusions']['status']}

if __name__=='__main__': print(json.dumps(verify(),indent=2))
