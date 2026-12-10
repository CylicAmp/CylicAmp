# CLASS: AUDIT
"""
Audit of the pasted "HARVEST 051 -- Verified RH, Dirichlet GRH and the next research frontier" (owner's message, 2026-12-10, written by another tool that cites three
web pages; kept as given in records/pasted_harvest051_rh_grh_as_given_2026_12_10.md). The inline symbols of the paste were dropped in the copy ("for nonzero
residues , with ."); where a dropped symbol matters it is fixed below by the paste's own identities, not by a guess.

Earlier records of the same events: pasted_nature_rh_two_proofs_audit_2026_11_30.py (eight web agents, 2026-11-30) and jacobian_3d_hadamard_668_check_2026_11_21.py
item 8. The source claims of this paste (dates, line counts, the compact edition, the six kernel checks, the 9 Dec guide) are checked against the three cited pages
in records/harvest051_source_check_2026_12_10.md; the numbers taken from there are asserted at the end of this file.

THE MATHEMATICS (sections 3 to 5 of the paste):

  Section 3, D(x) = int_5^x dt / log t - (pi(x) - 3) = (li(x) - pi(x)) + (3 - li(5)), li(5) = 3.6345883100...  RIGHT: under RH, |pi(x) - li(x)| < sqrt(x) log x / (8 pi)
    for x >= 2657 (Schoenfeld 1976), so |D(x)| < sqrt(x) log x / (8 pi) + 0.6346 there, and |D(x)| = O(sqrt(x) log x) (von Koch 1901). Checked at both ends of every
    prime gap for 2657 <= x <= 1,000,000 (a finite check of a consequence, not a proof). The Schoenfeld check on pi - li itself is already in
    pasted_farm024_structural_summary_audit_2026_12_09.py.
  Section 3, sum_{d <= x} mu(d) log(floor(x/d)!) = psi(x) exactly, and |psi(x) - x| = O(sqrt(x) log^2 x) under RH. RIGHT. Already in
    pasted_three_residuals_psi_floor_audit_2026_12_09.py (identity exact for x <= 300, sharper RH bound of arXiv 2312.05628 checked to 3,000,000); re-checked
    exactly here for x <= 120 only so this file stands alone.
  Section 4, f_r(x) = pi(x; 37, r) - (pi(x) - 1) / 36 for r = 1..36, x >= 37.  RIGHT:
    * sum_{r=1}^{36} f_r = 0 exactly (pi(x) - 1 counts the primes other than 37).
    * K_37 has C(37, 2) = 666 edges; for ANY split of the 666 edges into six layers with E_j(f) = sum over layer j of (f_a - f_b)^2,
      sum_j E_j(f) = sum over all edges (f_a - f_b)^2 = 37 sum_r f_r^2 - (sum_r f_r)^2.  The paste's identity sum_j E_j = 37 sum f_r^2 is right exactly when
      f_0 = 0 (with f_0 = c the total is 37 sum f^2 - c^2), so the dropped symbol after "with" is f_0 = 0 -- the only value that makes the paste's identity true.
      Checked exactly (Fractions) at x = 10^3, ..., 10^6 for two different six-layer splits: the layers play no part in the identity or in the bound.
    * GRH for the characters mod 37 gives pi(x; 37, r) = Li(x)/36 + O(sqrt(x) log x), hence f_r = O(sqrt(x) log x) and sum_j E_j = 37 * 36 * O(x log^2 x) = O(x log^2 x).
      Measured: max_r |f_r(x)| / (sqrt(x) log x) = 0.0075, 0.0055, 0.0034, 0.0024, 0.0016 at x = 10^3 .. 10^7.
  Section 5. RIGHT as algebra:
    * if the centered symbol vectors W_r have Gram matrix G_c = 32 (I - 11^T / 37), then ||sum f_r W_r||^2 = f^T G_c f = 32 (sum f^2 - (sum f)^2 / 37) = 32 sum f^2
      when sum f = 0 (checked exactly; realised by W_r = sqrt(32) (e_r - 1/37)).
    * P_chi(x) = sum_{p <= x, p != 37} chi(p) = sum_r chi(r) f_r for chi != chi_0, and the 36 characters mod 37 (35 nonprincipal) give
      sum_{r=1}^{36} f_r^2 = (1/36) sum_{chi != chi_0} |P_chi(x)|^2  (Parseval on (Z/37)*, order 36; checked at x = 10^3 .. 10^7 with the characters built from the
      primitive root 2), so ||sum f_r W_r||^2 = (32/36) sum |P_chi|^2 = (8/9) sum |P_chi|^2.
    * The "37 x 37 symbol lattice" and G_c = 32 (I - 11^T/37) come from HARVEST 050, which is not in the repository: that one input of the bridge is not checked.
  Next target "the Eisenstein lattice connecting 13 and 37": 13 = N(4 + omega) = 4^2 - 4*1 + 1^2 and 37 = N(7 + 3 omega) = 7^2 - 7*3 + 3^2; both leave 1 after
    dividing by 3, so both SPLIT in Z[omega]; the INERT primes of Z[omega] are 3k + 2: 2, 5, 11, 17, 23, 29, ... (3 ramifies). Neither 13 nor 37 is inert.
    The shortened proof's fields (Rubinstein's outline, section 2 and (6.9)): K = Q(sqrt(-d)) with d a prime = 9239 (mod 18480), 18480 = 2^4 * 3 * 5 * 7 * 11,
    phi(18480) = 3840, and every prime dividing q (2 and 3 always do) must split in K. In Q(sqrt(-3)) 2 is inert and 3 ramifies, so the Eisenstein field is NOT one
    of the proof's fields. First admissible d: 9239, 46199, 64679, 138599, 230999; in Q(sqrt(-9239)) the primes 2, 3, 5, 7, 11, 13, 17, 37 split and 19, 23, 29, 31
    are inert.

THE SOURCE CLAIMS (sections 1, 2 and 6; records/harvest051_source_check_2026_12_10.md, six web agents plus the two Waterloo PDFs read in full):
  RIGHT: every date of the timeline (20 Nov release, 21 Nov Lean FRO / Mathlib certification, 25 Nov shortened formalization by L. Sernau, github.com/lsernau/grh-lean,
    26 Nov compact edition passes on two machines, 9 Dec revision of Rubinstein's guide); 17,374,215 lines (17.37M); compact edition about 76,000 lines (76,149 code
    lines of 112,827); 175,187 modules; three standard axioms; exact match with Mathlib's statement; all modules compile; independent kernels; Robin and Lagarias
    derived; all six kernels on the compact edition; scope Dirichlet L-functions only; the one-sided inert-prime reduction (outline Steps 1-4); imaginary quadratic
    fields, inert primes, zero-density, weighted prime-power sums and theta lifts are all in the Waterloo material.
  WRONG:
    1. "approximately 229x smaller": on no page; it divides the original's ALL lines by the compact's CODE lines (17,374,215 / 76,000 = 228.6). Like with like it is
       154x (all lines, 17,374,215 / 112,827) or 204x (code lines, 15,531,759 / 76,149).
    2. Robin's inequality listed as a seed of "the Waterloo exposition": it is on neither the Waterloo page nor its two PDFs (no occurrence in 18,670 text lines);
       it is on the MIT page, as a derived consequence (robin_inequality).

FALSIFICATION: any assertion failing.
"""
import itertools
import math
from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy
from scipy.special import expi

# ---------------------------------------------------------------- sieve
N = 10 ** 7
sieve = np.ones(N + 1, dtype=bool)
sieve[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = False
PRIMES = np.nonzero(sieve)[0]
assert len(PRIMES) == 664579

# ---------------------------------------------------------------- section 3: D(x)
with mp.workdps(30):
    LI5 = mp.li(5)
    assert abs(LI5 - mp.mpf("3.63458831003265")) < 1e-13
    assert abs((mp.li(10 ** 4) - mp.li(5) - (1229 - 3)) - ((mp.li(10 ** 4) - 1229) + (3 - mp.li(5)))) < 1e-20
li5 = float(LI5)
assert 0.6345 < li5 - 3 < 0.6346
ps = PRIMES[(PRIMES >= 2657) & (PRIMES <= 10 ** 6 + 100)]
pi_at = np.searchsorted(PRIMES, ps, side="right")                  # pi(p) at each prime p
li = lambda x: expi(np.log(x))                                     # li(x) = Ei(log x)
D_left = li(ps[:-1].astype(float)) - li5 - (pi_at[:-1] - 3)        # D(p), just after the jump
D_right = li(ps[1:].astype(float)) - li5 - (pi_at[:-1] - 3)        # D(p'^-), just before the next prime
x0 = ps[:-1].astype(float)
bound = np.sqrt(x0) * np.log(x0) / (8 * math.pi) + (li5 - 3)
assert np.all(np.maximum(np.abs(D_left), np.abs(D_right)) < bound)
assert abs(li(np.array([1000.0]))[0] - float(mp.li(1000))) < 1e-9

# psi(x) = sum mu(d) log floor(x/d)! exactly, as prod floor(x/d)!^mu(d) = lcm(1..x)
for x in range(1, 121):
    num = den = 1
    for d in range(1, x + 1):
        mu = sympy.mobius(d)
        if mu == 1:
            num *= math.factorial(x // d)
        elif mu == -1:
            den *= math.factorial(x // d)
    assert Fraction(num, den) == math.lcm(*range(1, x + 1))

# ---------------------------------------------------------------- section 4: f_r and the 666 edges
assert math.comb(37, 2) == 666 == 6 * 111 == 18 * 37
EDGES = list(itertools.combinations(range(37), 2))
assert len(EDGES) == 666
split_by_index = [[e for k, e in enumerate(EDGES) if k % 6 == j] for j in range(6)]
diff_class = lambda e: min((e[1] - e[0]) % 37, (e[0] - e[1]) % 37)  # 1..18
split_by_difference = [[e for e in EDGES if (diff_class(e) - 1) % 6 == j] for j in range(6)]
for split in (split_by_index, split_by_difference):
    assert sorted(e for layer in split for e in layer) == EDGES and [len(l) for l in split] == [111] * 6


def counts(X):
    c = np.zeros(37, dtype=np.int64)
    np.add.at(c, PRIMES[PRIMES <= X] % 37, 1)
    return [int(v) for v in c]


def f_of(X, f0=Fraction(0)):
    c = counts(X)
    pi = sum(c)
    assert c[0] == 1                                               # 37 is the only prime in the class 0
    return [f0] + [Fraction(c[r]) - Fraction(pi - 1, 36) for r in range(1, 37)]


RATIOS = {}
for X in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
    f = f_of(X)
    assert sum(f[1:]) == 0
    S2 = sum(v * v for v in f)
    for split in (split_by_index, split_by_difference):
        E = [sum((f[a] - f[b]) ** 2 for a, b in layer) for layer in split]
        assert sum(E) == 37 * S2                                   # the paste's identity, exact
    g = list(f)
    g[0] = Fraction(5)                                             # with f_0 = 5 the identity fails by f_0^2
    Eg = sum((g[a] - g[b]) ** 2 for a, b in EDGES)
    assert Eg == 37 * sum(v * v for v in g) - 25 != 37 * sum(v * v for v in g)
    RATIOS[X] = max(abs(float(v)) for v in f) / (math.sqrt(X) * math.log(X))
for X in (10 ** 7,):
    f = f_of(X)
    RATIOS[X] = max(abs(float(v)) for v in f) / (math.sqrt(X) * math.log(X))
assert [round(RATIOS[10 ** k], 4) for k in range(3, 8)] == [0.0075, 0.0055, 0.0034, 0.0024, 0.0016]

# ---------------------------------------------------------------- section 5: Gram matrix and characters
assert 37 - 1 == 36 and 36 - 1 == 35 and Fraction(32, 36) == Fraction(8, 9)
assert sympy.n_order(2, 37) == 36
DLOG = {pow(2, j, 37): j for j in range(36)}
JJ = np.array([DLOG[r] for r in range(1, 37)])
CHI = np.exp(2j * np.pi * np.outer(np.arange(36), JJ) / 36)        # row k = the character chi_k, chi_0 principal
assert np.allclose(CHI @ CHI.conj().T, 36 * np.eye(36))            # orthogonality
for X in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7):
    f = f_of(X)
    c = np.array(counts(X)[1:], dtype=float)
    Pchi = CHI @ c                                                 # P_chi(x) = sum_{p <= x, p != 37} chi(p)
    fv = np.array([float(v) for v in f[1:]])
    assert np.allclose(Pchi[1:], CHI[1:] @ fv)                     # = sum_r chi(r) f_r for chi != chi_0
    S2 = sum(v * v for v in f)
    nonprincipal = float(np.sum(np.abs(Pchi[1:]) ** 2))
    assert abs(nonprincipal - 36 * float(S2)) < 1e-6 * max(1.0, nonprincipal)          # sum f^2 = (1/36) sum |P_chi|^2
    sc = sum(Fraction(v) for v in counts(X)[1:])
    assert 36 * S2 == 36 * sum(Fraction(v) ** 2 for v in counts(X)[1:]) - sc ** 2      # the same identity, in integers
    # centered Gram 32 (I - 11^T/37), realised by W_r = sqrt(32) (e_r - 1/37): f^T G_c f = 32 sum f^2 when sum f = 0
    quad = 32 * (S2 - sum(f) ** 2 / 37)
    assert sum(f) == 0 and quad == 32 * S2
    W = math.sqrt(32) * (np.eye(37) - np.ones((37, 37)) / 37)
    v = W.T @ np.array([float(t) for t in f])
    assert abs(float(v @ v) - 32 * float(S2)) < 1e-6 * float(32 * S2)
    assert abs(float(v @ v) - 8 / 9 * nonprincipal) < 1e-6 * float(v @ v)               # ||sum f W||^2 = (8/9) sum |P_chi|^2
assert np.allclose(W @ W.T, 32 * (np.eye(37) - np.ones((37, 37)) / 37))

# ---------------------------------------------------------------- next target: 13 and 37 in Z[omega]
norm = lambda a, b: a * a - a * b + b * b
assert norm(4, 1) == 13 and norm(7, 3) == 37 and 13 % 3 == 1 and 37 % 3 == 1         # both split
assert [p for p in sympy.primerange(2, 30) if p % 3 == 2] == [2, 5, 11, 17, 23, 29]  # inert
assert not any(norm(a, b) == p for p in (2, 5, 11) for a in range(-12, 13) for b in range(-12, 13))   # an inert prime is no norm

# ---------------------------------------------------------------- the source numbers (records/harvest051_source_check_2026_12_10.md)
ALL_ORIG, CODE_ORIG, ALL_COMPACT, CODE_COMPACT = 17374215, 15531759, 112827, 76149
assert round(ALL_ORIG / 1e6, 2) == 17.37 and ALL_ORIG - CODE_ORIG == 1842456
assert round(ALL_ORIG / 76000, 1) == 228.6 and round(ALL_ORIG / 76000) == 229            # the paste's 229: all lines over code lines
assert round(ALL_ORIG / ALL_COMPACT) == 154 and round(CODE_ORIG / CODE_COMPACT) == 204     # like with like
assert round(CODE_COMPACT, -3) == 76000

# ---------------------------------------------------------------- the shortened proof's fields Q(sqrt(-d)) (Rubinstein's outline, section 2 and (6.9))
Q = 2 ** 4 * 3 * 5 * 7 * 11
assert Q == 18480 == 1680 * 11 and sympy.totient(Q) == 3840 and Q // 2 - 1 == 9239
assert 9239 % 8 == 7 and all(9239 % p == p - 1 for p in (3, 5, 7, 11))


def splitting(p, d):                                               # p in K = Q(sqrt(-d)), d = 3 (mod 4), discriminant -d
    if d % p == 0:
        return "ramified"
    if p == 2:
        return "split" if (-d) % 8 == 1 else "inert"
    return "split" if sympy.jacobi_symbol((-d) % p, p) == 1 else "inert"


DS = [d for d in range(9239, 240000, Q) if sympy.isprime(d)]
assert DS[:5] == [9239, 46199, 64679, 138599, 230999]
assert all(splitting(p, d) == "split" for d in DS for p in (2, 3, 5, 7, 11))              # (6.9): the primes of q split
assert (splitting(2, 3), splitting(3, 3)) == ("inert", "ramified")                         # the Eisenstein field fails (6.9)
assert [p for p in sympy.primerange(2, 38) if splitting(p, 9239) == "inert"] == [19, 23, 29, 31]

print("D(x) inside sqrt(x) log x / (8 pi) + 0.6346 at every prime gap 2657..10^6; psi identity exact to 120; sum_j E_j = 37 sum f_r^2 exactly with f_0 = 0 (any six-layer split);")
print("sum f_r^2 = (1/36) sum over 35 nonprincipal |P_chi|^2; ||sum f W||^2 = 32 sum f^2 = (8/9) sum |P_chi|^2; 13 and 37 split in Z[omega]; Q(sqrt(-3)) is not one of the proof's fields; 229x is all lines over code lines (154x / 204x like with like)")
print("all assertions passed")
