#!/usr/bin/env python3
"""Egor v0.18 coordinator: recursive prior verification + mask geometry proofs."""
import json
from pathlib import Path
import egor_v17
import igor_langton_mask_v18 as m
R=Path(__file__).resolve().parent

def verify():
    old=egor_v17.verify()
    assert old['status']=='PASS'
    summaries={}
    for steps in (1000000,5000000):
        name='igor_langton_mask_v18_audit.json' if steps==1000000 else 'igor_langton_mask_v18_5m_audit.json'
        doc=json.loads((R/name).read_text())
        assert doc['actual_steps_simulated']==steps
        assert doc['verification']['rejected_cycles']=={}
        assert doc['verification']['independent_full_final_grid_equal']
        assert doc['theorem_constants']['initial_black_intersections_all_nonnegative_shifts']=={'0':12,'1':3}
        summaries[str(steps)]={'final_black':doc['final']['black'],
                               'cycles':doc['completed_cycles'],'sha256':doc['final']['black_grid_sha256']}
    assert summaries['1000000']['final_black']==114952
    assert summaries['5000000']['final_black']==576486
    mini=m.simulate(m.ONSET+4*m.PERIOD,compare=True)
    assert mini['verification']['rejected_cycles']=={}
    return {'status':'PASS','version':'v0.18','prior_version':old['version'],
            'prior_status':old['status'],'recorded_runs':summaries,
            'conditional_finite_set_theorem':True,
            'infinite_ant_permanence_proved':False}
if __name__=='__main__':print(json.dumps(verify(),indent=2))
