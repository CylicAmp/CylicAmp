#!/usr/bin/env python3
"""Egor v0.8 coordinator: exact digit permutation arithmetic layered onto v0.7."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone
import egor_v07
import egor_digit_pairs as pairs

ROOT=Path(__file__).resolve().parent
SCHEMA='egor.unified.v0.8'


def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def new_edges(states):
    edges=[]
    def emit(operator, source, target, pair_digits, detail):
        edges.append({'operator':operator,'source':source,'target':target,
                      'digit_pair':pair_digits,'detail':detail,'evidence':'EXACT_ARITHMETIC'})
    for r in states:
        a,b=r['a'],r['b'];tag=f'{a}{b}'; nums=r['numbers']
        ab,ba=nums['AB'],nums['BA']
        emit('PERMUTATION_AB',f'digits:{tag}',f'integer:{ab}',tag,{'order':'AB'})
        emit('PERMUTATION_BA',f'digits:{tag}',f'integer:{ba}',tag,{'order':'BA'})
        for k,v in r['addition'].items():
            emit('DIRECT_ADDITION',f'pair:{tag}:{k}',f'integer:{v}',tag,{'case':k})
        for k,v in r['division_exact'].items():
            emit('RATIONAL_DIVISION',f'pair:{tag}:{k}',f'rational:{v["exact"]}',tag,{'case':k})
        for k,v in r['percentage_of_exact'].items():
            emit('PERCENT_OF',f'pair:{tag}:{k}',f'rational:{v["exact"]}',tag,{'case':k})
        for k,v in r['subtraction'].items():
            emit('DIRECT_SUBTRACTION',f'pair:{tag}:{k}',f'integer:{v}',tag,{'case':k})
        emit('DIGITAL_ROOT_OF_REVERSE_SUM',f'integer:{ab+ba}',f'digitalroot:{r["digital_roots"]["AB_plus_BA"]}',tag,{'modulus':9})
        emit('DIGITAL_ROOT_OF_REVERSE_PRODUCT',f'integer:{ab*ba}',f'digitalroot:{r["digital_roots"]["AB_times_BA"]}',tag,{'modulus':9})
        emit('REVERSE_SUM_IDENTITY',f'pair:{tag}',f'integer:{11*(a+b)}',tag,{'identity':'AB+BA=11(a+b)'})
        emit('REVERSE_DIFFERENCE_IDENTITY',f'pair:{tag}',f'integer:{9*(a-b)}',tag,{'identity':'AB-BA=9(a-b)'})
    assert len(edges)==len(states)*34
    return edges


def build(root=ROOT):
    upstream=egor_v07.verify(root)
    current=pairs.verify(root/'egor_digit_pairs_v08_audit.json')
    new=pairs.build_audit()
    edges=new_edges(new['all_81_ordered_digit_pairs'])
    previous=upstream['integrated_typed_link_records']
    assert previous==8040
    return {'schema':SCHEMA,'project':'Egor (Egregore)',
            'upstream_release':'v0.7','upstream_verification':upstream,
            'digit_pair_verification':current,
            'all_new_edges':edges,'new_edge_total':len(edges),
            'previous_edge_records':previous,'combined_edge_records':previous+len(edges),
            'paired_examples':{'2_7':new['pair_27'],'4_5':new['pair_45']},
            'all_81_ordered_pair_count':81,'six_v07_fold_values':[r['n'] for r in new['six_output_fold_cycle']],
            'limitations':['Percentage-of and modulo are distinct operators.',
                           'Digital root does not preserve literal integer equality.',
                           'Negative integers have modular residues but no digital-root convention by default.',
                           'Fixed pair arithmetic does not imply primality or a new conjecture proof.']}


def save(root=ROOT,path=None):
    path=Path(path or root/'egor_unified_v08_audit.json')
    payload=build(root)
    obj={'schema':SCHEMA,'created_utc':datetime.now(timezone.utc).isoformat(),
         'sha256':digest(payload),'payload':payload}
    path.write_text(json.dumps(obj,indent=2)+'\n')
    return obj


def verify(root=ROOT,path=None):
    path=Path(path or root/'egor_unified_v08_audit.json')
    obj=json.loads(path.read_text())
    expect=build(root)
    assert obj['schema']==SCHEMA and obj['sha256']==digest(expect) and obj['payload']==expect
    return {'status':'PASS','ordered_pair_inputs':81,'new_typed_links':len(expect['all_new_edges']),
            'combined_typed_link_records':expect['combined_edge_records']}


def cli():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=['run','verify']);ap.add_argument('--workdir',type=Path,default=ROOT)
    ap.add_argument('--out',default='egor_unified_v08_audit.json')
    args=ap.parse_args()
    path=args.workdir/args.out
    if args.command=='run':save(args.workdir,path)
    print(json.dumps(verify(args.workdir,path),indent=2))

if __name__=='__main__':cli()
