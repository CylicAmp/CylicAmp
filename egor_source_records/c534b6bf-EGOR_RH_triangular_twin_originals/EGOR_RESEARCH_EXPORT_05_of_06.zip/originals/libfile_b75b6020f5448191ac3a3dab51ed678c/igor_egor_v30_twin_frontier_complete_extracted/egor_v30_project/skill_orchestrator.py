#!/usr/bin/env python3
"""Exact Egor mathematical workloads, with independently implemented baselines.

No runtime patching, network access, or execution of untrusted shell scripts.
"""
from __future__ import annotations
from math import isqrt
from typing import Any


def prime_reference(n: int) -> bool:
    if n < 2:
        return False
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return False
    return True


def prime_fast(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for d in range(3, isqrt(n) + 1, 2):
        if n % d == 0:
            return False
    return True


def first_divisors_reference(n: int, k: int) -> list[int]:
    """Slow independent oracle, includes n if needed."""
    out = []
    for d in range(1, n + 1):
        if n % d == 0:
            out.append(d)
            if len(out) == k:
                break
    return out


def first_divisors_fast(n: int, k: int) -> list[int]:
    """Enumerate factors via sqrt and retain k smallest in ascending order."""
    low, high = [], []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            low.append(d)
            if d*d != n:
                high.append(n // d)
    return (low + high[::-1])[:k]


def forbidden_residues(q: int) -> tuple[int, int]:
    if q < 5 or not prime_fast(q):
        raise ValueError('wheel factors must be primes >=5')
    inv = pow(6, -1, q)
    return tuple(sorted({inv % q, (-inv) % q}))


def locally_excluded(k: int, q: int) -> bool:
    """Safe only for twin candidates 6k+-1. Preserve endpoints equal to q."""
    lo, hi = 6*k - 1, 6*k + 1
    return ((lo % q == 0 and lo != q) or (hi % q == 0 and hi != q))


def twin_midpoints(limit: int, strategy: str = 'baseline', wheel: tuple[int, ...] = (5, 7, 11)) -> dict:
    if limit < 1 or limit > 100_000:
        raise ValueError('limit must be 1..100000')
    if strategy not in ('baseline', 'fast'):
        raise ValueError('invalid strategy')
    if strategy == 'fast':
        if len(wheel) != len(set(wheel)) or any(q < 5 or not prime_fast(q) for q in wheel):
            raise ValueError('wheel must consist of distinct primes >=5')
    found = []
    excluded = 0
    for k in range(1, limit + 1):
        if strategy == 'fast' and any(locally_excluded(k, q) for q in wheel):
            excluded += 1
            continue
        lo, hi = 6*k - 1, 6*k + 1
        isprime = prime_reference if strategy == 'baseline' else prime_fast
        if isprime(lo) and isprime(hi):
            found.append([lo, hi])
    return {'type':'twin_prime_midpoints','limit':limit,'pairs':found,
            'count':len(found),'excluded_by_wheel':excluded,
            'strategy':strategy,'wheel':list(wheel) if strategy=='fast' else []}


def divisor_sum(limit: int, k: int, strategy: str='baseline') -> dict:
    if not (2 <= limit <= 12_000 and 2 <= k <= 12):
        raise ValueError('divisor workload outside accepted bounds')
    if strategy not in ('baseline', 'fast'):
        raise ValueError('invalid strategy')
    method = first_divisors_reference if strategy == 'baseline' else first_divisors_fast
    solutions = []
    checked = 0
    for n in range(2, limit + 1):
        ds = method(n, k)
        if len(ds) < k:
            continue
        checked += 1
        if sum(d*d for d in ds) == n:
            solutions.append([n, ds])
    return {'type':'divisor_sum','limit':limit,'k':k,'solutions':solutions,
            'count':len(solutions),'checked':checked,'strategy':strategy}


class SkillOrchestrator:
    def solve(self, problem: dict[str, Any], strategy: str='fast') -> dict:
        """'success' means completed, not proof of a conjecture."""
        if not isinstance(problem, dict):
            raise TypeError('problem must be a dictionary')
        kind = problem.get('type')
        if kind == 'twin_prime_midpoints':
            output = twin_midpoints(int(problem['limit']), strategy,
                                    tuple(problem.get('wheel', [5, 7, 11])))
        elif kind == 'divisor_sum':
            output = divisor_sum(int(problem['limit']), int(problem['k']), strategy)
        else:
            raise ValueError(f'unsupported problem type: {kind!r}')
        output['success'] = True
        output['evidence'] = 'FINITE_VERIFIED'
        return output


def canonical(result: dict) -> tuple:
    """Output fields used to compare strategies without timing or tuning leakage."""
    kind = result['type']
    if kind == 'twin_prime_midpoints':
        return kind, result['limit'], tuple(map(tuple, result['pairs']))
    if kind == 'divisor_sum':
        return kind, result['limit'], result['k'], tuple((n, tuple(ds)) for n, ds in result['solutions']), result['checked']
    raise ValueError('unknown workload')
