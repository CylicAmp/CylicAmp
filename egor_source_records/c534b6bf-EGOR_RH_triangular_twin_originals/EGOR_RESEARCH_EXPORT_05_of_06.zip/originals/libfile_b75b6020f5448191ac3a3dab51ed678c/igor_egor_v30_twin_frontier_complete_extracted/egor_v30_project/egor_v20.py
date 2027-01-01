#!/usr/bin/env python3
"""Egor v0.20: verify previous release plus the productive recursion experiment."""
from __future__ import annotations
import json
from collections import Counter
from pathlib import Path

import egor_v19
import igor_productive_recursive_v20 as loop

ROOT=Path(__file__).resolve().parent


def verify():
    parent=egor_v19.verify()
    assert parent['status']=='PASS'
    st=loop.verify_state(json.loads((ROOT/'igor_v20_state.json').read_text()))
    gen1=json.loads((ROOT/'igor_v20_generation1_report.json').read_text())
    gen2=json.loads((ROOT/'igor_v20_generation2_report.json').read_text())
    recheck=json.loads((ROOT/'igor_v20_resource_retest.json').read_text())
    assert st['rounds_total']==36
    assert st['generation_runs']==2
    assert (gen1['rounds_this_run'],gen2['rounds_this_run'])==(24,12)
    assert gen1['rounds_total']==24 and gen2['rounds_total']==36
    assert st['history_chain_sha256']==gen2['history_chain_sha256']
    assert len(st['recent_events'])==36
    counts=Counter(x['grade'] for x in st['recent_events'])
    assert counts==Counter({'PROVED':29,'FINITE_VERIFIED':4,
                            'REJECTED':2,'EXECUTION_FAILURE':1})
    assert st['totals']['new_to_ledger']==31
    assert all(e['counterexample'] is not None for e in st['recent_events']
               if e['grade']=='REJECTED')
    err=[e for e in st['recent_events'] if e['grade']=='EXECUTION_FAILURE']
    assert len(err)==1 and err[0]['round']==25 and err[0]['error']=='MemoryError: '
    assert recheck['evaluation_ok'] and recheck['grade']=='FINITE_VERIFIED'
    assert recheck['independent_oracle'] is True and recheck['new_address_space_cap_mib']==768
    assert loop.digest({k:v for k,v in recheck.items() if k!='content_sha256'})==recheck['content_sha256']
    for p in (gen1,gen2):
        assert loop.digest({k:v for k,v in p.items() if k!='content_sha256'})==p['content_sha256']
    return {'status':'PASS','version':'v0.20','prior_status':parent['status'],
            'prior_version':parent['version'], 'research_rounds':36,
            'proof_certificates':counts['PROVED'],
            'finite_verified':counts['FINITE_VERIFIED'],
            'counterexample_rejections':counts['REJECTED'],
            'worker_errors_recorded':counts['EXECUTION_FAILURE'],
            'failed_400_cycle_holdout_retested_successfully':True,
            'saved_claims':len(st['claim_registry']),
            'max_saved_recent_events':40,
            'bounded_state_integrity':True,
            'replay_chain_sha256':st['history_chain_sha256']}


if __name__=='__main__':
    print(json.dumps(verify(),indent=2))
