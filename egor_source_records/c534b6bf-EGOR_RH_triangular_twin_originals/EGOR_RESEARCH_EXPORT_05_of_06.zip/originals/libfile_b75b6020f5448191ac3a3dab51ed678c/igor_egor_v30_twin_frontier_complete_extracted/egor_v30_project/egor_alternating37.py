#!/usr/bin/env python3
"""Egor v0.9 exact alternating 1/2 word growth to width 37.

Separate operations:
  - prepend opposite leading digit (length increases by one),
  - append on the two crossing entry transitions,
  - flip every digit (1<->2),
  - reverse character order,
  - merge adjacent integer slots (36 folds for 37 digits),
  - 1..9 coordinatewise digit rotation (separate operator).
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
from pathlib import Path
from genesis_phase36_37digit_folding import fold_rows, orbit, dr

ROOT=Path(__file__).resolve().parent
SCHEMA='egor.alternating37.v0.9'


def flip(word:str)->str:
    if not word or any(c not in '12' for c in word):
        raise ValueError('word must consist only of 1 and 2')
    return word.translate(str.maketrans('12','21'))


def prepend_opposite(word:str)->str:
    return flip(word[0])+word


def grow_terminal(last:str, width:int=37)->list[str]:
    if last not in ('1','2') or width<1:
        raise ValueError('terminal must be 1 or 2 and width >= 1')
    states=[last]
    while len(states[-1])<width:
        states.append(prepend_opposite(states[-1]))
    return states


def entry_path(start:str, terminal:str, width:int=37)->dict:
    if start not in ('1','2') or terminal not in ('1','2') or width<2:
        raise ValueError('start and terminal must be digits 1 or 2, width >= 2')
    terminal_states=grow_terminal(terminal,width)
    path=[start]+terminal_states[1:]
    first_rule=('PREPEND_OPPOSITE' if start==terminal else 'APPEND_OPPOSITE')
    assert (prepend_opposite(start) if first_rule=='PREPEND_OPPOSITE' else start+flip(start))==path[1]
    assert all(prepend_opposite(path[i])==path[i+1] for i in range(1,width-1))
    return {'starting_digit':start,'terminal_digit':terminal,'initial_edge_operator':first_rule,
            'rows':[{'width':i+1,'word':w,'digit_sum':sum(map(int,w)),'digital_root':dr(sum(map(int,w)))} for i,w in enumerate(path)]}


def identity_proof(width=37):
    a=grow_terminal('1',width)[-1]
    b=grow_terminal('2',width)[-1]
    ia,ib=int(a),int(b)
    sum_repunit=3*((10**width-1)//9)
    unsigned_diff=(10**width-(-1)**width)//11
    signed_diff=unsigned_diff*(1 if width%2 else -1)
    assert ia+ib==sum_repunit
    assert ib-ia==signed_diff
    assert all(int(x)+int(y)==3 for x,y in zip(a,b))
    assert (a==a[::-1])==(width%2==1)
    assert (b==b[::-1])==(width%2==1)
    assert a[::-1]==(a if width%2 else b)
    assert b[::-1]==(b if width%2 else a)
    sa,sb=sum(map(int,a)),sum(map(int,b))
    assert sa == (3*width-(width%2))//2
    assert sb == (3*width+(width%2))//2
    return {'width':width,
            'terminal_1':{'digits':a,'integer':str(ia),'digit_sum':sa,'digital_root':dr(sa),
                          'mod_37':ia%37,'mod_999':ia%999},
            'terminal_2':{'digits':b,'integer':str(ib),'digit_sum':sb,'digital_root':dr(sb),
                          'mod_37':ib%37,'mod_999':ib%999},
            'flip_maps_terminal_1_to_terminal_2':flip(a)==b,
            'each_position_sums_to_3':True,
            'integer_pair_sum':str(sum_repunit),
            'signed_terminal2_minus_terminal1':str(signed_diff),
            'reversal_eigenvalue_of_centered_alternating_vector':1 if width%2 else -1,
            'both_palindromes':width%2==1}


def report(width=37)->dict:
    if width!=37: raise ValueError('This audit records exactly 37 digits. Use identity_proof(n) for other widths.')
    a=grow_terminal('1',width)
    b=grow_terminal('2',width)
    paths={f'from_{start}_to_terminal_{last}':entry_path(start,last,width) for start in '12' for last in '12'}
    folds={}
    rot={}
    for last, words in (('1',a),('2',b)):
        value=words[-1]
        digits=tuple(map(int,value))
        left=fold_rows(digits,'left')
        right=fold_rows(digits,'right')
        assert len(left)==len(right)==37
        assert left[-1]==right[-1]==[sum(digits)]
        folds[f'terminal_{last}']={'left_37_rows':left,'right_37_rows':right,
                                   'total':sum(digits),'merge_operations':36}
        rot[f'terminal_{last}']=orbit(digits)
    proof=identity_proof(width)
    assert (proof['terminal_1']['mod_37'],proof['terminal_2']['mod_37'])==(1,2)
    assert (proof['terminal_1']['mod_999'],proof['terminal_2']['mod_999'])==(1,2)
    assert [d['digit_root'] for d in rot['terminal_1']]==list(range(1,10))
    assert [d['digit_root'] for d in rot['terminal_2']]==list(range(2,10))+[1]
    return {'schema':SCHEMA,'width':width,'paths':paths,'canonical_branches':{'terminal_1':a,'terminal_2':b},
            'two_digit_seed_11':{'seed':'11',
                  'flip_last_digit':{'operator':'REWRITE_LAST_1_TO_2','result':'12'},
                  'flip_first_digit':{'operator':'REWRITE_FIRST_1_TO_2','result':'21'},
                  'note':'11->12 and 11->21 preserve two-digit width; they are not width-growing transfers'},
            'identity_proof':proof,'folding':folds,'nine_digit_rotations':rot,
            'limitations':['1->12 and 2->21 are initial append steps, not prepend growth steps.',
                           'Digit interchange is distinct from reversal and from 1..9 digit advance.',
                           '37 digit fold has 36 adjacent merges; this is not an ordinary arithmetic prime test.',
                           'Modulo-37 and modulo-999 residues do not establish primality.']}


def stable_digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def save(root=ROOT):
    root=Path(root)
    payload=report()
    envelope={'schema':SCHEMA,'sha256':stable_digest(payload),'payload':payload}
    (root/'egor_alternating37_v09_audit.json').write_text(json.dumps(envelope,indent=2)+'\n',encoding='utf-8')
    with (root/'egor_alternating37_v09_37rows.csv').open('w',newline='',encoding='utf-8') as f:
        fields=['length','terminal_1','terminal_2','sum_terminal_1','sum_terminal_2',
                'dr_terminal_1','dr_terminal_2','palindromic','pair_sum']
        w=csv.DictWriter(f,fieldnames=fields)
        w.writeheader()
        for n,(a,b) in enumerate(zip(payload['canonical_branches']['terminal_1'],payload['canonical_branches']['terminal_2']),1):
            sa=sum(map(int,a));sb=sum(map(int,b))
            w.writerow({'length':n,'terminal_1':a,'terminal_2':b,
                         'sum_terminal_1':sa,'sum_terminal_2':sb,'dr_terminal_1':dr(sa),
                         'dr_terminal_2':dr(sb),'palindromic':n%2==1,'pair_sum':str(int(a)+int(b))})
    return envelope


def verify(path=ROOT/'egor_alternating37_v09_audit.json'):
    saved=json.loads(Path(path).read_text())
    expected=report()
    assert saved['schema']==SCHEMA and saved['sha256']==stable_digest(expected) and saved['payload']==expected
    return {'status':'PASS','width':37,'canonical_branches':2,'entry_paths':4,
            'fold_operations_per_37_digit_state':36,'rotations_per_37_digit_state':9}


def cli():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['run','verify','width'],nargs='?',default='run')
    p.add_argument('--digits',type=int,default=37)
    args=p.parse_args()
    if args.command=='width':
        print(json.dumps(identity_proof(args.digits),indent=2))
    else:
        if args.command=='run':save()
        print(json.dumps(verify(),indent=2))

if __name__=='__main__':cli()
