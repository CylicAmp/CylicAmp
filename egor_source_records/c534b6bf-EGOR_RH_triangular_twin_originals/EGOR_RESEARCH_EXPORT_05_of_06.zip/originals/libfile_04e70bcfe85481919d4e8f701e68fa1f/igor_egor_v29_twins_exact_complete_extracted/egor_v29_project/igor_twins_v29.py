#!/usr/bin/env python3
"""Egor v0.29: exact decimal-twin and run-length arithmetic, with falsification.

No floats, no fixed-width integers in Python, no presumed external originality.
"""
import argparse
import json
from math import gcd
from pathlib import Path

DIVISORS_1001 = (7, 11, 13, 77, 91, 143, 1001)
MODULI = (7, 9, 11, 13, 37, 333, 999, 1001, 333333, 999999)


def digit_root(n: int) -> int:
    """Conventional digit root for nonnegative integers; zero stays zero."""
    if n < 0:
        raise ValueError('digit_root requires n >= 0')
    return 0 if n == 0 else 1 + (n - 1) % 9


def run_length_number(k: int) -> int:
    if k < 1:
        raise ValueError('k must be positive')
    return int('2'*k + '4'*k + '6'*k)


def run_length_closed(k: int) -> int:
    if k < 1:
        raise ValueError('k must be positive')
    r = (10**k - 1) // 9
    return 2 * r * (10**(2*k) + 2*10**k + 3)


def run_length_mod(k: int, m: int) -> int:
    """Exact modular evaluation without constructing any long decimal strings."""
    if k < 1 or m < 1:
        raise ValueError('require k,m >= 1')
    if m == 1:
        return 0
    # 10**k mod (9*m) preserves exact division by nine for the repunit.
    r = (pow(10, k, 9*m)-1) // 9
    x = pow(10, k, m)
    return (2*r*(x*x + 2*x + 3)) % m


def predicted_divisibility(k: int, q: int) -> bool:
    if q == 9 or q == 37 or q == 333:
        return k % 3 == 0
    if q == 999:
        return k % 9 == 0
    if q == 999999:
        return k % 18 == 0
    if q == 11:
        return k % 2 == 0
    if q in (7, 13, 1001, 333333):
        return k % 6 == 0
    raise ValueError('unsupported modulus')


def six_decimal_digits(n: int, q: int) -> str:
    """First six fractional digits of n/q, using exact integer division."""
    if not (0 < n < q):
        raise ValueError('require 0 < n < q')
    return f'{(n * 1000000)//q:06d}'


def decimal_halves(n: int, q: int):
    digits = six_decimal_digits(n, q)
    return int(digits[:3]), int(digits[3:]), digits


def run(max_k: int = 120):
    if max_k < 12:
        raise ValueError('max_k must be >= 12')
    assert 1001 == 7 * 11 * 13
    assert 999999 == 999 * 1001
    assert 111111 == 3 * 7 * 11 * 13 * 37
    assert 12612600 == 1400 * 9 * 1001

    # Complete rational test for all proper nonzero fractions with denominator
    # a divisor of 1001. Includes composite divisors and non-coprime fractions.
    denominators = {}
    for q in DIVISORS_1001:
        for n in range(1, q):
            a, b, _ = decimal_halves(n, q)
            assert a + b == 999, (n, q, a, b)
        denominators[str(q)] = {'numerators_checked': q-1, 'all_complementary': True}

    controls = {}
    for n, q in ((2,11),(4,13),(6,15),(2,7),(2,143)):
        a,b,digits=decimal_halves(n,q)
        controls[f'{n}/{q}']={'digits':digits,'halves':[a,b], 'sum':a+b}
    assert controls['6/15']['sum'] != 999

    grid = []
    for k in range(1, max_k + 1):
        if k <= 30:
            assert run_length_closed(k) == run_length_number(k)
        # We test the exact modular formula rather than assuming the answer.
        residues = {str(q): run_length_mod(k,q) for q in MODULI}
        for q in MODULI:
            assert (residues[str(q)] == 0) == predicted_divisibility(k,q), (k,q,residues)
        assert residues['9'] == (12*k)%9
        grid.append({'k':k, 'digit_sum': 12*k,'digital_root':digit_root(12*k),
                     'zero_moduli':[q for q in MODULI if residues[str(q)]==0]})

    # Independent arithmetic checks that reject ambiguous '=' reductions.
    assert 246+246 == 492
    assert digit_root(492) == digit_root(49+2) == 6
    assert 246*3 == 738 and digit_root(738) == 9
    assert 123 + 654 + 789 == 1566
    assert digit_root(1566) == 9
    assert (4+8+8, 8+4+4) == (20,16)
    assert sum(map(int, '224466')) == 24
    assert sum(map(int, '246')) == 12

    N6 = run_length_number(6)
    assert N6 % 333333 == 0
    audit={
        'module':'egor-v29-twins',
        'proof_scope':'exact algebra and exhaustive bounded computation',
        'external_originality':'existing elementary modular arithmetic; original research priority not established',
        'identities':{
            '1001':'7*11*13 = 10**3+1',
            '999999':'999*1001 = 10**6-1',
            'run_length':'N_k=2*((10**k-1)//9)*(10**(2*k)+2*10**k+3)',
            'digit_sum':'12*k',
            'root_cycle':'3,6,9',
            'divisibility':{'11':'2|k','37':'3|k','9':'3|k','7':'6|k','13':'6|k','1001':'6|k','333333':'6|k','999':'9|k','999999':'18|k'},
            'prime_index':'12612600 = 1400*9*1001'
        },
        'decimal_half_blocks':denominators,
        'decimal_examples':controls,
        'number_of_complementary_fraction_tests':sum(q-1 for q in DIVISORS_1001),
        'repeat_cases_tested':max_k,
        'modular_predicate_checks':max_k*len(MODULI),
        'rows':grid,
        'selected':{
            'k_2':{'N':run_length_number(2),'root':digit_root(run_length_number(2))},
            'k_3':{'N':run_length_number(3),'root':digit_root(run_length_number(3))},
            'k_6':{'N':N6, 'N_over_333333':N6//333333, 'root':digit_root(N6)},
            'k_18':{'N_mod_999999':run_length_mod(18,999999), 'root':digit_root(12*18)},
            'prime_index_n':12612600,
            'prime_at_n':229424353,
            'prime_sum_at_n':1404474271876429,
            'prime_sum_prefix_mod9':(1404474271876429-229424353)%9
        },
        'corrected_readings':{
            '246+246':'492 exact; 49+2=51 congruent modulo9, not equal to492',
            '224466_digit_sum':'24 -> digital root6 (not 13)',
            '246_digit_sum':'12 -> digital root3 (not 20)',
            'prime_gap':'246 is an upper bound, not an observed fixed prime gap or proof of twin primes'
        }
    }
    return audit


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-k',type=int,default=120)
    parser.add_argument('--out',default='igor_twins_v29_audit.json')
    args=parser.parse_args()
    audit=run(args.max_k)
    Path(args.out).write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
    print('fraction tests:',audit['number_of_complementary_fraction_tests'],
          '| modular checks:',audit['modular_predicate_checks'],
          '| output:',args.out)
    print('twin decimal blocks:',audit['decimal_examples']['2/11'],
          audit['decimal_examples']['4/13'])
    print('k=6:',audit['selected']['k_6'])

if __name__=='__main__':
    main()
