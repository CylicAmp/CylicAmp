#!/usr/bin/env python3
"""Egor v27 coordinator: retained v26 plus mechanism recursion proof checks."""
from __future__ import annotations
import json
from pathlib import Path
import egor_v26
import igor_duck_mechanics_v27 as duck
import igor_rfs1_v27 as rfs

ROOT=Path(__file__).resolve().parent


def verify():
    old=egor_v26.verify()
    assert old['status']=='PASS'
    saved=json.loads((ROOT/'igor_duck_v27_audit.json').read_text(encoding='utf8'))
    reproduced=duck.run(rounds=40,seed=20261009)
    assert saved==reproduced,'v27 audit does not match fresh reproduction'
    assert len(saved['recursion'])==36
    assert len(saved['mechanics']['privacy_notice']['risk_paths'])==2
    assert len(saved['mechanics']['privacy_notice']['actionable_minimum_cuts'])==2
    assert all(x['status']=='TEST_PLAN_NOT_EXECUTED' for x in saved['recursion'])
    assert not saved['duck_test_example']['intent_inferred']
    vectors=ROOT/'rfs1_vectors'
    names=('breach','compliant','unknown')
    counts={}
    for name in names:
        case=json.loads((vectors/f'{name}_synthetic.json').read_text(encoding='utf8'))
        computed=rfs.evaluate(case, vectors)
        recorded=json.loads((ROOT/f'igor_rfs1_v27_{name}_audit.json').read_text(encoding='utf8'))
        assert computed==recorded, f'RFS-1 {name} result mismatch'
        assert computed['synthetic_fixture'] and computed['conclusion_scope'].startswith('Technical')
        counts[name]=computed['counts']
    assert counts['breach']=={'PASS':1,'FAIL':5,'INDETERMINATE':0,'CONFLICT':1}
    assert counts['compliant']['PASS']==7 and counts['unknown']['INDETERMINATE']==7
    return {'schema':'igor.duck.rfs.coordinator.v27','status':'PASS',
      'previous_release_status':old['status'], 'generated_test_plans':len(saved['recursion']),
      'modeled_privacy_paths':2,'minimal_actionable_cut_size':2,
      'audit_sha256':saved['sha256'],'actual_external_experiments':0,
      'specific_provider_violations_established':0,
      'rfs1_case_counts':counts, 'synthetic_rfs1_cases':3}

if __name__=='__main__':print(json.dumps(verify(),indent=2,sort_keys=True))
