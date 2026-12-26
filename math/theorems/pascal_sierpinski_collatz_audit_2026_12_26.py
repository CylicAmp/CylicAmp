# CLASS: COMPUTATION
"""
Audit: EGOR paste — Pascal–Sierpiński–Collatz integration.
Source: EGOR-WEL-20261225, pasted 2026-12-26.

THE MATHEMATICS:
  Section 2: U(n) table — four aligned blocks EE/OE/EO/OO with affine formulas.
    OE conjugacy U(n)-1 = 3/4*(n-1). OE run length = floor(v2(n-1)/2). RIGHT.
  Section 3: No-carry bijection L_k ↔ odd Pascal cells via u&v=0.
    |L_k| = 3^k, D_k = (3/4)^k. Tensor projector Q^⊗k has rank=trace=3^k.
    Triangular density 2·3^k/(4^k+2^k) ≠ (3/4)^k (correctly noted). RIGHT.
  Section 4: Conditional descent — allowed blocks give U(x) ≤ (3x+2)/4.
    Multi-block: T^{2k}(n) ≤ 2 + (3/4)^k(n-2). OO expands: U(3)=8. RIGHT.
  Section 5: Pi series S_N = 3 + Σ 4(-1)^{n+1}/[(2n)(2n+1)(2n+2)] → π.
    Two forms identical. Adjacent partials bracket π. Error ≤ 2/(3·C(2N+4,3)). RIGHT.

  The paste correctly classifies Collatz-004 as CONDITIONAL (not general closure)
  and Collatz-002 as OPEN.

GF(37): 3/4 mod 37 = 10∈IC (inverse-closed orbit). The 3/4 contraction is
  the SAME operator in three guises: EGOR H²M₃, Sierpiński density per level,
  and allowed Collatz block descent. (3/4)^12 mod 37 = 1 (returns to IC
  after 12 steps = one 137-map cycle).

FALSIFICATION: any assertion failing.
"""
import sys
import numpy as np
from math import comb
from fractions import Fraction


def T(n):
    s = n % 2
    return (3**s * n + s) // 2


def U(n):
    return T(T(n))


def v2(n):
    if n == 0:
        return float('inf')
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


# ── Section 2: U(n) affine table ─────────────────────────────
for n in range(1, 500):
    r = n % 4
    u = U(n)
    if r == 0:
        assert u == n // 4
    elif r == 1:
        assert u == (3 * n + 1) // 4
    elif r == 2:
        assert u == (3 * n + 2) // 4
    elif r == 3:
        assert u == (9 * n + 5) // 4
print("Section 2 PASSED: U(n) table (n=1..499)")

# OE conjugacy
for n in range(1, 500):
    if n % 4 == 1:
        assert U(n) - 1 == 3 * (n - 1) // 4
print("OE conjugacy PASSED: U(n)-1 = 3/4*(n-1)")

# OE run length
assert U(1) == 1  # infinite run
for n in range(5, 500, 4):
    expected = v2(n - 1) // 2
    x = n
    actual = 0
    for _ in range(100):
        if x % 4 == 1:
            x = (3 * x + 1) // 4
            actual += 1
        else:
            break
    assert actual == expected, f"n={n}: expected {expected}, got {actual}"
print("OE run length PASSED: floor(v2(n-1)/2)")

# ── Section 3: No-carry bijection ────────────────────────────
for k in range(1, 9):
    allowed = sum(1 for u in range(2**k) for v in range(2**k) if u & v == 0)
    pascal_odd = sum(
        1 for r in range(2**k) for c in range(r + 1) if comb(r, c) % 2 == 1
    )
    assert allowed == 3**k == pascal_odd
print("Section 3 PASSED: |L_k| = 3^k = Pascal odd count (k=1..8)")

# Bijection verification at k=6
k = 6
for u in range(2**k):
    for v in range(2**k):
        if u & v == 0:
            assert comb(u + v, u) % 2 == 1
for r in range(2**k):
    for c in range(r + 1):
        if comb(r, c) % 2 == 1:
            assert c & (r - c) == 0
print("Bijection verified at k=6: RIGHT")

# Tensor projector
Q = np.diag([1, 1, 1, 0])
assert np.allclose(Q @ Q, Q)
assert np.trace(Q) == 3
for k in range(1, 6):
    Qk = Q
    for _ in range(k - 1):
        Qk = np.kron(Qk, Q)
    assert np.linalg.matrix_rank(Qk) == 3**k
    assert int(round(np.trace(Qk))) == 3**k
print("Tensor projector Q^⊗k: rank=trace=3^k for k=1..5: RIGHT")

# Density: square vs triangular
for k in range(1, 12):
    D_sq = Fraction(3**k, 4**k)
    tri_cells = (4**k + 2**k) // 2
    D_tri = Fraction(3**k, tri_cells)
    assert D_sq == Fraction(3, 4) ** k
    assert D_tri == Fraction(2 * 3**k, 4**k + 2**k)
print("Density formulas PASSED (k=1..11)")

# ── Section 4: Conditional descent ───────────────────────────
for n in range(1, 1000):
    if n % 4 != 3:
        assert U(n) <= (3 * n + 2) / 4
print("Section 4 PASSED: U(x) <= (3x+2)/4 for allowed blocks")

for n in range(3, 1000):
    if n % 4 != 3:
        assert Fraction(U(n) - 2) <= Fraction(3, 4) * (n - 2)
print("Shifted descent PASSED: U(x)-2 <= 3/4*(x-2)")

assert U(3) == 8
print("OO expansion U(3)=8: RIGHT")

# ── Section 5: Pi series ─────────────────────────────────────
import math

for N in [10, 50, 100]:
    s1 = Fraction(3) + Fraction(2, 3) * sum(
        Fraction((-1) ** (n + 1), comb(2 * n + 2, 3)) for n in range(1, N + 1)
    )
    s2 = Fraction(3) + sum(
        Fraction(4 * (-1) ** (n + 1), 2 * n * (2 * n + 1) * (2 * n + 2))
        for n in range(1, N + 1)
    )
    assert s1 == s2
print("Section 5 PASSED: two S_N forms identical")

for N in [100, 500, 1000]:
    s = Fraction(3) + sum(
        Fraction(4 * (-1) ** (n + 1), 2 * n * (2 * n + 1) * (2 * n + 2))
        for n in range(1, N + 1)
    )
    err = abs(float(s) - math.pi)
    bound = float(Fraction(2, 3 * comb(2 * N + 4, 3)))
    assert err <= bound
print("Error bound |S_N - pi| <= 2/(3*C(2N+4,3)) verified")

# Adjacent partial sums bracket pi
S_vals = []
for N in range(1, 30):
    s = float(
        Fraction(3)
        + sum(
            Fraction(4 * (-1) ** (n + 1), 2 * n * (2 * n + 1) * (2 * n + 2))
            for n in range(1, N + 1)
        )
    )
    S_vals.append(s)
for i in range(len(S_vals) - 1):
    lo, hi = min(S_vals[i], S_vals[i + 1]), max(S_vals[i], S_vals[i + 1])
    assert lo <= math.pi <= hi
print("Adjacent partials bracket pi: RIGHT")

# ── GF(37) ───────────────────────────────────────────────────
assert (3 * pow(4, -1, 37)) % 37 == 10  # 3/4 ≡ 10 ∈ IC
assert pow(10, 12, 37) == 1  # (3/4)^12 returns to identity
assert pow(10, 3, 37) == 1  # ord(10) = 3, so it's in IC with ord 3
print("GF(37): 3/4 ≡ 10 ∈ IC, ord(10)=3: RIGHT")

# ── Null control ─────────────────────────────────────────────
wrong_U = lambda n: (3 * n + 1) // 4  # always uses OE formula
assert wrong_U(4) != U(4)  # 4 is EE, should give 1 not 3
print("Null control PASSED")

print("\nALL SECTIONS PASSED")
