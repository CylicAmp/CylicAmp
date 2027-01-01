#!/usr/bin/env python3
"""Egor v0.10 coordinator: verify preserved v0.9 before adding typed v0.10 links."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import egor_v09
import egor_orbit_matrix_v10 as v10
ROOT=Path(__file__).resolve().parent
SCHEMA='egor.unified.v0.10'


def digest(payload):
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def new_edges(audit):
    edges=[]
    def add(op,source,target,detail=None,evidence='EXACT_ARITHMETIC'):
        edges.append({'operator':op,'source':str(source),'target':str(target),
                      'detail':detail or {},'evidence':evidence})
    o=audit['orbit']
    for i,x in enumerate(o['cycle']):
        y=o['cycle'][(i+1)%3]
        add('ROTATE_RIGHT_3',f'number:{x}',f'number:{y}',{'cycle_index':i})
    for r in o['pair_results']:
        a,b=r['left'],r['right']
        tag=f'{a}|{b}'
        add('ADD',tag,r['addition'])
        add('SUBTRACT',tag,r['signed_difference'])
        add('MULTIPLY',tag,r['product'])
        add('PERCENT_PRODUCT_SCALED_TO_CENTS',tag,r['percent_cents_integer'],{'denominator':100})
        add('EXACT_RATIO',tag,r['left_over_right']['exact_fraction'])
        add('EXACT_RECIPROCAL',tag,r['right_over_left']['exact_fraction'])
    for row in audit['alternating']['rows']:
        add('ADD_COMPLEMENT_ALTERNATING_WORDS',
            f"{row['terminal_2']}|{row['terminal_1']}",row['sum_of_integers'],{'length':row['length']})
    for x,rem in zip(('2','1'),audit['alternating']['mod_37']):
        add('REDUCE_MOD_37',f'word:terminal_{x}',f'residue:{rem}',{'width':37})
    add('EXACT_SYMMETRIC_SPECTRUM','matrix:121/212/121',
        'lambda*(lambda**2-3*lambda-6)',{'trace':3,'trace_square':21,'determinant':0})
    add('SUM_CYCLIC_ROTATIONS','orbit:121/112/211',444,{'factorization':'4*111=4*3*37'})
    for tag,value in [('A/B, odd lengths','7/4'),('B/A, odd lengths','4/7')]:
        add('ASYMPTOTIC_RATIO_LIMIT',tag,value,{'domain':'odd positive lengths n→infinity'},'PROVED_LIMIT')
    assert len(edges)==3+18+37+2+1+1+2==64
    return edges


def build(root=ROOT):
    root=Path(root)
    upstream=egor_v09.verify(root)
    current=v10.verify_audit(root/'egor_orbit_matrix_v10_audit.json')
    report=v10.make_audit()
    edges=new_edges(report)
    previous=upstream['combined_typed_links']
    assert previous==11121
    return {'schema':SCHEMA,'project':'Egor (Egregore)','upstream_release':'v0.9',
            'upstream_verification':upstream,'current_verification':current,
            'new_edges':edges,'new_edge_total':len(edges),'previous_edge_records':previous,
            'combined_edge_records':previous+len(edges),
            'matrix_spectrum_exact':report['grid']['eigenvalue_exact'],
            'three_digit_orbit':report['orbit']['cycle'],
            '37_digit_difference':report['alternating']['integer_difference'],
            '37_digit_sum':report['alternating']['integer_sum'],
            'limitations':{'finite_37_digit_ratio_is_exactly_seven_four':False,
                           'decimal_fraction_digital_root_requires_specified_scaling':True,
                           'prime_or_rh_results_claimed':False,
                           'full_length_ratio_limit_exists':False}}


def write(path=None,root=ROOT):
    root=Path(root)
    path=Path(path or root/'egor_unified_v10_audit.json')
    payload=build(root)
    obj={'schema':SCHEMA,'sha256':digest(payload),'payload':payload}
    path.write_text(json.dumps(obj,indent=2)+'\n',encoding='utf-8')
    return obj


def verify(path=None,root=ROOT):
    root=Path(root)
    path=Path(path or root/'egor_unified_v10_audit.json')
    saved=json.loads(path.read_text(encoding='utf-8'))
    expected=build(root)
    assert saved['schema']==SCHEMA and saved['sha256']==digest(expected) and saved['payload']==expected
    return {'status':'PASS','previous_edges':expected['previous_edge_records'],
            'new_edges':expected['new_edge_total'],'total_edges':expected['combined_edge_records'],
            'upstream_release_verified':True}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=['run','verify'],nargs='?',default='run')
    cmd=ap.parse_args().command
    if cmd=='run':write()
    print(json.dumps(verify(),indent=2))
if __name__=='__main__':main()
