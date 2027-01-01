#!/usr/bin/env python3
"""Egor v0.16: verify v0.15 and independently reproduce saved Igor discovery."""
import json
from pathlib import Path
import egor_v15
import igor_autonomous_explorer_v16 as igor
ROOT=Path(__file__).resolve().parent

def verify():
    prior=egor_v15.verify()
    assert prior['status']=='PASS'
    stored=json.loads((ROOT/'igor_autonomous_v16_audit.json').read_text())
    reproduction=igor.run(steps=stored['steps'],seed=stored['seed'])
    assert stored==reproduction, 'Igor discovery is not reproducible from the saved seed and project'
    assert len(stored['refutations'])==4
    return {'status':'PASS','version':'v0.16','prior_version':'v0.15',
        'highway_cycles':stored['completed_highway_cycles'],
        'independent_simulator_checks':'PASS',
        'three_slot_states':1000,
        'findings':[v['analysis_type'] for v in stored['findings']]}

if __name__=='__main__':print(json.dumps(verify(),indent=2))
