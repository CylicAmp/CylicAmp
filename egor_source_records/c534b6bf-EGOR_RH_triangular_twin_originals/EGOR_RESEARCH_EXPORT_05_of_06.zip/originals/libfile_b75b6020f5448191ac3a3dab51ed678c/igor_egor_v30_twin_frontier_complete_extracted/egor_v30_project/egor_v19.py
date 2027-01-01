#!/usr/bin/env python3
"""Egor v0.19: complete previous-project verification + recursive experiment audit."""
import hashlib
import json
from pathlib import Path
import egor_v18
import igor_recursive_protocol_v19 as protocol

ROOT=Path(__file__).resolve().parent

def verify():
    old=egor_v18.verify()
    assert old['status']=='PASS'
    audit=json.loads((ROOT/'igor_recursive_v19_audit.json').read_text())
    ledger=json.loads((ROOT/'igor_recursive_v19_ledger.json').read_text())
    assert audit['schema']=='igor.recursive.protocol.v19'
    assert audit['prior_ledger_sha256'] is None
    assert audit['source_sha256']==hashlib.sha256((ROOT/'igor_recursive_protocol_v19.py').read_bytes()).hexdigest()
    copy=dict(audit);recorded=copy.pop('content_sha256')
    assert recorded==protocol.sha_json(copy)
    assert audit['summary']['rounds']==20
    assert audit['summary']['execution_failures']==0
    assert sum(audit['summary'][x] for x in ('proof_certificates','finite_verified','rejected'))==20
    assert audit['cross_experiment_generalizations']['triangular_triad_minimal_period']['all_tests_pass']
    fresh=protocol.run(audit['summary']['rounds'],audit['seed'])
    # All mathematical observations, oracle outcomes, and selection decisions must replay.
    fields=('key','grade','novelty','parameters','period','certificate','counterexamples')
    for recorded_row,fresh_row in zip(audit['rounds'],fresh['rounds']):
        assert all(recorded_row.get(x)==fresh_row.get(x) for x in fields)
    assert len(ledger['observations'])==1
    assert ledger['observations'][0]['audit_digest']==recorded
    assert len(ledger['visited_experiments'])==20
    assert sum(v['attempts'] for v in ledger['policy_totals'].values())==20
    return {'status':'PASS','version':'v0.19','prior_version':old['version'],
            'prior_status':old['status'],'completed_rounds':20,
            'source_sha256':audit['source_sha256'],
            'proof_certificates':audit['summary']['proof_certificates'],
            'finite_verified':audit['summary']['finite_verified'],
            'counterexamples_found':audit['summary']['rejected'],
            'exact_prior_replay':True,'no_source_rewrites':True}

if __name__=='__main__':
    print(json.dumps(verify(),indent=2))
