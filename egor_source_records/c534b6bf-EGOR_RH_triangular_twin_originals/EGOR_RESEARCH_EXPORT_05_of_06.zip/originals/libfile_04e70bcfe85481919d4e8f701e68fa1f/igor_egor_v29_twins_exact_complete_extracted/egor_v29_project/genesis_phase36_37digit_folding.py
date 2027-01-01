#!/usr/bin/env python3
"""Genesis: exact 37-digit adjacent-merge folding and 1..9 rotation.

No external dependencies. A folding row merges ONE adjacent pair; unlike
parallel neighbor summing, this preserves the ordinary integer sum.

Zero digits are accepted for folding but rejected for the 1..9 rotation,
whose behavior on zero has not been supplied by the user.
"""
import argparse
import json
import math
import random
from pathlib import Path

DEFAULT = '136' + '123456789'*3 + '1234567'  # precisely 37 digits; no zero


def parse_digits(value, width=37):
    value = str(value)
    if len(value) != width or not value.isascii() or not value.isdecimal() or value[0] == '0':
        raise ValueError(f'expected a positive {width}-digit decimal integer (leading digit nonzero)')
    return tuple(int(c) for c in value)


def dr(value):
    if value < 0:
        raise ValueError('digital root requires a nonnegative integer')
    return 0 if value == 0 else 1 + (value - 1) % 9


def fold_rows(digits, side='left'):
    if side not in ('left', 'right'):
        raise ValueError('side must be left or right')
    values = tuple(digits)
    if len(values) == 0 or any(x < 0 or not isinstance(x, int) for x in values):
        raise ValueError('require nonempty sequence of nonnegative integers')
    rows = [list(values)]
    total = sum(values)
    while len(values) > 1:
        k = 0 if side == 'left' else len(values) - 2
        values = values[:k] + (values[k] + values[k+1],) + values[k+2:]
        if sum(values) != total:
            raise AssertionError('folding failed to conserve sum')
        rows.append(list(values))
    assert rows[-1] == [total]
    return rows


def rotate_digit(digit):
    if not 1 <= digit <= 9:
        raise ValueError('rotation specified only for digits 1 through 9; zero rule undefined')
    return digit % 9 + 1


def rotate(digits, steps=1):
    if any(not 1 <= x <= 9 for x in digits):
        raise ValueError('zero in input: cannot apply specified 1..9 rotation')
    return tuple(((x - 1 + steps) % 9) + 1 for x in digits)


def orbit(digits):
    """Nine rotations of all-positive digits; proves digital-root cycle."""
    ds = tuple(digits)
    if any(not 1 <= x <= 9 for x in ds):
        raise ValueError('zero rule undefined for rotation')
    initial = dr(sum(ds))
    out = []
    for t in range(9):
        rot = rotate(ds, t)
        total = sum(rot)
        root = dr(total)
        expected = 1 + ((initial - 1 + t*len(ds)) % 9)
        assert root == expected
        out.append({'rotation': t, 'number': ''.join(map(str, rot)), 'fold_total': total,
                    'digit_root': root, 'number_of_folds': len(ds) - 1,
                    'nines_before_next_rotation': rot.count(9)})
    assert rotate(ds, 9) == ds
    return out


def analyze(value=DEFAULT):
    digits = parse_digits(value)
    left, right = fold_rows(digits, 'left'), fold_rows(digits, 'right')
    result = {
        'schema': 'genesis.folding37.v1',
        'input': str(value),
        'digit_count': len(digits),
        'digit_sum': sum(digits),
        'digit_root': dr(sum(digits)),
        'left_merge_rows': left,
        'right_merge_rows': right,
        'fold_count': len(left)-1,
        'fold_conserves_sum': all(sum(row) == sum(digits) for row in left+right),
        'rotation_definition': '1..9 cyclic, zero undefined',
        'rotation': None,
        'rotation_status': 'undefined_contains_zero' if 0 in digits else 'verified',
    }
    if 0 not in digits:
        result['rotation'] = orbit(digits)
        result['rotation_root_period'] = 9 // math.gcd(9, len(digits))
    return result


def run_checks(samples=1000, seed=20261008):
    rng = random.Random(seed)
    zero_count = 0
    for _ in range(samples):
        chars = str(rng.randint(1,9)) + ''.join(str(rng.randint(0,9)) for _ in range(36))
        ds = parse_digits(chars)
        left = fold_rows(ds, 'left')
        right = fold_rows(ds, 'right')
        assert len(left) == len(right) == 37
        assert left[-1] == right[-1] == [sum(ds)]
        assert dr(left[-1][0]) == dr(sum(ds))
        if 0 in ds:
            zero_count += 1
        else:
            roots = [row['digit_root'] for row in orbit(ds)]
            assert sorted(roots) == list(range(1,10))
    # An independent 1..9-only cohort tests nine-root property.
    for _ in range(samples):
        ds = tuple(rng.randint(1,9) for _ in range(37))
        assert sorted(v['digit_root'] for v in orbit(ds)) == list(range(1,10))
        assert len({v['digit_root'] for v in orbit(ds[:36])}) == 1
    assert fold_rows((1,3,6),'left') == [[1,3,6],[4,6],[10]]
    assert fold_rows((2,2,2),'right') == [[2,2,2],[2,4],[6]]
    assert len(orbit(tuple(range(1,10))*4+(1,))) == 9
    return {'random_37_digit_cases':samples, 'random_37_digit_cases_containing_zero':zero_count,
            'independent_37_digit_rotation_cases':samples,
            'all_tests':'PASS', 'invariant':'sum of entries preserved at every adjacent-merge row'}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--number',default=DEFAULT)
    ap.add_argument('--json',default='/mnt/data/genesis_phase36_37digit_folding.json')
    ap.add_argument('--test-count',type=int,default=1000)
    args=ap.parse_args()
    report=analyze(args.number)
    report['test_report']=run_checks(args.test_count)
    if args.json:
        Path(args.json).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print('Input:',report['input'])
    print('Width:',report['digit_count'],'Fold rows:',report['fold_count'])
    print('First left readouts:',[row[0] for row in report['left_merge_rows'][:5]])
    print('Final sum:',report['digit_sum'],'Digital root:',report['digit_root'])
    print('Rotation status:',report['rotation_status'])
    if report['rotation']:
        print('Nine roots:',[r['digit_root'] for r in report['rotation']])
        print('Nine totals:',[r['fold_total'] for r in report['rotation']])
    print('Regression:',report['test_report'])
    print('Saved:',args.json)

if __name__=='__main__':
    main()
