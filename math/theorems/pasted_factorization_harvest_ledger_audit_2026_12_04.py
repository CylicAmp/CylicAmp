# CLASS: AUDIT
"""
Pasted "LEDGER CLASSIFICATION: ALGEBRAIC COMPLEXITY & FACTORIZATION HARVEST" (2026-12-04). Every line re-run.

1. "H(n) = binom(n, 2)^2 for all n >= 2, the 2x2 determinantal ideal of rank-1 matrices" -- RIGHT as the number of 2 x 2
   minors of an n x n matrix: they are linearly independent quadrics (rank of their coefficient matrix checked for
   n = 2..5), so they are the minimal generators of I_2, and dim (I_2)_2 = binom(n^2 + 1, 2) - binom(n + 1, 2)^2 =
   binom(n, 2)^2 (the degree-2 part of the Segre ring P^(n-1) x P^(n-1) has binom(n + 1, 2)^2 monomials). For an m x n
   matrix the count is binom(m, 2) binom(n, 2). Classical (determinantal ideals; the Segre embedding).
2. "N = pq: Q(N) = (p - 1)(q - 1)/4 square classes, each with 4 square roots, W(N) = 4 Q(N) = phi(N), 4 split witnesses per
   class via gcd(x - y, N)" -- RIGHT when p and q are DISTINCT odd primes (checked for all 15 <= N = pq < 2000): of the
   C(4, 2) = 6 pairs of roots of one class, the 2 pairs {x, -x} give gcd(2x, N) = 1 and the other 4 give p (two pairs) or
   q (two pairs). Classical: two square roots with x != +-y factor N (Rabin 1979; the congruence-of-squares method).
   WRONG for p = q, which the line does not exclude: N = p^2 has p(p - 1)/2 square classes of units with 2 roots each and
   no split pair -- N = 9: 3 classes, not (2)(2)/4 = 1; N = 25: 10, not 4.
3. "6 test moduli: 104 square classes, 416 witnesses" -- 416 = 4 x 104, consistent with W = 4Q. Which six moduli, and the
   142,922 transfer checks over 46 invariants, are missing (the moduli list and the script); with distinct primes the
   six moduli would have phi values adding to 416.
PRIOR WORK IN THIS REPO: factoring by order and gcd in the November 17 handoff, section 14 (2701 = 37 x 73 from
gcd(2701, 2^18 - 1) = 73; 217 = 7 x 31), records/HANDOFF_UNIFIED_2026_12_02.md; the Paley-graph square classes mod p in
split_regime_spectrum_supplied_audit_2026_10_03.py. The square-class count by pq is new here.

FALSIFICATION: any assertion failing.
"""
from itertools import combinations
from math import comb, gcd

import sympy as sp
from sympy import primerange, totient

# 1
for n in range(2, 6):
    X = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"x{i}{j}"))
    minors = [X[i, j] * X[k, l] - X[i, l] * X[k, j] for i, k in combinations(range(n), 2) for j, l in combinations(range(n), 2)]
    mons = sorted({m for f in minors for m in sp.Poly(f, *X).monoms()})
    M = sp.Matrix([[sp.Poly(f, *X).coeff_monomial(m) for m in mons] for f in minors])
    assert len(minors) == comb(n, 2) ** 2 == M.rank()
    assert comb(n * n + 1, 2) - comb(n + 1, 2) ** 2 == comb(n, 2) ** 2

# 2
odd = list(primerange(3, 200))
for p, q in combinations(odd, 2):
    N = p * q
    if N >= 2000:
        continue
    roots = {}
    for x in range(1, N):
        if gcd(x, N) == 1:
            roots.setdefault(x * x % N, []).append(x)
    assert len(roots) == (p - 1) * (q - 1) // 4 and all(len(r) == 4 for r in roots.values())
    splits = 0
    for r in roots.values():
        g = [gcd(abs(a - b), N) for a, b in combinations(r, 2)]
        assert sorted(g) == sorted([1, 1, p, p, q, q])
        splits += sum(1 for v in g if v not in (1, N))
    assert splits == 4 * len(roots) == totient(N)
for p in (3, 5, 7):
    N = p * p
    cls = {x * x % N for x in range(1, N) if gcd(x, N) == 1}
    assert len(cls) == p * (p - 1) // 2 != (p - 1) ** 2 // 4
assert [len({x * x % N for x in range(1, N) if gcd(x, N) == 1}) for N in (9, 25)] == [3, 10]

# 3
assert 4 * 104 == 416

if __name__ == "__main__":
    print("binom(n,2)^2 minors right; Q = (p-1)(q-1)/4, 4 roots, 4 split pairs, W = phi(N) right for p != q; p = q fails")
