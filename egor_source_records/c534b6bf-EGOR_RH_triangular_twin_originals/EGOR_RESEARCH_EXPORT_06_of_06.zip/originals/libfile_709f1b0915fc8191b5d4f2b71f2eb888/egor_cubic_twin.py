#!/usr/bin/env python3
"""Reproduce cubic residues mod 9 and twin-prime classes (no dependencies)."""
from collections import Counter
from math import isqrt
import json
from pathlib import Path


def sieve(limit):
    """Boolean sieve for integers 0 through limit (inclusive)."""
    prime = bytearray(b'\x01') * (limit + 1)
    prime[:2] = b'\x00\x00'
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            start = p * p
            prime[start:limit+1:p] = b'\x00' * ((limit - start)//p + 1)
    return prime


def check(limit):
    """Both members must be strictly less than limit."""
    is_prime = sieve(limit - 1)
    counts = Counter()
    all_pairs = 0
    exceptions = []
    for p in range(3, limit - 2, 2):
        q = p + 2
        if is_prime[p] and is_prime[q]:
            all_pairs += 1
            if p == 3:
                exceptions.append([p, q])
                continue
            r = (p % 9, q % 9)
            assert r in {(2, 4), (5, 7), (8, 1)}, r
            assert (pow(p, 3, 9), pow(q, 3, 9)) == (8, 1)
            assert (p**3 + q**3) % 36 == 0
            counts[r] += 1
    return {
        'limit_exclusive': limit,
        'all_twin_pairs': all_pairs,
        'exceptional_pairs': exceptions,
        'nonexceptional_pairs': sum(counts.values()),
        'class_counts': {f'{a},{b}': counts[(a,b)] for a,b in ((2,4),(5,7),(8,1))},
    }


def run():
    triads = {
        '0': [x for x in range(9) if pow(x,3,9) == 0],
        '1': [x for x in range(9) if pow(x,3,9) == 1],
        '8': [x for x in range(9) if pow(x,3,9) == 8],
    }
    assert triads == {'0': [0,3,6], '1': [1,4,7], '8': [2,5,8]}
    assert all(pow(pow(x,3,9),3,9) == pow(x,3,9) for x in range(9))
    assert all(((6*k-1)**3+(6*k+1)**3) == 36*k*(12*k*k+1) for k in range(1,10001))
    results = {
        'status': 'VERIFIED_FINITE_AND_ALGEBRAIC',
        'modulus': 9,
        'cubic_triads': triads,
        'cubic_idempotent': True,
        'twin_cube_output_mod9': [8,1],
        'sum_of_cubes_identity': '(6k-1)^3+(6k+1)^3=36k(12k^2+1)',
        'limits': [check(n) for n in (10000,100000,1000000)],
        'limitations': ['Congruences alone do not prove either number prime',
                        'This cubic mapping discards information and cannot identify prime pairs'],
    }
    out = Path(__file__).with_name('results.json')
    out.write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(results, indent=2))
    return results

if __name__ == '__main__':
    run()
