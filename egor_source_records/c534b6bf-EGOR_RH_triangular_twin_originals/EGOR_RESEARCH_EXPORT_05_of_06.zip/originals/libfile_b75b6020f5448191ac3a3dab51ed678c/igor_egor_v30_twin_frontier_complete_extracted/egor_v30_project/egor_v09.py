#!/usr/bin/env python3
"""Egor v0.9 unified coordinator, preserves all upstream v0.8 audits."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import egor_v08
import egor_alternating37 as alternating

ROOT=Path(__file__).resolve().parent
SCHEMA='egor.unified.v0.9'

def digest(payload):
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def new_edges(r):
    edges=[]
    def add(op,source,target,details):
        edges.append({'operator':op,'source':source,'target':target,'detail':details,'evidence':'EXACT_ARITHMETIC'})
    for key,path in r['paths'].items():
        rows=path['rows']
        for k in range(36):
            add(path['initial_edge_operator'] if k==0 else 'PREPEND_OPPOSITE',
                'word:'+rows[k]['word'],'word:'+rows[k+1]['word'],
                {'entry_path':key,'width_before':k+1,'width_after':k+2})
    for n,(a,b) in enumerate(zip(r['canonical_branches']['terminal_1'],r['canonical_branches']['terminal_2']),1):
        add('FLIP_DIGITS_1_2','word:'+a,'word:'+b,{'width':n,'reversible':True})
    for last, record in r['folding'].items():
        for label in ('left_37_rows','right_37_rows'):
            rows=record[label]
            for k in range(36):
                add('FOLD_ADJACENT_'+label.split('_')[0].upper(),
                    'slots:'+','.join(map(str,rows[k])),
                    'slots:'+','.join(map(str,rows[k+1])),
                    {'terminal':last,'step':k+1,'conserved_sum':record['total']})
    seed=r['two_digit_seed_11']
    for mode in ('flip_last_digit','flip_first_digit'):
        item=seed[mode]
        add(item['operator'],'word:11','word:'+item['result'],{'width_before':2,'width_after':2})
    assert len(edges)==4*36+37+2*2*36+2==327
    return edges

def build(root=ROOT):
    root=Path(root)
    upstream=egor_v08.verify(root)
    current=alternating.verify(root/'egor_alternating37_v09_audit.json')
    r=alternating.report()
    edges=new_edges(r)
    previous=upstream['combined_typed_link_records']
    assert previous==10794
    return {'schema':SCHEMA,'project':'Egor (Egregore)','upstream_release':'v0.8',
            'upstream_verification':upstream,'alternating37_verification':current,
            'new_edges':edges,'new_edge_total':len(edges),
            'previous_edge_records':previous,'combined_edge_records':previous+len(edges),
            'canonical_branches_37':r['identity_proof'],'entry_paths':4,
            'number_of_distinct_37digit_words':2,
            'width_37_adjacent_merges_per_word':36,
            'zero_digit_rotation_defined':False,
            'theorems':['Complement (1<->2) maps the two alternating words of each width.',
                        'Reversal fixes each odd-width alternating word, and interchanges the even-width words.',
                        'At width 37 the two digit sums are 55, 56 and residues modulo 999 are 1, 2.',
                        'Digits commute with 1..9 advance only as a distinct operation; no identification is assumed.'],
            'limits':r['limitations']}

def save(root=ROOT,path=None):
    root=Path(root)
    path=Path(path or root/'egor_unified_v09_audit.json')
    payload=build(root)
    obj={'schema':SCHEMA,'sha256':digest(payload),'payload':payload}
    path.write_text(json.dumps(obj,indent=2)+'\n',encoding='utf-8')
    return obj

def verify(root=ROOT,path=None):
    root=Path(root)
    path=Path(path or root/'egor_unified_v09_audit.json')
    recorded=json.loads(path.read_text())
    p=build(root)
    assert recorded['schema']==SCHEMA and recorded['sha256']==digest(p) and recorded['payload']==p
    return {'status':'PASS','v08_preserved':True,
            'new_typed_links':len(p['new_edges']),'combined_typed_links':p['combined_edge_records'],
            'new_branch_paths':p['entry_paths'],'distinct_37digit_states':2}

def cli():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=['run','verify'],nargs='?',default='run')
    args=ap.parse_args()
    if args.command=='run':save()
    print(json.dumps(verify(),indent=2))
if __name__=='__main__':cli()
