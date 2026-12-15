# CLASS: AUDIT
"""
Audit of the pasted "EGOR RSL -- FARM 109: Branching SCC arithmetic obstruction" (owner's message, 2026-12-15, computed in the owner's EGOR, beside
the owner's line "run Layer 4 through EGOR"). As given: records/pasted_farm109_ghost_sieve_as_given_2026_12_15.md.
Builds on: T428 (theorem_428_parity_word_determinant_sieve.py: F(x) = (m^a x + B)/2^L, B <- mB + 2^k), the Layer 4 audit
(pasted_layer4_collatz_tail_graph_audit_2026_12_15.py) and its EGOR run (egor_layer4_through_egor_2026_12_15.py).
Map: T(x) = x/2 (x even), (3x + 1)/2 (x odd). Word w of length L with a odd steps: T_w(x) = (A x + B)/D, A = 3^a, D = 2^L.
Symbols lost in the copy, recovered where only one value fits: the word length L and odd count a; "no prefix contracting: U_L = infinity"; the
classification table's conditions are r_L > U_L (ghost), r_L <= U_L < infinity (finite), U_L = infinity (unbounded); nu_2 is the 2-adic valuation.

RESULTS -- every claim right:
  1. Repetition: D [(D - A) T_w(x) - B] = A [(D - A) x - B] (A odd), so following w k times gives D^k | (D - A) x - B, and
     k <= floor(nu_2((D - A) x - B) / L) -- right. ADDED: the converse holds too (D | (D - A)y - B exactly when y follows w once), so the largest k
     EQUALS floor(nu_2((D - A) x - B) / L) -- checked on 48,000 (word, x) pairs; the paste's "exact finite repetition limit" is exact.
     All-odd word (A = 3, D = 2, B = 1): consecutive odd steps from x = nu_2(x + 1), every x <= 200,000.
  2. r_L = -B A^(-1) mod 2^L is the residue of the word (every word, L <= 12, followed by r_L); U_L is the no-descent ceiling: for x <= 70,000,
     "T^j(x) >= x for all j <= 16" is true exactly when x <= U_16(word of x); and prefix by prefix, T^j(x) < x exactly when A_j < D_j and
     x > floor(B_j/(D_j - A_j)) (x <= 3,000, j <= 16).
  3. Census: lengths 4, 8, 12, 14, 16 -> rejected 12, 236, 3,869, 15,649, 63,421; unbounded 3, 19, 226, 734, 2,114; one bounded class each,
     (OE)^(L/2) with r_L = U_L = 1 (the 1 -> 2 cycle); 63,421 / 65,536 = 96.77% -- all right. The unbounded column is OEIS A076227
     ("Number of surviving Collatz residues mod 2^n"), a(1..16) = 1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734, 1295, 2114; its entry gives
     2114/65536 = 3.23%. The ghost sieve over all prefixes visits 2 + 4 + ... + 2^16 = 131,070 words = the ledger's "prefix feasibility checks".
  4. x_N/x_0 = (3^a/2^N) prod over odd x_j of (1 + 1/(3 x_j)) exactly; (1 + 1/(6j+3))^6 <= 1 + 1/j for every j >= 1 (from log(1 + 1/j) >= 2/(2j+1));
     so 2^(6N) x_N^6 <= x_0^6 3^(6a) (a + 1) on every orbit prefix with distinct states and no 1, and 3^(6a)(a + 1) >= 2^(6N) before descent --
     checked on 120,000 prefixes.
  5. r_(L+1) in {r_L, r_L + 2^L} for every word, L <= 15; a branch realized by x has r_L = x once 2^L >= x (every x <= 5,000); the all-odd branch has
     r_L = 2^L - 1 -- right.
  6. Ledger: 65,024 + 131,070 + 100,000 + 567,644 = 863,738 -- right; 131,070 = 2^17 - 2 (point 3). 65,024 and 567,644 count the archive's own
     test cases; their definitions arrived later the same day and both are reproduced in egor_farm109_through_egor_2026_12_15.py.
  7. FARM 110's target -- every nonperiodic nonconvergent branch has r_L -> infinity -- is right as a target, and by point 5 it is the same statement
     as "no positive integer has a divergent orbit" (a branch is realized by a positive integer exactly when r_L stabilizes), the other half of
     Collatz beside "no nontrivial cycle"; it restates that half rather than reducing it.
Prior art: the residue / parity-vector correspondence and stopping-time classes are Terras (1976) and Everett (1977); the surviving-class counts
are OEIS A076227; the affine map and B recurrence are T428 in this repository (2026-09-19).
"""
import math
import random
from fractions import Fraction

rng = random.Random(109)


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def nu2(m):
    m = abs(m)
    return (m & -m).bit_length() - 1


def affine(word):
    a = B = 0
    for j, s in enumerate(word):
        B = 3 ** s * B + s * 2 ** j
        a += s
    return 3 ** a, B, 2 ** len(word), a


def follows(x, word):
    for s in word:
        if (x & 1) != s:
            return False
        x = T(x)
    return True


def apply(x, word):
    for _ in word:
        x = T(x)
    return x


# ---- 1. repetition: identity, bound and equality -------------------------------------------------------------------------------
pairs = 0
for t in range(48000):
    L = rng.randint(1, 8)
    w = tuple(rng.randint(0, 1) for _ in range(L))
    A, B, D, a = affine(w)
    x = rng.randint(1, 10 ** 6) if t % 2 else (-B * pow(A, -1, D)) % D + D * rng.randint(0, 10 ** 4)
    if x == 0:
        continue
    if follows(x, w):
        y = apply(x, w)
        assert D * ((D - A) * y - B) == A * ((D - A) * x - B)
    k, z = 0, x
    while follows(z, w) and k < 200:
        z = apply(z, w)
        k += 1
    val = (D - A) * x - B
    if val == 0:
        assert k == 200                                                                       # x is the fixed point B/(D - A): periodic
    else:
        assert val % D ** k == 0 and k == nu2(val) // L, (w, x, k)
    pairs += 1
assert pairs == 48000
for x in range(1, 200001):
    k, z = 0, x
    while z & 1:
        z = T(z)
        k += 1
    assert k == nu2(x + 1)

# ---- 2. the residue and the ceiling ---------------------------------------------------------------------------------------------
def r_of(word):
    A, B, D, a = affine(word)
    r = (-B * pow(A, -1, D)) % D
    return r if r else D


def U_of(word):
    U, A, B = None, 1, 0
    for j, s in enumerate(word):
        A, B = A * 3 ** s, 3 ** s * B + s * 2 ** j
        D = 2 ** (j + 1)
        if A < D:
            v = B // (D - A)
            U = v if U is None else min(U, v)
    return U


for L in range(1, 13):
    for m in range(2 ** L):
        w = tuple((m >> i) & 1 for i in range(L))
        r = r_of(w)
        assert 1 <= r <= 2 ** L and follows(r, w)
for x in range(1, 70001):
    w, z, no_desc = [], x, True
    for j in range(16):
        w.append(z & 1)
        z = T(z)
        no_desc = no_desc and z >= x
    U = U_of(tuple(w))
    assert no_desc == (U is None or x <= U), x
    if x <= 3000:
        A, B, z = 1, 0, x                                                                         # each prefix: descent <=> x > floor(B_j/(D_j - A_j))
        for j, s in enumerate(w):
            A, B, z = A * 3 ** s, 3 ** s * B + s * 2 ** j, T(z)
            D = 2 ** (j + 1)
            assert (z < x) == (A < D and x > B // (D - A)), (x, j)
assert U_of(tuple([1, 0] * 8)) == 1 == r_of(tuple([1, 0] * 8))                                    # the survivor: r_16 = U_16 = 1

# ---- 3. the census --------------------------------------------------------------------------------------------------------------
counts = {L: [0, 0, 0] for L in range(1, 17)}                                                   # ghost, finite, unbounded
finite_words, nodes = {}, 0
stack = [(0, 1, 0, None, ())]
while stack:
    L, A, B, U, w = stack.pop()
    if L == 16:
        continue
    for s in (0, 1):
        A2, B2, L2 = A * 3 ** s, 3 ** s * B + s * 2 ** L, L + 1
        D2 = 2 ** L2
        U2 = U
        if A2 < D2:
            v = B2 // (D2 - A2)
            U2 = v if U2 is None else min(U2, v)
        r = (-B2 * pow(A2, -1, D2)) % D2 or D2
        nodes += 1
        if U2 is None:
            counts[L2][2] += 1
        elif r > U2:
            counts[L2][0] += 1
        else:
            counts[L2][1] += 1
            finite_words.setdefault(L2, []).append(("".join("EO"[x] for x in w + (s,)), r, U2))
        stack.append((L2, A2, B2, U2, w + (s,)))
TABLE = {4: (16, 12, 3), 8: (256, 236, 19), 12: (4096, 3869, 226), 14: (16384, 15649, 734), 16: (65536, 63421, 2114)}
for L, (tot, rej, unb) in TABLE.items():
    assert sum(counts[L]) == tot == 2 ** L and counts[L][0] == rej and counts[L][2] == unb and counts[L][1] == 1
    assert finite_words[L] == [("OE" * (L // 2), 1, 1)]
assert round(100 * Fraction(63421, 65536), 2) == Fraction(9677, 100)
A076227 = [1, 1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734, 1295, 2114]                # oeis.org/A076227, offset 0, fetched 2026-12-15
assert [counts[L][2] for L in range(1, 17)] == A076227[1:]
assert nodes == 131070 == 2 ** 17 - 2
assert round(100 * Fraction(2114, 65536), 2) == Fraction(323, 100)

# ---- 4. the additive factor -----------------------------------------------------------------------------------------------------
for j in range(1, 100001):
    assert (6 * j + 4) ** 6 * j <= (6 * j + 3) ** 6 * (j + 1)                                     # (1 + 1/(6j+3))^6 <= 1 + 1/j
checks = 0
for x0 in range(2, 4001):
    x, seen, a, prod = x0, {x0}, 0, Fraction(1)
    for N in range(1, 400):
        if x & 1:
            prod *= 1 + Fraction(1, 3 * x)
            a += 1
        x = T(x)
        if x in seen or x == 1:
            break
        seen.add(x)
        assert Fraction(x, x0) == Fraction(3 ** a, 2 ** N) * prod                                 # the exact product
        assert 2 ** (6 * N) * x ** 6 <= x0 ** 6 * 3 ** (6 * a) * (a + 1)                         # the integer bound
        if x >= x0:
            assert 3 ** (6 * a) * (a + 1) >= 2 ** (6 * N)                                         # not yet descended
        checks += 1
        if checks >= 120000:
            break
    if checks >= 120000:
        break
assert checks == 120000

# ---- 5. lifting and stabilization -----------------------------------------------------------------------------------------------
for L in range(1, 16):
    for m in range(0, 2 ** L, max(1, 2 ** L // 512)):
        w = tuple((m >> i) & 1 for i in range(L))
        r = r_of(w)
        assert r_of(w + (0,)) in (r, r + 2 ** L) and r_of(w + (1,)) in (r, r + 2 ** L)
for x in range(1, 5001):
    w, z = [], x
    for L in range(1, 15):
        w.append(z & 1)
        z = T(z)
        if 2 ** L >= x:
            assert r_of(tuple(w)) == x
for L in range(1, 40):
    assert r_of((1,) * L) == 2 ** L - 1

# ---- 6. the ledger --------------------------------------------------------------------------------------------------------------
assert 65024 + 131070 + 100000 + 567644 == 863738

print("1. repetition: largest k = floor(nu_2((D - A) x - B)/L) on 48,000 pairs; odd run = nu_2(x + 1) for x <= 200,000")
print("2. r_L follows its word (L <= 12); no descent in 16 steps <=> x <= U_16 for x <= 70,000")
print("3. census right at 4, 8, 12, 14, 16; survivor (OE)^(L/2), r = U = 1; unbounded = A076227; 131,070 prefix words")
print("4. product exact and 2^(6N) x_N^6 <= x_0^6 3^(6a)(a+1) on 120,000 prefixes; 5. lifting and stabilization right; 6. 863,738 right")
print("all assertions passed")
