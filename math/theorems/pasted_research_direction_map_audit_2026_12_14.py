# CLASS: AUDIT
"""
"Your research direction" map (image from another tool, sent by the owner 2026-12-14; kept in
records/pasted_research_direction_map_as_given_2026_12_14.md). Top: "Organizing Field -- Proposed underlying structure"; middle:
Modular cycles, Prime patterns, Mirror symmetry, Spectral structure; bottom: "Zeta and L-functions -- Target: Riemann Hypothesis";
"Dashed connections represent proposed relationships requiring proof."

The top box is read as F_37, the repository's own field (CLAUDE.md; weil_conjectures_over_f37.py). Each of the 9 dashed lines is
checked: PROVED (a theorem, with its source, re-checked here) or OPEN (what the proof still needs).

FIELD -> MIDDLE (all four PROVED over F_37)
  F1 field -> modular cycles: x -> 26x on F_37* has 12 orbits of 3 (26 has order 3); orbits = cosets of {1, 10, 26}, quotient Z/12
     (T118, theorem_118_coset_structure_gf37.py).
  F2 field -> prime patterns: primes spread evenly over the 36 classes by 37 (Dirichlet 1837; de la Vallee Poussin 1896), so 1/12
     per orbit. Below 10^6: 78,497 primes other than 37, orbits hold 6,493 to 6,584 against 78,497 / 12 = 6,541.4 (largest gap 0.74%).
  F3 field -> mirror: n -> -n sends orbits to orbits; no orbit is its own mirror (-1 = 36 is not in {1, 10, 26}); 6 mirror pairs
     (orbit_negation_duality_gf37.py).
  F4 field -> spectral: the 36 characters of F_37* (from the primitive root 2) are orthogonal, and Parseval
     sum_chi |sum a_n chi(n)|^2 = 36 sum |a_n|^2 is exact (checked on integer vectors).
  and straight down: over F_37 the Riemann Hypothesis is a theorem (Weil 1948 for curves; Deligne 1974). For every one of the 1,332
     elliptic curves y^2 = x^3 + ax + b over F_37: |#E - 38| <= 2 sqrt(37) = 12.17; the bound 12 is reached.
     weil_conjectures_over_f37.py has the general statement.

MIDDLE -> BOTTOM
  B1 modular cycles -> L-functions: PROVED identity. The 12 characters with chi(26) = 1 are exactly the ones constant on orbits; each
     orbit's prime count is (1/12) x a sum of 12 L-function prime sums. The owner's K_37 energy E(x) = 37 sum f_r^2 = (37/36) sum |P_chi|^2
     is exact (owner_rh_route_vs_alpoge_2026_12_13.py; re-checked here at x = 10^5). OPEN: the bound E(x) = O(x log^2 x) for every x --
     that bound is GRH mod 37 itself.
  B2 prime patterns -> zeta: PROVED for the primes (the explicit formula, von Mangoldt 1895: psi(x) = x - sum_rho x^rho / rho - log 2 pi
     - (1/2) log(1 - x^-2); pasted_rh_four_pillars_audit_2026_11_29.py, pillar 2). OPEN for twin primes: Hardy-Littlewood (1923) is a
     conjecture, and RH does not settle it. Below 10^6: 8,169 twin pairs; Hardy-Littlewood 2 C_2 int_2^x dt / log^2 t gives 8,248.
  B3 mirror -> zeta: PROVED for the mirror s -> 1 - s (Riemann 1859, xi(s) = xi(1 - s); re-checked) and for n -> -n mod 37: an
     L-function mod 37 takes Gamma((s + a)/2) with a = 0 when chi(-1) = 1 and a = 1 when chi(-1) = -1 -- the field's mirror is in the
     functional equation (|Lambda(s, chi)| = |Lambda(1 - s, conj chi)| re-checked for one even and one odd character; the wrong a breaks it).
     Of the 12 orbit characters, 6 are even and 6 odd -- the 6 mirror pairs of F3. OPEN for the digit mirror (a + b = 9, ab - ba = 9(a - b),
     V7.3): it is a base-10 fact, and the zeros are not base-10 (pasted_rh_four_pillars_audit_2026_11_29.py, "Radix dependence").
  B4 spectral -> zeta: OPEN. Hilbert-Polya (an operator with eigenvalues 1/4 + gamma^2) is a conjecture; Montgomery's pair correlation is
     proved only for a restricted range and assuming RH; Odlyzko's agreement with GUE is numerical. In the repo:
     selberg_maass_montgomery.py, berry_keating_gue_audit.py, pasted_rh_four_pillars_audit_2026_11_29.py (pillar 1).

TALLY: 9 dashed lines -> 6 proved as drawn (F1 F2 F3 F4, B2 for primes, B3 for s -> 1 - s and n -> -n), B1 proved as an identity with
  its bound open (= GRH mod 37), B2 open for twins, B3 open for the digit mirror, B4 open.
  The step from F_37 to Spec Z -- RH proved over the field, open (or, per the 11-21 Lean statement, certified but not readable) over the
  integers -- is the step the "Absolute shtuka" image of the same day is about (records/pasted_absolute_shtuka_image_as_given_2026_12_14.md).

FALSIFICATION: any assertion failing.
"""
import cmath
import pathlib
import random

import mpmath as mp

ROOT = pathlib.Path(__file__).resolve().parents[2]
Q = 37


def holds(rel, text):
    p = ROOT / rel
    assert p.exists(), rel
    assert text in p.read_text(), (rel, text)


def sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return s


IND = {pow(2, k, Q): k for k in range(36)}
assert len(IND) == 36                                       # 2 is a primitive root mod 37


def chi(j, n):
    n %= Q
    return 0 if n == 0 else cmath.exp(2j * cmath.pi * j * IND[n] / 36)


# ---- F1 field -> modular cycles ---------------------------------------------------------------------------------------------
H = {1, 26, 26 * 26 % Q}
assert H == {1, 10, 26}
orbits = {frozenset({x, 26 * x % Q, 26 * 26 * x % Q}) for x in range(1, Q)}
assert len(orbits) == 12 and all(len(o) == 3 for o in orbits)
holds("math/theorems/theorem_118_coset_structure_gf37.py", "12")

# ---- F2 field -> prime patterns ---------------------------------------------------------------------------------------------
LIM = 10 ** 6
P = sieve(LIM + 2)
orbit_of = {x: o for o in orbits for x in o}
per_orbit = {o: 0 for o in orbits}
n_primes = 0
for p in range(2, LIM):
    if P[p] and p != Q:
        per_orbit[orbit_of[p % Q]] += 1
        n_primes += 1
assert n_primes == 78497
assert min(per_orbit.values()) == 6493 and max(per_orbit.values()) == 6584
assert max(abs(c - n_primes / 12) / (n_primes / 12) for c in per_orbit.values()) < 0.0075

# ---- F3 field -> mirror -------------------------------------------------------------------------------------------------------
assert all(frozenset((-x) % Q for x in o) in orbits for o in orbits)
assert all(frozenset((-x) % Q for x in o) != o for o in orbits) and 36 not in H
holds("math/theorems/orbit_negation_duality_gf37.py", "All 12 orbits pair into 6 genuine negation-dual pairs.")

# ---- F4 field -> spectral -----------------------------------------------------------------------------------------------------
for j in range(36):
    for k in range(36):
        s = sum(chi(j, n) * chi(k, n).conjugate() for n in range(1, Q))
        assert abs(s - (36 if j == k else 0)) < 1e-9
rng = random.Random(37)
for _ in range(5):
    a = [rng.randint(-50, 50) for _ in range(Q)]
    lhs = sum(abs(sum(a[n] * chi(j, n) for n in range(1, Q))) ** 2 for j in range(36))
    assert abs(lhs - 36 * sum(a[n] ** 2 for n in range(1, Q))) < 1e-6

# ---- the field's own RH: every elliptic curve over F_37 ----------------------------------------------------------------------
leg = {x: (0 if x == 0 else (1 if pow(x, 18, Q) == 1 else -1)) for x in range(Q)}
n_curves = 0
max_ap = 0
for A in range(Q):
    for B in range(Q):
        if (4 * A ** 3 + 27 * B ** 2) % Q == 0:
            continue
        N = 1 + sum(1 + leg[(x ** 3 + A * x + B) % Q] for x in range(Q))
        assert (N - 38) ** 2 <= 4 * 37                       # |#E - (q + 1)| <= 2 sqrt(q)
        max_ap = max(max_ap, abs(N - 38))
        n_curves += 1
assert n_curves == 37 * 37 - 37 == 1332 and max_ap == 12 and 12 < 2 * 37 ** 0.5 < 13
holds("math/theorems/weil_conjectures_over_f37.py", "Over finite fields the Riemann")

# ---- B1 modular cycles -> L-functions -------------------------------------------------------------------------------------------
orbit_chars = [j for j in range(36) if abs(chi(j, 26) - 1) < 1e-12]
assert orbit_chars == list(range(0, 36, 3)) and len(orbit_chars) == 12
for o in orbits:
    rep = min(o)
    for n in range(1, Q):
        ind = sum(chi(j, rep).conjugate() * chi(j, n) for j in orbit_chars) / 12
        assert abs(ind - (1 if n in o else 0)) < 1e-9
X = 10 ** 5
cnt = [0] * Q
for p in range(2, X + 1):
    if P[p] and p != Q:
        cnt[p % Q] += 1
pi_x = sum(cnt) + 1
f = [cnt[r] - (pi_x - 1) / 36 for r in range(1, Q)]
E = 37 * sum(v * v for v in f)
Pchi = [sum(cnt[r] * chi(j, r) for r in range(1, Q)) for j in range(1, 36)]
assert abs(E - 37 / 36 * sum(abs(z) ** 2 for z in Pchi)) < 1e-6 * E
holds("math/theorems/owner_rh_route_vs_alpoge_2026_12_13.py", "Parseval on (Z/37)* turns it into (37/36) sum |P_chi|^2")
holds("math/theorems/pasted_harvest051_rh_grh_bridge_audit_2026_12_10.py", "f_r(x) = pi(x; 37, r) - (pi(x) - 1) / 36")

# ---- B2 prime patterns -> zeta --------------------------------------------------------------------------------------------------
twins = sum(1 for p in range(3, LIM) if P[p] and P[p + 2])
assert twins == 8169
mp.mp.dps = 20
C2 = mp.mpf("0.66016181584686957392")
hl = 2 * C2 * mp.quad(lambda t: 1 / mp.log(t) ** 2, [2, 10, 100, 1000, 10 ** 4, 10 ** 5, LIM])
assert 8240 < hl < 8260 and abs(twins / hl - 1) < 0.02
holds("math/theorems/pasted_rh_four_pillars_audit_2026_11_29.py", "Pillar 2: the explicit formula")

# ---- B3 mirror -> zeta and L-functions ------------------------------------------------------------------------------------------
mp.mp.dps = 30


def xi(s):
    return s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s) / 2


for s in (mp.mpc(0.3, 5), mp.mpc(0.1, 14), mp.mpc(-0.7, 2.5)):
    assert abs(xi(s) - xi(1 - s)) < mp.mpf(10) ** -20 * max(1, abs(xi(s)))


def Lam(s, j, a):
    vals = [complex(chi(j, n)) for n in range(Q)]
    return (mp.mpf(Q) / mp.pi) ** ((s + a) / 2) * mp.gamma((s + a) / 2) * mp.dirichlet(s, vals)


s0 = mp.mpc(0.1, 0.5)                                        # off the lines Re s = 1/2 and Re s = -1/2, where |Gamma| ratios tie
for j in (6, 3):                                            # chi_6 even (chi(-1) = +1), chi_3 odd (chi(-1) = -1)
    par = round((chi(j, -1)).real)
    a = 0 if par == 1 else 1
    good = abs(abs(Lam(s0, j, a)) - abs(Lam(1 - s0, 36 - j, a)))
    bad = abs(abs(Lam(s0, j, 1 - a)) - abs(Lam(1 - s0, 36 - j, 1 - a)))
    assert good < mp.mpf(10) ** -12 * abs(Lam(s0, j, a)), (j, good)       # character values are double precision
    assert bad > mp.mpf("0.2") * abs(Lam(s0, j, a)), (j, bad)      # the wrong parity breaks the mirror (off by 4.7 of 7.1 and 5.9 of 24.2)
assert [round(chi(j, -1).real) for j in orbit_chars].count(1) == 6
assert [round(chi(j, -1).real) for j in orbit_chars].count(-1) == 6
holds("math/theorems/pasted_rh_four_pillars_audit_2026_11_29.py", "Radix dependence")
holds("math/theorems/pasted_egor_v7_3_mirror_pair_rsl_audit_2026_12_14.py", "mirror sum (B+1)(a+b)")

# ---- B4 spectral -> zeta ------------------------------------------------------------------------------------------------------
holds("math/theorems/selberg_maass_montgomery.py", "SELBERG / MAASS / MONTGOMERY")
holds("math/theorems/pasted_rh_four_pillars_audit_2026_11_29.py", "Pillar 1: a Hilbert-Polya operator")
assert (ROOT / "math/theorems/berry_keating_gue_audit.py").exists()

# ---- the map and the image of the same day --------------------------------------------------------------------------------
holds("records/pasted_research_direction_map_as_given_2026_12_14.md", "Dashed connections represent proposed relationships requiring proof.")
holds("records/pasted_absolute_shtuka_image_as_given_2026_12_14.md", "shtuka over Spec(Z)")
TALLY = {"F1": "proved", "F2": "proved", "F3": "proved", "F4": "proved", "B1": "identity proved, bound open (= GRH mod 37)",
         "B2": "proved for primes, open for twins", "B3": "proved for s -> 1 - s and n -> -n, open for the digit mirror", "B4": "open"}
assert len(TALLY) == 8 and sum(v == "proved" for v in TALLY.values()) == 4

print("F1 12 orbits; F2 78,497 primes, orbits 6,493 to 6,584 (1/12 = 6,541.4); F3 6 mirror pairs; F4 36 characters, Parseval exact")
print("over F_37: all %d elliptic curves inside |#E - 38| <= 12.17 (max 12)" % n_curves)
print("B1 E(10^5) = (37/36) sum |P_chi|^2 exact; B2 twins 8,169 vs Hardy-Littlewood %.0f; B3 xi(s) = xi(1-s), parity a = chi(-1) checked" % hl)
print("all assertions passed")
