#!/usr/bin/env python3
"""Egor v0.7 integrated coordinator; verifies v0.6 before v0.7 promotion."""
from __future__ import annotations
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import egor_v06
import egor_fold_mixing as fm

ROOT=Path(__file__).resolve().parent
SCHEMA='egor.unified.v0.7'


def digest(payload):
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def new_edges(records):
    edges=[]
    def emit(operator,source,target,record_index,detail):
        edges.append({'operator':operator,'source':source,'target':target,
                      'orbit_case_index':record_index,'detail':detail,
                      'evidence':'EXACT_ARITHMETIC'})
    for i,r in enumerate(records,1):
        l=''.join(map(str,r['left']));s=''.join(map(str,r['right']))
        a=r['left_fold']['weighted_value'];b=r['right_fold']['weighted_value']
        emit('FOLD_'+r['left_fold']['side'].upper(),f'digits:{l}',
             f'folded:{r["left_fold"]["folded_slots"]}',i,{'slots':r['left_fold']['folded_slots'],
             'arithmetic_sum':r['left_fold']['arithmetic_slot_sum']})
        emit('FOLD_'+r['right_fold']['side'].upper(),f'digits:{s}',
             f'folded:{r["right_fold"]["folded_slots"]}',i,{'slots':r['right_fold']['folded_slots'],
             'arithmetic_sum':r['right_fold']['arithmetic_slot_sum']})
        emit('DECIMAL_WEIGHTED_MIX',f'weighted:{a}|{b}',
             f'integer:{a+b}',i,{'numeric_addition':f'{a}+{b}={a+b}',
             'note':'not an assertion of original numeric identity'})
        emit('DIGITAL_ROOT_REDUCE',f'integer:{a+b}',
             f'digitalroot:{r["digital_root"]}',i,{'modulus':9})
        f=r['adjacent_pair_fold']
        emit('FOLD_SIX_TO_THREE',f'six:{f["six_slots"]}',
             f'triple:{f["three_adjacent_pair_sums"]}',i,{'sum':f['total']})
        if f['unit_transfers']==0:
            emit('EQUILIBRIUM_CHECK',f'triple:{f["three_adjacent_pair_sums"]}',
                 f'triple:{f["target"]}',i,{'units_moved':0})
        else:
            emit('INTERNAL_TRANSFER_TO_EQUILIBRIUM',f'triple:{f["three_adjacent_pair_sums"]}',
                 f'triple:{f["target"]}',i,{'units_moved':f['unit_transfers'],
                 'moves':f['transfer_steps']})
    return edges


def build(root=ROOT):
    upstream=egor_v06.verify(root)
    fold_verification=fm.verify_audit(root/'egor_fold_mixing_v07_audit.json')
    fold_payload=json.loads((root/'egor_fold_mixing_v07_audit.json').read_text())['payload']
    edges=new_edges(fold_payload['all_36_orbit_mixes'])
    counts={op:sum(e['operator']==op for e in edges) for op in sorted(set(x['operator'] for x in edges))}
    assert len(edges)==216
    assert upstream['integrated_links']==7824
    return {'schema':SCHEMA,'project_name':'Egor (Egregore)',
            'upstream_v06_verified':upstream,
            'new_fold_verification':fold_verification,
            'all_new_edges':edges, 'new_edge_counts':counts,
            'new_edge_total':len(edges), 'upstream_edges':7824,
            'total_edges_in_record':7824+len(edges),
            'orbit_cases':len(fold_payload['all_36_orbit_mixes']),
            'all_integer_three_digit_pairs_tested':810000,
            'all_independent_fold_cases_tested':3240000,
            'test_failures':fold_payload['exhaustive_900_by_900']['violations'],
            'scope':'exact digit folding, positional cycling and modular invariance; no prime inference'}


def save(root=ROOT,path=None):
    path=path or root/'egor_unified_v07_audit.json'
    payload=build(root)
    envelope={'schema':SCHEMA,'created_utc':datetime.now(timezone.utc).isoformat(),
              'sha256':digest(payload),'payload':payload}
    Path(path).write_text(json.dumps(envelope,indent=2)+'\n')


def verify(root=ROOT,path=None):
    path=path or root/'egor_unified_v07_audit.json'
    obj=json.loads(Path(path).read_text())
    expected=build(root)
    if obj['schema']!=SCHEMA or obj['sha256']!=digest(obj['payload']) or obj['payload']!=expected:
        raise AssertionError('v0.7 full integrated audit mismatch')
    return {'status':'PASS','prior_release':'PASS','orientation_cases':36,
            'exhaustive_fold_checks':3240000,'new_typed_links':216,
            'integrated_typed_link_records':expected['total_edges_in_record']}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=['run','verify'])
    ap.add_argument('--workdir',type=Path,default=ROOT)
    ap.add_argument('--out',type=Path,default=Path('egor_unified_v07_audit.json'))
    args=ap.parse_args()
    path=args.out if args.out.is_absolute() else args.workdir/args.out
    if args.command=='run':save(args.workdir,path)
    print(json.dumps(verify(args.workdir,path),indent=2))

if __name__=='__main__':main()
