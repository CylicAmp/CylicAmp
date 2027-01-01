#!/usr/bin/env python3
"""Egor v0.7: 3-digit head/tail folds, cross-fold mixing and six-to-three balance.

Formal distinction:
  slots (x,y) conserve the arithmetic digit sum.
  display_value = 10*x+y preserves value MODULO NINE, not numeric value.
  display_label is decimal concatenation only when x,y are digits (0..9).
The core fold still works if a merged slot exceeds 9; in that case no
2-digit concatenation label is emitted.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path

SCHEMA = 'egor.fold_mixing.v0.7'
ROOT = Path(__file__).resolve().parent


def dr(n: int) -> int:
    if not isinstance(n, int) or n < 0:
        raise ValueError('digital root requires nonnegative integer')
    return 0 if n == 0 else 1 + (n - 1) % 9


def triple(v: int | str | tuple[int, int, int]) -> tuple[int, int, int]:
    if isinstance(v, (tuple, list)):
        t = tuple(v)
    elif isinstance(v, str):
        if len(v) != 3 or not v.isascii() or not v.isdigit():
            raise ValueError('expected three decimal digits')
        t = tuple(map(int, v))
    elif type(v) is int and 0 <= v <= 999:
        t = tuple(map(int, f'{v:03d}'))
    else:
        raise ValueError('expected three decimal digits')
    if len(t) != 3 or any(type(x) is not int or x < 0 or x > 9 for x in t):
        raise ValueError('expected three digits from 0..9')
    return t


def fold(value: int | str | tuple[int, int, int], side: str) -> dict:
    a, b, c = t = triple(value)
    if side == 'head':
        slots = (a + b, c)
    elif side == 'tail':
        slots = (a, b + c)
    else:
        raise ValueError('side must be head or tail')
    weighted = 10 * slots[0] + slots[1]
    source_int = 100 * a + 10 * b + c
    assert sum(slots) == sum(t)
    assert (weighted - source_int) % 9 == 0
    valid_label = all(0 <= x <= 9 for x in slots)
    return {
        'source_digits': list(t), 'side': side, 'folded_slots': list(slots),
        'arithmetic_slot_sum': sum(slots),
        'weighted_value': weighted,
        'decimal_two_slot_label': ''.join(map(str, slots)) if valid_label else None,
        'valid_two_decimal_digits': valid_label,
        'digital_root': dr(weighted),
        'mod9_shift_from_original': (weighted - source_int) // 9,
    }


def cyclic_orbit(v: int | str | tuple[int, int, int]) -> list[tuple[int,int,int]]:
    t = triple(v)
    return [t, (t[2], t[0], t[1]), (t[1], t[2], t[0])]


def balanced_from_paired_six(left, right) -> dict:
    left = triple(left); right = triple(right)
    joined = left + right
    folded = [joined[j] + joined[j+1] for j in (0,2,4)]
    total = sum(joined)
    q, r = divmod(total, 3)
    target = sorted([q]*(3-r) + [q+1]*r)
    # Choose nearest target via minimal unit transports, then lexicographic.
    target = min(set(itertools.permutations(target)),
                 key=lambda t: (sum(abs(x-y) for x,y in zip(folded,t))//2,t))
    state = folded.copy()
    moves = []
    for i in range(3):
        for j in range(3):
            if state[i] > target[i] and state[j] < target[j]:
                amount = min(state[i]-target[i], target[j]-state[j])
                state[i] -= amount
                state[j] += amount
                moves.append({'from_slot':i+1,'to_slot':j+1,
                              'amount':amount,'after':state.copy()})
    assert tuple(state) == target
    return {'six_slots':list(joined),'three_adjacent_pair_sums':folded,
            'total':total,'target':list(target),
            'exact_three_slot_equal':r == 0,
            'unit_transfers':sum(x['amount'] for x in moves),
            'transfer_steps':moves}


def mix(left, right, left_side='tail', right_side='head') -> dict:
    L = triple(left); R = triple(right)
    lf = fold(L,left_side); rf=fold(R,right_side)
    original = sum(L)+sum(R)
    folded_sum = lf['weighted_value'] + rf['weighted_value']
    original_numbers = int(''.join(map(str,L))) + int(''.join(map(str,R)))
    assert dr(original) == dr(folded_sum) == dr(original_numbers)
    return {'left':list(L), 'right':list(R), 'left_fold':lf,
            'right_fold':rf, 'combined_weighted_value':folded_sum,
            'combined_digit_sum':sum(map(int,str(folded_sum))),
            'digital_root':dr(folded_sum),
            'original_six_slot_sum':original,
            'original_three_digit_numbers_sum':original_numbers,
            'mod9_verified':True,
            'adjacent_pair_fold':balanced_from_paired_six(L,R)}


def main_orbit_records() -> list[dict]:
    return [mix(a,b,ls,rs)
            for a in cyclic_orbit('122')
            for b in cyclic_orbit('112')
            for ls in ('head','tail')
            for rs in ('head','tail')]


def exhaustive_900_square() -> dict:
    """All 900^2 ordered pairs; all four independent head/tail options.

    A full brute-force audit: 3,240,000 congruence checks, not a sampling.
    Avoid persisting 810k repetitive records; count all cases.
    """
    states=[]
    for n in range(100,1000):
        tup=triple(n)
        fH=fold(tup,'head')['weighted_value']; fT=fold(tup,'tail')['weighted_value']
        states.append((n,dr(n),(fH, fT)))
    violations=0; checks=0
    for a,ra,fa in states:
        for b,rb,fb in states:
            expected=dr(a+b)
            for va in fa:
                for vb in fb:
                    checks+=1
                    if dr(va+vb)!=expected: violations+=1
    return {'input_states':900,'ordered_pairs':810000,
            'fold_orientation_combinations':4,
            'checks':checks,'violations':violations,
            'all_valid':violations==0}


def make_audit(exhaustive=True) -> dict:
    orientation_records=main_orbit_records()
    examples=[mix('122','112','tail','head'),
              mix('122','211','tail','tail')]
    values=Counter(x['combined_weighted_value'] for x in orientation_records)
    assert set(values)=={27,36,45,54,63,72}
    assert len(orientation_records)==36
    assert all(x['digital_root']==9 and x['original_six_slot_sum']==9 for x in orientation_records)
    assert examples[0]['adjacent_pair_fold']['three_adjacent_pair_sums']==[3,3,3]
    assert examples[1]['adjacent_pair_fold']['three_adjacent_pair_sums']==[3,4,2]
    result={'schema':SCHEMA,'claim':'orbit orientations and head/tail folds retain digital root 9',
            'examples':examples,'cyclic_left':[list(x) for x in cyclic_orbit('122')],
            'cyclic_right':[list(x) for x in cyclic_orbit('112')],
            'all_36_orbit_mixes':orientation_records,
            'combined_value_distribution':{str(k):v for k,v in sorted(values.items())},
            'exact_theorem':{
                'head':'H(abc)=10(a+b)+c; abc-H(abc)=90a',
                'tail':'T(abc)=10a+(b+c); abc-T(abc)=90a+9b',
                'cross_sum':'DR(F(x)+G(y))=DR(x+y) for F,G in {H,T}',
                'six_slot_sum':'S(122)+S(112)=S(122)+S(211)=9',
                'prime_inference':'none'},
            'limitations':['A merged slot greater than 9 is not a decimal digit.',
                           'The 36 numerical outputs are not all 36; 36 counts orientation cases.',
                           'The six-to-three grouping is a separate operation from per-triple head/tail folding.',
                           'Digital-root agreement alone cannot establish equality of integers.']}
    if exhaustive:result['exhaustive_900_by_900']=exhaustive_900_square()
    return result


def json_hash(obj) -> str:
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def audit_write(path:Path, csv_path:Path):
    payload=make_audit()
    envelope={'schema':SCHEMA, 'sha256':json_hash(payload), 'payload':payload}
    path.write_text(json.dumps(envelope,indent=2)+'\n')
    with csv_path.open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['left','right','left_fold','right_fold','left_fold_slots','right_fold_slots',
                    'combined','digital_root','paired_six_slots','pair_sums','target','moves'])
        for r in payload['all_36_orbit_mixes']:
            w.writerow([''.join(map(str,r['left'])),''.join(map(str,r['right'])),
                        r['left_fold']['side'],r['right_fold']['side'],
                        str(r['left_fold']['folded_slots']),str(r['right_fold']['folded_slots']),
                        r['combined_weighted_value'],r['digital_root'],
                        str(r['adjacent_pair_fold']['six_slots']),
                        str(r['adjacent_pair_fold']['three_adjacent_pair_sums']),
                        str(r['adjacent_pair_fold']['target']),
                        r['adjacent_pair_fold']['unit_transfers']])
    return {'audit_json':str(path),'orbit_csv':str(csv_path),
            'orbit_cases':36,'full_pair_checks':payload['exhaustive_900_by_900']['checks'],
            'violations':payload['exhaustive_900_by_900']['violations']}


def verify_audit(path:Path):
    envelope=json.loads(path.read_text())
    if envelope['schema'] != SCHEMA or envelope['sha256'] != json_hash(envelope['payload']):
        raise AssertionError('signature mismatch')
    expected=make_audit()
    if envelope['payload'] != expected:
        raise AssertionError('audit does not match recomputation')
    return {'status':'PASS','full_checks':expected['exhaustive_900_by_900']['checks'],
            'orbit_cases':36}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=['pair','audit','verify'])
    ap.add_argument('--left',default='122');ap.add_argument('--right',default='112')
    ap.add_argument('--left-side',choices=['head','tail'],default='tail')
    ap.add_argument('--right-side',choices=['head','tail'],default='head')
    ap.add_argument('--out',type=Path,default=ROOT/'egor_fold_mixing_v07_audit.json')
    ap.add_argument('--csv',type=Path,default=ROOT/'egor_fold_mixing_v07_orbits.csv')
    args=ap.parse_args()
    if args.command=='pair':
        print(json.dumps(mix(args.left,args.right,args.left_side,args.right_side),indent=2))
    elif args.command=='audit':print(json.dumps(audit_write(args.out,args.csv),indent=2))
    else:print(json.dumps(verify_audit(args.out),indent=2))

if __name__=='__main__':main()
