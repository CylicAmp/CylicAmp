#!/usr/bin/env python3
"""Egor v0.15: three-slot conserved integer balancing and exact additive folds.

No interpretation is assigned to the user's RO|LO / LE|RO direction labels.
Input domain is fixed-width three decimal digits (including 001 etc.).
"""
from __future__ import annotations
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

USER_EXCLUSION_ROWS = [
    (111, 121, 212), (222, 212, 121), (333, 313, 131),
    (444, 414, 141), (555, 515, 515), (666, 616, 161),
    (777, 717, 171), (888, 818, 181), (999, 919, 191),
]
USER_TRANSFORMS = [123, 313, 212, 114, 221, 132, 222]


def digital_root(n: int) -> int:
    if n < 0: raise ValueError('digital root needs nonnegative n')
    return 0 if n == 0 else 1 + (n-1) % 9


def triple(n: int) -> tuple[int, int, int]:
    if not 0 <= n <= 999: raise ValueError('integer outside 000..999')
    return (n//100, n//10 % 10, n % 10)


def energy3(x: tuple[int, int, int]) -> int:
    """3 * sum((xi-mean)**2), exact integer."""
    s = sum(x)
    return 3 * sum(t*t for t in x) - s*s


def balanced(x: tuple[int, int, int]) -> bool:
    return max(x)-min(x) <= 1


def transfer_path(x: tuple[int, int, int]) -> list[dict]:
    """Stable-tie highest -> lowest unit transfer until integer-optimal."""
    if len(x) != 3 or any(not isinstance(t, int) or t < 0 for t in x):
        raise ValueError('three nonnegative integer slots required')
    path = [{'state': list(x), 'energy3': energy3(x), 'operation': 'initial'}]
    initial_s = sum(x)
    while not balanced(x):
        high = max(range(3), key=lambda i: x[i])
        low = min(range(3), key=lambda i: x[i])
        old = x
        arr = list(x)
        arr[high] -= 1
        arr[low] += 1
        x = tuple(arr)
        expected_delta = -6*(old[high]-old[low]-1)
        assert energy3(x)-energy3(old) == expected_delta < 0
        assert sum(x) == initial_s
        path.append({'state': list(x), 'energy3': energy3(x),
                     'operation': 'one_unit_transfer', 'from_index': high,
                     'to_index': low, 'energy3_delta': expected_delta})
    q, r = divmod(initial_s, 3)
    assert sorted(x) == [q]*(3-r)+[q+1]*r
    assert energy3(x) == r*(3-r)
    return path


def fold(x: tuple[int, int, int], side: str = 'tail') -> dict:
    """Adjacent additive fold, then sum; don't concatenate multi-digit slots."""
    if len(x) != 3: raise ValueError('three slots required')
    if side == 'tail':
        two = (x[0], x[1]+x[2])
    elif side == 'head':
        two = (x[0]+x[1], x[2])
    else:
        raise ValueError('side must be head/tail')
    return {
        'two_slots': list(two),
        'two_digit_decimal_representation': ''.join(map(str, two)) if all(0 <= t <= 9 for t in two) else None,
        'one_slot': sum(two),
        'conserves_sum': sum(two) == sum(x),
        'digital_root_of_total': digital_root(sum(two)),
    }


def record(n: int) -> dict:
    x = triple(n)
    path = transfer_path(x)
    s = sum(x)
    q, r = divmod(s, 3)
    y = tuple(path[-1]['state'])
    return {
        'input': f'{n:03d}', 'digits': list(x), 'sum': s,
        'digit_root': digital_root(s), 'quotient': q, 'remainder': r,
        'exact_equal_three_slots': r == 0,
        'already_integer_balanced': balanced(x),
        'optimal_state': list(y), 'unit_transfers': len(path)-1,
        'initial_energy3': energy3(x), 'final_energy3': energy3(y),
        'head_fold_original': fold(x, 'head'),
        'tail_fold_original': fold(x, 'tail'),
    }


def exclusion_audit() -> dict:
    unique = sorted({v for row in USER_EXCLUSION_ROWS for v in row})
    return {
        'proposed_rows': [list(row) for row in USER_EXCLUSION_ROWS],
        'distinct_values': unique,
        'distinct_count': len(unique),
        'status': 'PROPOSED_ONLY__EXCLUSION_PREDICATE_UNDEFINED',
        'counts_by_remainder': {str(k): val for k, val in sorted(Counter(sum(triple(v)) % 3 for v in unique).items())},
        'warning': 'No samples are excluded from the 999-input theorem audit.',
    }


def audit() -> dict:
    rows = [record(i) for i in range(1, 1000)]
    classes = Counter(r['remainder'] for r in rows)
    prebalanced = Counter(r['remainder'] for r in rows if r['already_integer_balanced'])
    by_transfers = Counter(str(r['unit_transfers']) for r in rows)
    exact = sum(r['exact_equal_three_slots'] for r in rows)
    assert len(rows) == 999 and dict(classes) == {0:333, 1:333, 2:333}
    assert exact == 333
    assert all(r['initial_energy3'] >= r['final_energy3'] for r in rows)
    examples = {f'{n:03d}': {'record': record(n), 'transfer_path': transfer_path(triple(n))}
                for n in (123, 735, 212, 313, 114, 221, 132, 222, 111, 121, 555, 999)}
    assert examples['735']['record']['optimal_state'] == [5, 5, 5]
    assert examples['735']['record']['unit_transfers'] == 2
    assert fold((2,2,2))['two_slots'] == [2,4]
    assert fold((5,5,5))['two_slots'] == [5,10]
    transitions = [{'input': str(n), 'sum': sum(triple(n)),
                    'delta_from_123': sum(triple(n))-6,
                    'sum_preserving_relative_to_123': sum(triple(n)) == 6}
                   for n in USER_TRANSFORMS]
    return {
        'schema': 'egor.three_slot.v15', 'input_domain':'001..999 inclusive, fixed-width 3-digit decimal strings',
        'classification':{'remainder_0':classes[0], 'remainder_1':classes[1], 'remainder_2':classes[2],
                          'exact_three_slot_equal_count':exact, 'near_balanced_initial_count':sum(prebalanced.values()),
                          'already_balanced_by_remainder':{str(k):prebalanced[k] for k in range(3)},
                          'transfer_histogram':dict(sorted(by_transfers.items(),key=lambda kv:int(kv[0]))),
                          'largest_transfer_count':max(r['unit_transfers'] for r in rows)},
        'examples':examples, 'user_exclusions':exclusion_audit(),
        'user_transforms_relative_to_123':transitions,
        'other_observations':{
            'four_twos_fold': {'input':[2,2,2,2], 'paired':[4,4], 'total':8},
            'two_plus_thirteen': {'arithmetic':15, 'digital_root':digital_root(15)},
            'parity_123':[1,0,1], 'parity_1234':[1,0,1,0],
            'RL_RO_LO_LE_labels':'UNDEFINED_MAPPING',
            'skipped_2_then_4_rule':'UNDEFINED_OPERATOR'},
        'proved_formula': 'Exact equality iff S mod 3 == 0; minimum 3*deviation-energy = r*(3-r); unit high->low with gap>=2 lowers energy by 2*(gap-1).',
    }


def csv_audit(path: str | Path) -> None:
    with open(path,'w', newline='',encoding='utf-8') as f:
        w = csv.DictWriter(f,fieldnames=['input','a','b','c','sum','digit_root','remainder','equal_3','already_balanced',
                                          'target_a','target_b','target_c','transfer_count','initial_energy3','final_energy3'])
        w.writeheader()
        for n in range(1,1000):
            v=record(n);x=v['digits'];t=v['optimal_state']
            w.writerow({'input':v['input'], 'a':x[0], 'b':x[1], 'c':x[2],
                        'sum':v['sum'], 'digit_root':v['digit_root'], 'remainder':v['remainder'],
                        'equal_3':int(v['exact_equal_three_slots']),
                        'already_balanced':int(v['already_integer_balanced']),
                        'target_a':t[0],'target_b':t[1],'target_c':t[2],
                        'transfer_count':v['unit_transfers'],
                        'initial_energy3':v['initial_energy3'],'final_energy3':v['final_energy3']})


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',type=int,help='Show detailed transfer path for 000..999')
    p.add_argument('--output',default='egor_three_slot_v15_audit.json')
    p.add_argument('--csv',default='egor_three_slot_v15_999.csv')
    args=p.parse_args()
    if args.input is not None:
        print(json.dumps({'record':record(args.input),'path':transfer_path(triple(args.input))},indent=2))
    else:
        result=audit()
        Path(args.output).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
        csv_audit(args.csv)
        print(json.dumps({'status':'PASS','summary':result['classification'],'output':args.output,'csv':args.csv},indent=2))

if __name__=='__main__': main()
