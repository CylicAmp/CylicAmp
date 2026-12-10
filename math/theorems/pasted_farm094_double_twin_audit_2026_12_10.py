# CLASS: AUDIT
"""
Audit of the pasted "FARM 094 -- First-principle hunting" (owner's message, 2026-12-10; another tool's write-up built on the owner's coordinates 182 and 246;
kept as given in records/pasted_farm094_first_principles_as_given_2026_12_10.md). The inline symbols were dropped in the copy; the ones that matter are fixed
by the paste's own numbers (M = 213 = c - 1). Its download archive did not come with the message; every number below is recomputed instead.

RIGHT (every line re-run):
  * L(d) = 182 - d, R(d) = 246 + d, L + R = 428, c = 214, t = 32 + d, L = c - t, R = c + t.
  * with L and R the upper members of twin pairs, the four primes are M - t - 1, M - t + 1, M + t - 1, M + t + 1 with M = c - 1 = 213; centers M - t and M + t.
  * exclusion law: for an odd prime p the four numbers avoid 0 mod p exactly when t is not in {M - 1, M + 1, -M + 1, -M - 1} mod p; for p >= 5 that is 2 residues
    when M = 0, 3 when M = +-1 and 4 otherwise, so the survivors are p - 2, p - 3, p - 4: 3/5 2/5 1/5, 5/7 4/7 3/7, 9/11 8/11 7/11, 35/37 34/37 33/37.
    The paste's 4,714 checks = 5^2 + 7^2 + ... + 37^2: every (M, t) residue pair for the primes 5..37 -- rerun here, all pass.
  * twin centers other than 4 are multiples of 6, so M = 0 mod 3 and t = M mod 6; with 9 | t this gives t = 0 mod 18 (M even) or 9 mod 18 (M odd).
  * M = 213: t = 9 mod 18 and t = 0 mod 5 leave t = 45 (167, 169 = 13^2, 257, 259 = 7 x 37) and 135 (77 = 7 x 11, 79, 347, 349); the small-prime exception
    t = 207 gives 5, 7, 419, 421, all prime; 207 - 32 = 175. Among t >= 32 (outward), 207 is the only four-prime t at all, with or without 9 | t.
  * census, M <= 1,000, t >= 1, 9 | t: 372 configurations, 224 midpoints, at most 5 per midpoint, at 825, 840, 924, 969, 975 (t = 0, the same pair taken twice,
    adds 35 more and is left out, as the paste's numbers require).
  * 37 seam: M - t = M + t = 0 (mod 37) gives 37 | M and 37 | t; with 9 | t, 333 | t; the carriers 6, 37, 111 (3 and 37 divide M), 222 (6 and 37 divide a center),
    333, 666 (= 2t) follow.
ADDED: inward, t = 15 (d = -17) also gives four primes for M = 213 -- 197, 199, 227, 229 -- but 9 does not divide 15. The seam is reached: the first
  configuration with 37 | M and 333 | t is M = 2664 = 24 x 111, t = 666: 1997, 1999, 3329, 3331, centers 1998 = 9 x 222 and 3330 = 15 x 222.
NOT GIVEN: the "nine-digit rotation" and why it synchronizes exactly when 9 | t (an earlier FARM, not in the repository); 9 | t is taken as stated.

FALSIFICATION: any assertion failing.
"""
from collections import Counter
from fractions import Fraction

from sympy import isprime, primerange

L = lambda d: 182 - d
R = lambda d: 246 + d
assert all(L(d) + R(d) == 428 for d in range(-50, 300))
c, M0 = 214, 213
assert all(L(d) == c - (32 + d) and R(d) == c + (32 + d) for d in range(-50, 300)) and M0 == c - 1
quad = lambda M, t: (M - t - 1, M - t + 1, M + t - 1, M + t + 1)
assert all(quad(M0, 32 + d) == (L(d) - 2, L(d), R(d) - 2, R(d)) for d in range(0, 150))

# the exclusion law and the 4,714 checks
P = list(primerange(5, 38))
assert sum(p * p for p in P) == 4714
checks = 0
for p in P:
    for M in range(p):
        excl = {t for t in range(p) if any(x % p == 0 for x in quad(M, t))}
        assert excl == {(s * M + e) % p for s in (1, -1) for e in (1, -1)}
        assert len(excl) == (2 if M == 0 else 3 if M in (1, p - 1) else 4)
        checks += p
assert checks == 4714
assert [[Fraction(p - k, p) for k in (2, 3, 4)] for p in (5, 7, 11, 37)] == [
    [Fraction(3, 5), Fraction(2, 5), Fraction(1, 5)], [Fraction(5, 7), Fraction(4, 7), Fraction(3, 7)],
    [Fraction(9, 11), Fraction(8, 11), Fraction(7, 11)], [Fraction(35, 37), Fraction(34, 37), Fraction(33, 37)]]

# twin centers are multiples of 6 (except 4), and the synchronized classes
centers = [n for n in range(4, 100000) if isprime(n - 1) and isprime(n + 1)]
assert centers[0] == 4 and all(n % 6 == 0 for n in centers[1:])
for M in range(3, 3000, 3):
    for t in range(9, M - 1, 9):
        if (M - t) % 6 == 0 and (M + t) % 6 == 0:
            assert t % 18 == (0 if M % 2 == 0 else 9)

# M = 213
assert M0 % 5 == 3 and {(s * M0 + e) % 5 for s in (1, -1) for e in (1, -1)} == {1, 2, 3, 4}
cands = [t for t in range(9, M0 - 1, 18) if t % 5 == 0]
assert cands == [45, 135]
assert quad(M0, 45) == (167, 169, 257, 259) and 169 == 13 ** 2 and 259 == 7 * 37
assert quad(M0, 135) == (77, 79, 347, 349) and 77 == 7 * 11
assert quad(M0, 207) == (5, 7, 419, 421) and all(isprime(x) for x in (5, 7, 419, 421)) and 207 % 18 == 9 and 207 - 32 == 175
four = [t for t in range(0, M0 - 2) if all(isprime(x) for x in quad(M0, t))]
assert four == [15, 207] and quad(M0, 15) == (197, 199, 227, 229) and 15 % 9 and [t for t in four if t >= 32] == [207]

# the census
conf = [(M, t) for M in range(1, 1001) for t in range(1, M) if M - t - 1 >= 2 and t % 9 == 0 and all(isprime(x) for x in quad(M, t))]
per = Counter(M for M, _ in conf)
assert len(conf) == 372 and len(per) == 224 and max(per.values()) == 5
assert sorted(M for M, v in per.items() if v == 5) == [825, 840, 924, 969, 975]
with_zero = [(M, 0) for M in range(1, 1001) if M - 1 >= 2 and all(isprime(x) for x in quad(M, 0))]
assert len(with_zero) == 35

# the 37 seam
for M in range(0, 37):
    for t in range(0, 37):
        if (M - t) % 37 == 0 and (M + t) % 37 == 0:
            assert M == 0 and t == 0
assert 9 * 37 == 333 and 2 * 333 == 666 and 3 * 37 == 111 and 6 * 37 == 222
first = next((M, t) for M in range(111, 10000, 111) for t in range(333, M - 1, 333) if all(isprime(x) for x in quad(M, t)))
assert first == (2664, 666) and quad(*first) == (1997, 1999, 3329, 3331) and 2664 == 24 * 111 and (1998, 3330) == (9 * 222, 15 * 222)
print("FARM 094: every line right; census 372 / 224 / 5 at 825 840 924 969 975 reproduced; inward t = 15 also works for M = 213 (not 9 | t); first seam M = 2664, t = 666")
print("all assertions passed")
