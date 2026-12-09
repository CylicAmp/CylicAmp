"""tools/egor_verified_core.py: the rule table for P_m = 5 * 2^m + 1 (q | P_m exactly when m = m0 mod d), its windows, its exact minimum cover and the lifts.
Everything is checked against direct arithmetic on small ranges; the full 10^6 table is in math/theorems/pasted_master_research_egor_rh_prime_gaps_audit_2026_12_09.py."""
import importlib.util
import itertools
import math
import pathlib
import sys

import numpy as np
import pytest
import sympy

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("egor_verified_core", ROOT / "tools" / "egor_verified_core.py")
EV = importlib.util.module_from_spec(_spec)
sys.modules["egor_verified_core"] = EV
_spec.loader.exec_module(EV)

RULES = EV.build_rules(10 ** 4)
BY_Q = {q: (d, t, m0) for q, d, t, m0 in RULES}


def test_table_size_and_first_rules():
    assert len(RULES) == 707
    assert RULES[0] == (3, 2, 1, 0) and RULES[1] == (7, 3, 4, 2) and BY_Q[37] == (36, 22, 31)
    assert 5 not in BY_Q and 2 not in BY_Q
    assert all(sympy.isprime(q) for q in BY_Q)


def test_every_rule_validates():
    for r in RULES:
        EV.validate_rule(*r)


def test_a_wrong_rule_is_refused():
    q, d, t, m0 = BY_Q[37] and (37, 36, 22, 31)
    for bad in ((q, d, t, m0 + 1), (q, d * 2, t, m0), (q, d, t + 1, m0), (35, d, t, m0), (q, 18, t, m0)):
        with pytest.raises(AssertionError):
            EV.validate_rule(*bad)


def test_rule_means_divisibility_for_every_m():
    for q, d, t, m0 in RULES[:200]:
        for m in range(0, 2 * d + 5 if d < 150 else 400):
            assert ((5 * 2 ** m + 1) % q == 0) == (m % d == m0), (q, m)


def test_primes_without_a_rule_divide_no_P_m():
    no_rule = [q for q in sympy.primerange(3, 400) if q != 5 and q not in BY_Q]
    assert len(no_rule) > 20
    for q in no_rule:
        assert all((5 * pow(2, m, q) + 1) % q != 0 for m in range(q))


def test_discrete_log_against_brute_force():
    for q in (7, 11, 13, 37, 101, 443):
        d = EV.order_of_2(q, EV._spf_sieve(1000))
        assert d == sympy.n_order(2, q)
        for e in range(d):
            assert EV.discrete_log_2(pow(2, e, q), q, d) == e


def test_crt_pair_meets_exactly_when_residues_agree_mod_gcd():
    small = [r for r in RULES if r[1] <= 150]
    assert len(small) == 25
    for (q1, d1, _, a1), (q2, d2, _, a2) in itertools.combinations(small, 2):
        res = EV.crt_pair(a1, d1, a2, d2)
        lcm = d1 // math.gcd(d1, d2) * d2
        common = [m for m in range(lcm) if m % d1 == a1 and m % d2 == a2]
        if (a1 - a2) % math.gcd(d1, d2):
            assert res is None and common == []
        else:
            assert res == (common[0], lcm) and len(common) == 1


def test_window_counts_against_direct_test():
    lo, hi = 201, 1500
    cnt = EV.classify_window(RULES, lo, hi)
    for m in range(lo, hi + 1):
        direct = sum(1 for q, d, t, m0 in RULES if m % d == m0)
        assert cnt[m - lo] == direct
    s = EV.window_summary(cnt)
    assert s["classified"] + s["unclassified"] == s["exponents"] == hi - lo + 1


def test_q_equal_3_covers_every_even_exponent_and_only_those():
    lo, hi = 3, 400
    rules3 = [r for r in RULES if r[0] == 3]
    cnt = EV.classify_window(rules3, lo, hi)
    assert [lo + i for i in np.flatnonzero(cnt)] == list(range(4, 401, 2))


def _brute_min_cover(rules, lo, hi):
    cnt = EV.classify_window(rules, lo, hi)
    universe = {lo + int(i) for i in np.flatnonzero(cnt)}
    sets = []
    for q, d, t, m0 in rules:
        s = {m for m in range(lo, hi + 1) if m % d == m0}
        if s:
            sets.append(s)
    for size in range(1, len(sets) + 1):
        for combo in itertools.combinations(sets, size):
            if set().union(*combo) >= universe:
                return size
    return 0


@pytest.mark.parametrize("lo,hi,limit", [(3, 40, 120), (3, 70, 200), (10, 90, 150)])
def test_exact_cover_equals_brute_force(lo, hi, limit):
    rules = [r for r in RULES if r[0] < limit]
    got = EV.cover_summary(rules, lo, hi)
    assert got["optimum"] == _brute_min_cover(rules, lo, hi)
    assert got["greedy_cover"] >= got["optimum"] >= got["core"]


def test_lifts_of_37():
    assert EV.lift(37, 1) == (31, 36) and EV.lift(37, 2) == (787, 1332)
    for k in (2, 3, 4):
        m, order = EV.lift(37, k)
        assert (5 * 2 ** m + 1) % 37 ** k == 0 and (5 * 2 ** (m + order) + 1) % 37 ** k == 0
        assert order == sympy.n_order(2, 37 ** k)
    assert (5 * 2 ** 787 + 1) % 37 ** 3 != 0


def test_bridges_through_crt():
    r = {q: (d, m0) for q, d, t, m0 in EV.build_rules(12000) if q in (443, 787, 11783)}
    a = EV.crt_pair(r[443][1], r[443][0], r[11783][1], r[11783][0])
    assert a == (19428, 2603822)
    b = EV.crt_pair(a[0], a[1], r[787][1], r[787][0])
    assert b == (72926444, 1023302046)
    for m in (a[0], a[0] + a[1]):
        assert (5 * 2 ** m + 1) % (443 * 11783) == 0
    assert (5 * 2 ** b[0] + 1) % (443 * 11783 * 787) == 0
