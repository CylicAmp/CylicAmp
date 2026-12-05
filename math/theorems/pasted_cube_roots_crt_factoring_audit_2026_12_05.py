# CLASS: AUDIT
"""
The pasted cube-roots-of-unity script (owner's own tool, relayed 2026-12-05). Re-run line by line, then built onto the
repository.

THE OWNER'S LINES (the pasted script, quoted; the CRT / gcd lines carry the whole method):
    for ps in [(7,37),(7,73),(37,73),(7,37,73),(7,13,19,31)]:
        local = [[x for x in range(2,p) if pow(x,3,p)==1] for p in ps]
        roots = sorted(sum(x*(n//p)*pow(n//p,-1,p) for x,p in zip(xs,ps))%n for xs in product(*local))
        verify(len(roots)==2**len(ps))
        if n <= 20000: verify(roots == [x for x in range(1,n) if pow(x,3,n)==1 and gcd(x-1,n)==1])
        for a,b in product(roots, repeat=2):
            u=gcd(a*pow(b,-1,n)-1,n)
            v=gcd(a*b-1,n)
            verify(u*v==n);  verify(gcd(u,v)==1)
            verify((1<u<n and 1<v<n)==(b not in (a,pow(a,-1,n))))
            success+=1<u<n
        verify(Fraction(success,len(roots)**2)==1-Fraction(2,len(roots)))
        if 137 in roots:  a=137  (prints product, quotient and the two gcds with every root b)
    printed: 259 roots [100,121,137,158] 8/16;  511 roots [81,137,373,429] 8/16;  2701 roots [137,1305,1395,2563] 8/16;
             18907 roots [137,1395,4006,5539,13367,14900,17511,18769] 48/64;  53599 (16 roots) 224/256;  assertions 1118.

RIGHT, every line (the function pasted_script() below is the script, line for line, returning what it printed):
    local roots: 2 per prime p = 1 mod 3 (all six primes used: 7, 13, 19, 31, 37, 73) -- right
    roots by CRT = brute force (x^3 = 1, gcd(x-1, n) = 1) = the roots of x^2 + x + 1 mod n -- right for all five n; the
      paste skips its own brute-force line for 53599 (n <= 20000 guard), run here: 16 = 16 -- right
    len(roots) = 2^k: 4, 4, 4, 8, 16 -- right
    u*v = n, gcd(u, v) = 1, (both nontrivial) = (b not in {a, 1/a}) for all 16 + 16 + 16 + 64 + 256 = 368 ordered pairs --
      right; u = gcd(a - b, n) also (the inverse is not needed) -- right
    successes 8/16, 8/16, 8/16, 48/64, 224/256 = 1/2, 1/2, 1/2, 3/4, 7/8 = 1 - 2/R for R = 4, 4, 4, 8, 16 -- right
    137 rows: 4 + 4 + 4 + 8 = 20 rows (259, 511, 2701, 18907; 137 is not a root of 53599) -- every product, quotient and gcd
      right (compared with the printed values below)
    assertions: 1118 = (R=4: 51) x 3 + (R=8: 195) + (R=16: 770) -- right
  Faults in the paste that change a number or a result: none. (The column printed "factors" is (gcd(a*b-1, n),
  gcd(a/b-1, n)) = (v, u), the reverse of the order the code computes them -- a label order, no value changes.)

BUILT ON THE REPO (read first: pasted_phi3_137_eisenstein_split_audit_2026_10_27.py, theorem_299_two_maps_from_phi3.py,
theorem_302_137map_is_decimal_shift.py, harvest_built_on_owner_work_2026_12_04.py, pasted_order_of_2_table_built_2026_12_04.py,
z2701_37x73_qed.py, theorem_295 / theorem_109 / theorem_304; prior-art run (the repo's prior-art skill, prior.py, claim
"cube roots of unity factor n") returned only a shortlist -- cube / roots / unity / factor -> polyhedral_orbit_duality,
theorem_105, sigma3_eisenstein_gf37, theorem_109, theorem_432, e8_coset_incidence, primitive_roots_mod37, theorem_115,
connection_map, repunit_sq_euler_phi, theorem_245, carmichael_dr_audit, theorem_302, theorem_304. All opened (headers and
the gcd / cube-root / omega lines): the cube roots there are all modulo a PRIME (T109: IC = {1,10,26} = mu_3(F_37); T295: every prime = 1 mod 3 has two primitive cube roots;
T419 = math/lemmas/sigma3_eisenstein_gf37.py) or modulo 54 (T432: 37 is a cube root of 1 mod 54, cube roots {1, 19, 37}; its
base-56 entry is modulo 55 and names no cube root); none takes a pair of cube roots modulo a composite and splits it by gcd.
Nothing filed; the split is new to this corpus (only the repo was searched here, not the outside literature), on the
harvest's class method.)
  1. Phi_3(137) = 137^2 + 137 + 1 = 18907 = 7 x 37 x 73 (T299 use 1, T302, the 2026-10-27 audit): 137 -> (4, 26, 64) there,
     each of order 3, so 137 is one of the 8 = 2^3 roots of n = 18907 (nonidentity at every prime). The roots of the paste
     ARE the roots of Phi_3 mod n, i.e. the ring maps Z[omega] -> Z/n, omega -> r (T299 use 2: Z[x]/(Phi_3) = Z[omega]).
  2. The 8 roots of 18907 are exactly the choices omega or omega^2 at each of 7, 37, 73: images (4 or 2, 26 or 10, 64 or 8).
     137 is the choice (omega, omega, omega) and 18769 = 137^2 (mod 18907) is (omega^2, omega^2, omega^2); 137 x 18769 = 1.
     Choice (e_7, e_37, e_73), e = 1 for omega, 2 for omega^2:  (1,1,1) 137   (1,1,2) 14900   (1,2,1) 17511   (1,2,2) 13367
                                                              (2,1,1) 5539   (2,1,2) 1395    (2,2,1) 4006    (2,2,2) 18769
     swapping every choice is the inverse (1395 <-> 17511 ... each pair multiplies to 1).
     The roots of 259, 511, 2701 are the reductions of those 8, each hit 8/R times. The kernel of the ring map with
     omega -> 137 contains 137 - omega (norm 18907, the 2026-10-27 audit); omega -> 137^2 contains the conjugate 137 - omega^2.
  3. x -> 137x mod 2701 has order 3 on the units; reduced mod 37 it is the repo's 137-map x -> 26x, reduced mod 73 it is
     x -> 64x. Units: 2592 = 36 x 72, so 2592 / 3 = 864 three-cycles (12 x 24 x 3). With 0 and the non-units: 2701 elements =
     1 fixed point + 900 three-cycles; without 0: 2700 = 900 three-cycles = 864 (units) + 36 (multiples of 37 or of 73).
     On 18907: units 15552 = 5184 three-cycles; with 0: 1 + 6302 three-cycles; without 0: 6302.
  4. THE COUNT (proof): a root a is a choice of omega_p or omega_p^2 at each prime p | n, a sign vector s in {+,-}^k. Then
     a/b = 1 at p exactly where the signs agree, and a*b = 1 at p exactly where they differ (omega * omega^2 = 1,
     omega * omega = omega^2 != 1). So u = prod of the primes where a, b agree, v = prod of the primes where they differ,
     u*v = n, gcd(u, v) = 1. u = n only for b = a (all agree), v = n only for b = 1/a (all differ): those two b per a are the
     only failures, so success = R(R - 2) and the fraction = 1 - 2/R. Every divisor d of n gets exactly R ordered pairs with
     u = d (R = 4: 37 gets 4 and 73 gets 4; R = 8: each of 7, 37, 73, 259, 511, 2701 gets 8). Asserted for k = 1..6 over 15
     prime sets and for four prime-power moduli (49 x 13, 7 x 169, 49 x 169, 37^2) by brute force.
     TIER (tier-test): TIER A -- true for any primes = 1 mod 3, so it is not about 7, 37, 73. A prime not = 1 mod 3 (or 3)
     has no nonidentity cube root and the list is empty (n = 35, 21: no roots). 137 enters only as the seed: among squarefree n
     built from primes = 1 mod 3 below 100, 137 is a root of n exactly when n | 18907 (T292: {7, 37, 73}).
  5. THE HARVEST'S CLASS METHOD (harvest_built_on_owner_work_2026_12_04.py, section 1 and 2: each square class of units has
     4 roots and 4 split witnesses by gcd(x - y, N); the order method is the class-of-1 witness {1, 147}). A root a of
     x^2 + x + 1 is a square root of -3: (2a + 1)^2 = 4(a^2 + a + 1) - 3 = -3. So a -> 2a + 1 maps the 4 roots of 2701
     onto the class of -3 (2698) in classes(2701), and u = gcd(a - b, n) = gcd((2a+1) - (2b+1), n),
     v = gcd(a*b - 1, n) = gcd(a + b + 1, n) = gcd((2a+1) + (2b+1), n): the paste is the harvest's witness count on the class of
     -3 (Z[omega] has discriminant -3, T299). The sign vector also puts the 4 roots of 2701 in bijection with the class of 1
     {1, 147, 2554, 2700}: 137 <-> 1, 2563 <-> 2700, 1305 <-> 147, 1395 <-> 2554, with u = gcd(x_a - x_b, n),
     v = gcd(x_a + x_b, n). The harvest's two splits: {1, 147} gives 73 = the pair (137, 1305); {-1, 147} gives 37 = the
     pair (2563, 1305). 8 successful ordered pairs of 16 = the 4 x 2 ordered pairs (x, y) of the class with y not in {x, -x}.
     One difference: a single root x not +-1 splits by gcd(x - 1, n) in the square case; a nonidentity cube root never
     does (gcd(a - 1, n) = gcd(a + 1, n) = 1, all roots, all five n), so a PAIR is needed -- equivalently the quotient
     c = a/b, a cube root of 1 that is 1 at some primes but not all (the 3^k - 2^k - 1 mixed ones: 9 - 4 - 1 = 4 for 2701,
     27 - 8 - 1 = 18 for 18907, each splits n by gcd(c - 1, n)); each mixed c is a/b for 2^(primes where c = 1) pairs:
     2701: 4 x 2 = 8; 18907: 12 x 2 + 6 x 4 = 48 -- the paste's counts.
  6. The order-of-2 table (pasted_order_of_2_table_built_2026_12_04.py): 2 has order 36 by 2701, and the only cube roots of 1 in
     its cyclic group are 1, 2^12 = 1395 and 2^24 = 1305 (2^12 = 26 by 37, = 8 by 73; 8^3 = 512 = 7 x 73 + 1). 137 and 2563
     are not powers of 2 by 2701. gcd(2^12 - 1, 2701) = 1 (a single cube root: no split) while gcd(2^18 - 1, 2701) = 73 (the
     square root 2^18 = 147). The pair (137, 1395) splits 2701: u = 37, v = 73.

SCOPE: every n here is tiny (largest in the paste 53599, largest checked below about 7.4e8); each factors instantly by trial
division, and the paste builds its roots by CRT from the primes of n, so it starts from the factorization. For a composite n
of unknown factorization a root of x^2 + x + 1 mod n is a square root of -3 mod n, and the pair-splitting is the classical
congruence-of-squares split on that class. This file is an identity on small numbers, not a claim about any larger number.

MISSING: none -- no check is blocked.

FALSIFICATION: any assertion failing. In particular: a printed number of the paste differing from its re-run; a pair of
roots outside {a, 1/a} giving u or v trivial; success != R(R - 2) for any prime set below; a root of 18907 not equal to the CRT
of omega / omega^2 choices; the 137-map on 2701 having a cycle of length other than 1 (the point 0) and 3.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod

from sympy import factorint, isprime, primerange

# ---------------------------------------------------------------------------------------------------------------------
# 1. THE PASTE, as a function. Logic line for line; the prints are returned instead of printed.
# ---------------------------------------------------------------------------------------------------------------------
PASTE_MODULI = [(7, 37), (7, 73), (37, 73), (7, 37, 73), (7, 13, 19, 31)]


def pasted_script():
    checks = 0

    def verify(condition):
        nonlocal checks
        assert condition
        checks += 1

    printed, seed_rows = {}, {}
    for ps in PASTE_MODULI:
        n = prod(ps)
        local = [[x for x in range(2, p) if pow(x, 3, p) == 1] for p in ps]
        roots = sorted(sum(x * (n // p) * pow(n // p, -1, p) for x, p in zip(xs, ps)) % n
                       for xs in product(*local))
        verify(len(roots) == 2 ** len(ps))
        if n <= 20000:
            verify(roots == [x for x in range(1, n) if pow(x, 3, n) == 1 and gcd(x - 1, n) == 1])
        success = 0
        for a, b in product(roots, repeat=2):
            u = gcd(a * pow(b, -1, n) - 1, n)
            v = gcd(a * b - 1, n)
            verify(u * v == n)
            verify(gcd(u, v) == 1)
            verify((1 < u < n and 1 < v < n) == (b not in (a, pow(a, -1, n))))
            success += 1 < u < n
        verify(Fraction(success, len(roots) ** 2) == 1 - Fraction(2, len(roots)))
        printed[n] = (roots, success, len(roots) ** 2)
        if 137 in roots:
            a = 137
            seed_rows[n] = [(b, a * b % n, a * pow(b, -1, n) % n, gcd(a * b - 1, n), gcd(a * pow(b, -1, n) - 1, n))
                            for b in roots]
    return printed, seed_rows, checks


# what the paste printed (lead's run, 2026-12-05)
PRINTED = {259: ([100, 121, 137, 158], 8, 16),
           511: ([81, 137, 373, 429], 8, 16),
           2701: ([137, 1305, 1395, 2563], 8, 16),
           18907: ([137, 1395, 4006, 5539, 13367, 14900, 17511, 18769], 48, 64),
           53599: ([2629, 4624, 7569, 7744, 14998, 17943, 19938, 23286, 30312, 33660, 35655, 38600, 45854, 46029, 48974,
                    50969], 224, 256)}
# (b, a*b mod n, a/b mod n, gcd(a*b-1, n), gcd(a/b-1, n)) for a = 137
SEED_ROWS = {259: [(100, 232, 149, 7, 37), (121, 1, 121, 259, 1), (137, 121, 1, 1, 259), (158, 149, 232, 37, 7)],
             511: [(81, 366, 8, 73, 7), (137, 373, 1, 1, 511), (373, 1, 373, 511, 1), (429, 8, 366, 7, 73)],
             2701: [(137, 2563, 1, 1, 2701), (1305, 519, 2045, 37, 73), (1395, 2045, 519, 73, 37), (2563, 1, 2563, 2701, 1)],
             18907: [(137, 18769, 1, 1, 18907), (1395, 2045, 16725, 511, 37), (4006, 519, 18251, 259, 73),
                     (5539, 2563, 16207, 7, 2701), (13367, 16207, 2563, 2701, 7), (14900, 18251, 519, 73, 259),
                     (17511, 16725, 2045, 37, 511), (18769, 1, 18769, 18907, 1)]}

printed, seed_rows, checks = pasted_script()
assert printed == PRINTED and seed_rows == SEED_ROWS and 53599 not in seed_rows and checks == 1118
assert [PRINTED[n][1:] for n in sorted(PRINTED)] == [(8, 16), (8, 16), (8, 16), (48, 64), (224, 256)]
assert sum(len(v) for v in SEED_ROWS.values()) == 20
# the assertion count in closed form: 1 + (1 if n <= 20000) + 3 R^2 + 1 per modulus
assert sum(2 + (n <= 20000) + 3 * len(r) ** 2 for n, (r, _, _) in PRINTED.items()) == 1118
_per_n = {n: 2 + (n <= 20000) + 3 * len(r) ** 2 for n, (r, _, _) in PRINTED.items()}
assert [_per_n[n] for n in sorted(_per_n)] == [51, 51, 51, 195, 770] and sum(_per_n.values()) == 1118   # (R=4: 51) x 3 + (R=8: 195) + (R=16: 770)
assert sum(len(r) ** 2 for r, _, _ in PRINTED.values()) == 16 + 16 + 16 + 64 + 256 == 368               # ordered pairs checked
assert sorted({p for ps in PASTE_MODULI for p in ps}) == [7, 13, 19, 31, 37, 73] and max(PRINTED) == 53599 == 7 * 13 * 19 * 31

# independent re-checks of the printed numbers, not through the paste's code
for n, (roots, succ, tot) in PRINTED.items():
    assert roots == [x for x in range(1, n) if pow(x, 3, n) == 1 and gcd(x - 1, n) == 1]       # incl. 53599
    assert roots == [x for x in range(1, n) if (x * x + x + 1) % n == 0]                      # = roots of Phi_3 mod n
    assert gcd(n, 3) == 1
    assert sum(1 < gcd(a - b, n) < n for a, b in product(roots, repeat=2)) == succ            # gcd(a - b), no inverse
    assert succ == len(roots) * (len(roots) - 2) and tot == len(roots) ** 2
    assert Fraction(succ, tot) == 1 - Fraction(2, len(roots))
assert [str(Fraction(s, t)) for _, s, t in PRINTED.values()] == ["1/2", "1/2", "1/2", "3/4", "7/8"]
assert all(max(factorint(n)) <= 73 for n in PRINTED)          # the paste's moduli factor instantly: scope note
assert 137 not in PRINTED[53599][0] and not (pow(137, 3, 53599) == 1 and gcd(136, 53599) == 1) and 18907 % 53599 != 0

# null control: put the identity in the root list (all 3^k cube roots) and the paste's own fraction check fails
_n = 259
_all = [x for x in range(1, _n) if pow(x, 3, _n) == 1]
_succ = sum(1 < gcd(a * pow(b, -1, _n) - 1, _n) < _n for a in _all for b in _all)
assert len(_all) == 9 and _succ == 9 * (3 ** 2 - 2 ** 2 - 1) == 36 and Fraction(_succ, 81) != 1 - Fraction(2, 9)


# ---------------------------------------------------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------------------------------------------------
def crt(residues, ps):
    n = prod(ps)
    return sum(r * (n // p) * pow(n // p, -1, p) for r, p in zip(residues, ps)) % n


def local_roots(p):
    return [x for x in range(2, p) if pow(x, 3, p) == 1]


def nonidentity_roots(ps):
    return sorted(crt(xs, ps) for xs in product(*[local_roots(p) for p in ps]))


def classes(N):
    r = {}
    for x in range(1, N):
        if gcd(x, N) == 1:
            r.setdefault(x * x % N, []).append(x)
    return r


def cycle_lengths(f, S):
    seen, out = set(), Counter()
    for s in S:
        if s in seen:
            continue
        L, x = 0, s
        while x not in seen:
            seen.add(x)
            x = f(x)
            L += 1
        assert x == s
        out[L] += 1
    return dict(out)


# ---------------------------------------------------------------------------------------------------------------------
# 2. Phi_3(137) = 18907 = 7 x 37 x 73; 137 is one of the 8 roots; the roots are omega / omega^2 at each prime
# ---------------------------------------------------------------------------------------------------------------------
N = 18907
assert 137 ** 2 == 18769 and 137 ** 2 + 137 + 1 == N == 7 * 37 * 73 and factorint(N) == {7: 1, 37: 1, 73: 1}
P3 = (7, 37, 73)
W1 = {p: 137 % p for p in P3}                  # omega  -> 137 mod p
W2 = {p: 137 * 137 % p for p in P3}            # omega^2 -> 137^2 mod p
assert W1 == {7: 4, 37: 26, 73: 64} and W2 == {7: 2, 37: 10, 73: 8}
assert all(pow(W1[p], 3, p) == 1 and W1[p] != 1 and (W1[p] + W2[p] + 1) % p == 0 and W1[p] * W2[p] % p == 1 for p in P3)
assert all(sorted(local_roots(p)) == sorted([W1[p], W2[p]]) for p in P3)       # the two nonidentity cube roots at p

ROOTS_18907 = PRINTED[N][0]
TABLE = {}
for e in product((1, 2), repeat=3):
    TABLE[e] = crt([(W1 if ei == 1 else W2)[p] for ei, p in zip(e, P3)], P3)
assert sorted(TABLE.values()) == ROOTS_18907 and len(set(TABLE.values())) == 8
assert TABLE[(1, 1, 1)] == 137 and TABLE[(2, 2, 2)] == 18769 == pow(137, 2, N) and 137 * 18769 % N == 1
assert pow(137, 3, N) == 1 and gcd(137 - 1, N) == 1
assert TABLE[(2, 1, 2)] == 1395 and TABLE[(1, 2, 1)] == pow(1395, 2, N)         # 1395 = (w^2, w, w^2) and its inverse
assert all(TABLE[tuple(3 - ei for ei in e)] == pow(TABLE[e], -1, N) for e in TABLE)   # swapping all choices = inverse

# the roots of the divisors are the reductions of those eight, each hit 8 / R times
for d in (259, 511, 2701):
    red = Counter(r % d for r in ROOTS_18907)
    assert sorted(red) == PRINTED[d][0] and set(red.values()) == {len(ROOTS_18907) // len(PRINTED[d][0])} == {2}
    assert 137 in PRINTED[d][0]

# the roots are the ring maps Z[omega] -> Z/18907 (a + b w -> a + b r); x not a root is not one
def emul(x, y):                                # Eisenstein integers a + b w, w^2 = -1 - w
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)


def psi(r, x, n=N):
    return (x[0] + x[1] * r) % n


grid = [(a, b) for a in range(-4, 5) for b in range(-4, 5)]
for r in ROOTS_18907:
    assert all(psi(r, emul(x, y)) == psi(r, x) * psi(r, y) % N for x in grid for y in grid)
assert not all(psi(2, emul(x, y)) == psi(2, x) * psi(2, y) % N for x in grid for y in grid)       # a non-root fails
# kernels: 137 - w is killed by omega -> 137 only; its conjugate 137 - w^2 = (137 + 1) + w is killed by omega -> 137^2 only
assert [r for r in ROOTS_18907 if psi(r, (137, -1)) == 0] == [137]
assert [r for r in ROOTS_18907 if psi(r, (138, 1)) == 0] == [18769]
Nm = lambda x: x[0] * x[0] - x[0] * x[1] + x[1] * x[1]
assert Nm((137, -1)) == Nm((138, 1)) == N

# ---------------------------------------------------------------------------------------------------------------------
# 3. x -> 137x on Z/2701 and Z/18907: order 3; reduces to x -> 26x mod 37 and x -> 64x mod 73
# ---------------------------------------------------------------------------------------------------------------------
M = 2701
assert pow(137, 3, M) == 1 and 137 != 1 and gcd(136, M) == 1
assert 137 % 37 == 26 and 137 % 73 == 64 and pow(26, 3, 37) == 1 and pow(64, 3, 73) == 1
assert all((137 * x % M) % 37 == 26 * (x % 37) % 37 and (137 * x % M) % 73 == 64 * (x % 73) % 73 for x in range(M))
f2701 = lambda x: 137 * x % M
units = [x for x in range(M) if gcd(x, M) == 1]
assert len(units) == 2592 == 36 * 72 and cycle_lengths(f2701, units) == {3: 864} and 2592 // 3 == 864 == 12 * 24 * 3
assert cycle_lengths(f2701, range(M)) == {1: 1, 3: 900}                    # with 0: one fixed point (0), 900 three-cycles
assert cycle_lengths(f2701, range(1, M)) == {3: 900} and 2700 // 3 == 900   # without 0
nonunits = [x for x in range(1, M) if gcd(x, M) > 1]
assert len(nonunits) == 108 and cycle_lengths(f2701, nonunits) == {3: 36} and 864 + 36 == 900
assert cycle_lengths(lambda x: 26 * x % 37, range(37)) == {1: 1, 3: 12}    # the repo's 137-map: twelve orbits (T302)
assert cycle_lengths(lambda x: 64 * x % 73, range(73)) == {1: 1, 3: 24}
fN = lambda x: 137 * x % N
assert cycle_lengths(fN, range(N)) == {1: 1, 3: 6302} and 18906 // 3 == 6302
assert cycle_lengths(fN, [x for x in range(N) if gcd(x, N) == 1]) == {3: 5184} and 6 * 36 * 72 == 15552 == 3 * 5184

# ---------------------------------------------------------------------------------------------------------------------
# 4. THE COUNT: success = R(R - 2), fraction 1 - 2/R, only b in {a, 1/a} fail -- any primes = 1 mod 3 (tier-test)
# ---------------------------------------------------------------------------------------------------------------------
PRIME_SETS = [(7,), (13,), (37,),                                                    # k = 1
              (7, 13), (13, 19), (37, 73), (7, 37),                                  # k = 2
              (7, 13, 19), (7, 37, 73), (31, 37, 43),                                # k = 3
              (7, 13, 19, 31), (13, 19, 31, 37), (37, 43, 61, 73),                   # k = 4
              (7, 13, 19, 31, 37),                                                   # k = 5
              (13, 19, 31, 37, 43, 61)]                                              # k = 6
assert all(isprime(p) and p % 3 == 1 for ps in PRIME_SETS for p in ps)
assert len(PRIME_SETS) == 15 and round(max(prod(ps) for ps in PRIME_SETS) / 1e8, 1) == 7.4     # SCOPE: largest checked ~7.4e8


def analyse(ps):
    n = prod(ps)
    k = len(ps)
    R = 2 ** k
    roots = nonidentity_roots(ps)
    assert len(roots) == R == len(set(roots)) and all(pow(a, 3, n) == 1 and gcd(a - 1, n) == 1 for a in roots)
    success, by_u = 0, Counter()
    for a, b in product(roots, repeat=2):
        u, v = gcd(a * pow(b, -1, n) - 1, n), gcd(a * b - 1, n)
        agree = prod(p for p in ps if a % p == b % p)       # the sign vectors agree at p
        differ = prod(p for p in ps if a % p != b % p)
        assert u == agree and v == differ and u * v == n and gcd(u, v) == 1
        assert u == gcd(a - b, n) and v == gcd(a + b + 1, n)             # the congruence-of-squares form
        assert (1 < u < n) == (b not in (a, pow(a, -1, n))) == (1 < v < n)
        success += 1 < u < n
        by_u[u] += 1
    assert success == R * (R - 2) and Fraction(success, R * R) == 1 - Fraction(2, R)
    assert all(by_u[d] == R for d in by_u if d not in (1, n)) and by_u[1] == by_u[n] == R   # R pairs for every divisor
    assert len(by_u) == 2 ** k
    return R, success


results = {ps: analyse(ps) for ps in PRIME_SETS}
assert [results[ps] for ps in PRIME_SETS[:3]] == [(2, 0)] * 3
assert results[(37, 73)] == (4, 8) and results[(7, 37, 73)] == (8, 48) and results[(7, 13, 19, 31)] == (16, 224)
assert {len(ps) for ps in PRIME_SETS} == {1, 2, 3, 4, 5, 6} and results[PRIME_SETS[-1]] == (64, 64 * 62)
assert results[(7, 13, 19, 31, 37)] == (32, 32 * 30)


def brute(n):                       # no CRT: straight from the definition, any n
    roots = [x for x in range(1, n) if pow(x, 3, n) == 1 and gcd(x - 1, n) == 1]
    success = sum(1 < gcd(a * pow(b, -1, n) - 1, n) < n for a, b in product(roots, repeat=2))
    return roots, success


for n in (7 ** 2 * 13, 7 * 13 ** 2, 7 ** 2 * 13 ** 2, 37 ** 2):                  # prime powers, 1 mod 3 primes
    roots, success = brute(n)
    R = 2 ** len(factorint(n))
    assert len(roots) == R and success == R * (R - 2) and Fraction(success, R * R) == 1 - Fraction(2, R)
# scope boundary: a prime not = 1 mod 3 (or 3) has no nonidentity cube root, so the root list is empty
for p in primerange(2, 300):
    assert len(local_roots(p)) == (2 if p % 3 == 1 else 0)
assert brute(35)[0] == [] and brute(21)[0] == [] and brute(14)[0] == []
# 137 enters only as the seed: a root of a squarefree n (primes = 1 mod 3 below 100) exactly when n | 18907 (T292)
P1 = [p for p in primerange(7, 100) if p % 3 == 1]
assert P1 == [7, 13, 19, 31, 37, 43, 61, 67, 73, 79, 97]
for k in range(1, len(P1) + 1):
    for sub in combinations(P1, k):
        n = prod(sub)
        assert (pow(137, 3, n) == 1 and gcd(136, n) == 1) == (18907 % n == 0)
assert factorint(137 ** 3 - 1) == {2: 3, 17: 1, 7: 1, 37: 1, 73: 1} and 137 ** 3 - 1 == 136 * 18907 and 136 == 8 * 17

# ---------------------------------------------------------------------------------------------------------------------
# 5. The harvest's class method; the single root never splits, the pair (the mixed quotient) does
# ---------------------------------------------------------------------------------------------------------------------
# (2a + 1)^2 = -3: every root is a square root of -3, and a -> 2a + 1 is a bijection onto the class of -3
for n, (roots, _, _) in PRINTED.items():
    sq = sorted((2 * a + 1) % n for a in roots)
    assert all((x * x + 3) % n == 0 for x in sq) and len(set(sq)) == len(roots)
    assert sq == sorted(x for x in range(1, n) if gcd(x, n) == 1 and (x * x + 3) % n == 0)
    for a, b in product(roots, repeat=2):
        x, y = (2 * a + 1) % n, (2 * b + 1) % n
        assert gcd(a - b, n) == gcd(x - y, n) and gcd(a * b - 1, n) == gcd(a + b + 1, n) == gcd(x + y, n)
cl = classes(M)
assert len(cl) == 648 and sorted(cl[M - 3]) == sorted((2 * a + 1) % M for a in PRINTED[M][0]) and len(cl[M - 3]) == 4
assert sorted(cl[1]) == [1, 147, 2554, 2700]                               # the harvest's class of 1 (order method)

# sign-vector bijection onto the class of 1: a_p = omega_p -> +1, omega_p^2 -> -1, omega_p = 137 mod p
PS = (37, 73)
xmap = {}
for a in PRINTED[M][0]:
    xmap[a] = crt([1 if a % p == 137 % p else p - 1 for p in PS], PS)
assert xmap == {137: 1, 2563: 2700, 1305: 147, 1395: 2554}
for a, b in product(PRINTED[M][0], repeat=2):
    assert gcd(a * pow(b, -1, M) - 1, M) == gcd(xmap[a] - xmap[b], M) and gcd(a * b - 1, M) == gcd(xmap[a] + xmap[b], M)
# the harvest's two splits {1, 147} -> 73 and {-1, 147} -> 37, as pairs of cube roots
assert gcd(1 - 147, M) == 73 and gcd(2700 - 147, M) == 37
assert gcd(137 * pow(1305, -1, M) - 1, M) == 73 and gcd(2563 * pow(1305, -1, M) - 1, M) == 37
# 8 of 16 ordered pairs = 4 roots x 2 partners outside {x, -x}, in the square picture too
assert sum(1 < gcd(x - y, M) < M for x, y in product(cl[1], repeat=2)) == 8 == 4 * 2

# a single nonidentity cube root never splits; the mixed quotient c = a/b does
for n, (roots, succ, _) in PRINTED.items():
    k = len(factorint(n))
    assert all(gcd(a - 1, n) == 1 and gcd(a + 1, n) == 1 for a in roots)
    allcube = [x for x in range(n) if pow(x, 3, n) == 1]
    mixed = [c for c in allcube if 1 < gcd(c - 1, n) < n]
    assert len(allcube) == 3 ** k and len(mixed) == 3 ** k - 2 ** k - 1
    mult = Counter(a * pow(b, -1, n) % n for a, b in product(roots, repeat=2) if 1 < gcd(a - b, n) < n)
    assert sorted(mult) == sorted(mixed) and sum(mult.values()) == succ
    for c, m in mult.items():
        assert m == 2 ** sum(1 for p in factorint(n) if c % p == 1)       # a free (2 choices) where c = 1, forced elsewhere
assert [len([x for x in range(m) if pow(x, 3, m) == 1]) for m in (M, N)] == [9, 27]          # all cube roots of 1: 3^k
_by_ones = {n: dict(Counter(sum(1 for p in factorint(n) if c % p == 1) for c in range(n)
                            if pow(c, 3, n) == 1 and 1 < gcd(c - 1, n) < n)) for n in (M, N)}
assert _by_ones == {M: {1: 4}, N: {1: 12, 2: 6}}        # mixed c = 1 at exactly j primes: 4 | 12 + 6 = 18 mixed quotients
assert [sum(_by_ones[n].values()) for n in (M, N)] == [3 ** 2 - 2 ** 2 - 1, 3 ** 3 - 2 ** 3 - 1] == [4, 18]
assert [sum(m * 2 ** j for j, m in _by_ones[n].items()) for n in (M, N)] == [4 * 2, 12 * 2 + 6 * 4] == [8, 48]   # pairs per c = 2^j

# ---------------------------------------------------------------------------------------------------------------------
# 6. The order-of-2 table: 2^12, 2^24 are two of the four roots of 2701; 137 is not a power of 2
# ---------------------------------------------------------------------------------------------------------------------
assert pow(2, 12, M) == 1395 and pow(2, 24, M) == 1305 and pow(2, 36, M) == 1
assert pow(2, 12, 37) == 26 and pow(2, 12, 73) == 8 and pow(8, 3, 73) == 1 and 2 ** 9 == 7 * 73 + 1
assert {pow(2, k, M) for k in range(36)} & set(PRINTED[M][0]) == {1395, 1305}
assert len({pow(2, k, M) for k in range(36)}) == 36 and min(k for k in range(1, 40) if pow(2, k, M) == 1) == 36   # order exactly 36
assert {pow(2, k, M) for k in range(36)} & {x for x in range(M) if pow(x, 3, M) == 1} == {1, 1395, 1305}   # its only cube roots of 1
assert 137 not in {pow(2, k, M) for k in range(36)} and 2563 not in {pow(2, k, M) for k in range(36)}
assert gcd(2 ** 12 - 1, M) == 1 and gcd(2 ** 18 - 1, M) == 73 and pow(2, 18, M) == 147
assert (gcd(137 * pow(1395, -1, M) - 1, M), gcd(137 * 1395 - 1, M)) == (37, 73)     # the pair splits; neither root alone

if __name__ == "__main__":
    print("paste re-run: 259 8/16, 511 8/16, 2701 8/16, 18907 48/64, 53599 224/256, 20 rows for 137, assertions 1118: right")
    print("Phi_3(137) = 18907 = 7 x 37 x 73; 137 = (w,w,w) -> (4,26,64); 18769 = (w^2,w^2,w^2) -> (2,10,8); 8 = 2^3 roots")
    for e in sorted(TABLE):
        print("   ", e, "->", TABLE[e])
    print("x -> 137x mod 2701: 864 three-cycles on 2592 units; with 0: 1 + 900 three-cycles; without 0: 900")
    print("success = R(R-2), fraction 1 - 2/R, for", len(PRIME_SETS), "prime sets k = 1..6:",
          {ps: results[ps] for ps in PRIME_SETS[3:7]})
    print("roots of 2701 <-> class of 1 {1,147,2554,2700}:", xmap, "; the paste = the class method on the class of -3")
