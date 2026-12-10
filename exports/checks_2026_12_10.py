# Michael Warren Song -- checks of the results of 2026-12-10, plain Python 3, standard library only.
# Run anywhere: python3 checks_2026_12_10.py   (prints PASS / FAIL per claim, then ALL PASS or SOME CHECKS FAILED)
import cmath
import math
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product

FAILS = []


def check(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok:
        FAILS.append(name)


def sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return s


N = 10 ** 6
IS = sieve(N)
PR = [i for i in range(N + 1) if IS[i]]
isprime = lambda n: n >= 2 and (IS[n] if n <= N else all(n % p for p in PR if p * p <= n))


def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for q, e in factor(n).items():
        ds = [d * q ** i for d in ds for i in range(e + 1)]
    return sorted(ds)


# 1. abccba: 37 divides it exactly when a + c = 2b
T = [(a, b, c) for a in range(10) for b in range(10) for c in range(10)]
p6 = lambda a, b, c: 100001 * a + 10010 * b + 1100 * c
check("abccba = 37(2703a + 270b + 30c) - 10(a + c - 2b)", all(p6(a, b, c) == 37 * (2703 * a + 270 * b + 30 * c) - 10 * (a + c - 2 * b) for a, b, c in T))
check("37 | abccba iff a + c = 2b, all 1000 triples", all((p6(*t) % 37 == 0) == (t[0] + t[2] == 2 * t[1]) for t in T))
check("50 of the 1000 forms, 45 of the 900 six-digit palindromes", sum(p6(*t) % 37 == 0 for t in T) == 50 and sum(p6(*t) % 37 == 0 for t in T if t[0]) == 45)

# 2. M = [[2, 4], [6, 8]]
mul = lambda A, B, m: [[sum(A[i][k] * B[k][j] for k in range(2)) % m for j in range(2)] for i in range(2)]
M = [[2, 4], [6, 8]]
X, order = [row[:] for row in M], 1
while X != [[1, 0], [0, 1]]:
    X, order = mul(X, M, 9), order + 1
check("det M = -8, trace 10; x^2 - 10x - 8 is x^2 + 2 mod 10 and x^2 - x + 1 mod 9", 2 * 8 - 4 * 6 == -8 and [1 % 10, -10 % 10, -8 % 10] == [1, 0, 2] and [-10 % 9, -8 % 9] == [8, 1])
check("M has order 6 mod 9 (M^3 = -I)", order == 6 and mul(mul(M, M, 9), M, 9) == [[8, 0], [0, 8]])

# 3. HARVEST 051: primes mod 37, the 666-edge energy and the characters
X5 = 10 ** 5
cnt = Counter(p % 37 for p in PR if p <= X5)
pi = sum(cnt.values())
f = [Fraction(0)] + [cnt[r] - Fraction(pi - 1, 36) for r in range(1, 37)]
S2 = sum(v * v for v in f)
check("sum f_r = 0 and the 666 edges give 37 sum f_r^2 (any six layers)", sum(f) == 0 and sum((f[a] - f[b]) ** 2 for a, b in combinations(range(37), 2)) == 37 * S2 and math.comb(37, 2) == 666)
dlog = {pow(2, j, 37): j for j in range(36)}
P = [sum(cmath.exp(2j * math.pi * k * dlog[r] / 36) * cnt[r] for r in range(1, 37)) for k in range(1, 36)]
check("sum f_r^2 = (1/36) sum over the 35 nonprincipal characters |P_chi|^2", abs(sum(abs(z) ** 2 for z in P) - 36 * float(S2)) < 1e-6 * 36 * float(S2))
check("Eisenstein: 13 = 4^2 - 4 + 1, 37 = 7^2 - 21 + 9 split; Q(sqrt(-3)) has 2 inert, 3 ramified", 16 - 4 + 1 == 13 and 49 - 21 + 9 == 37 and (-3) % 8 == 5)

# 4. FARM 070: decimal blocks
s = lambda n: sum(map(int, str(n)))
F70 = lambda t: sum(s(10 * t + k) for k in range(10))
check("F(t) = 10t + 45 for t = 0..9 (45, 55, ..., 135)", [F70(t) for t in range(10)] == [10 * t + 45 for t in range(10)])
check("in general F(t) = 10 s(t) + 45 (90..99 gives 135, 100..109 gives 55)", all(F70(t) == 10 * s(t) + 45 for t in range(3000)) and (F70(9), F70(10)) == (135, 55))
check("14 + 41 = ... = 27 + 28 = 55, sum 14..41 = 770; 5 + 6 + 9 + 11 + 20 = 51", sum(range(14, 42)) == 770 and 5 + 6 + 9 + 11 + 20 == 51)

# 5. Erdos-Straus over 1, 121, 169, 289, 361, 529 mod 840, p <= 10^6
SQ = sorted({r * r % 840 for r in range(840) if math.gcd(r, 840) == 1})
TG = [p for p in PR if p % 840 in SQ]


def unit_pairs(c, x):
    return [((d + x) // c, (x * x // d + x) // c) for d in divisors(x * x) if d <= x and (d + x) % c == 0 and (x * x // d + x) % c == 0]


hist, rec = Counter(), {}
for p in TG:
    k = 0
    while True:
        x = -(-p // 4) + k
        pr = unit_pairs(4 * x - p, x)
        if pr:
            break
        k += 1
    m_, n_ = pr[0]
    rec[p] = (x, p * m_, p * n_, k)
    hist[k] += 1
check("six classes = squares of units mod 840; 2370 primes", SQ == [1, 121, 169, 289, 361, 529] and len(TG) == 2370)
check("offset histogram 861 520 584 131 113 96 8 33 4 9 1 3 2 2 2 1", [hist[k] for k in range(16)] == [861, 520, 584, 131, 113, 96, 8, 33, 4, 9, 1, 3, 2, 2, 2, 1])
check("deepest 87481: 4/87481 = 1/21886 + 1/30880793 + 1/1914609166", rec[87481] == (21886, 30880793, 1914609166, 15) and Fraction(4, 87481) == Fraction(1, 21886) + Fraction(1, 30880793) + Fraction(1, 1914609166))
check("any split: 87481 already splits at offset 7 (4/87481 = 1/21878 + 1/61739716 + 1/5401052095396)", Fraction(4, 87481) == Fraction(1, 21878) + Fraction(1, 61739716) + Fraction(1, 5401052095396))

# 6. FARM 094: double twins
q4 = lambda M_, t: (M_ - t - 1, M_ - t + 1, M_ + t - 1, M_ + t + 1)
check("M = 213: t = 207 gives 5, 7, 419, 421; outward it is the only one; inward t = 15 gives 197, 199, 227, 229",
      [t for t in range(0, 211) if all(isprime(v) for v in q4(213, t))] == [15, 207])
conf = [(M_, t) for M_ in range(1, 1001) for t in range(9, M_ - 1, 9) if all(isprime(v) for v in q4(M_, t))]
per = Counter(M_ for M_, _ in conf)
check("census M <= 1000, 9 | t: 372 configurations, 224 midpoints, max 5 at 825 840 924 969 975",
      len(conf) == 372 and len(per) == 224 and sorted(M_ for M_, v in per.items() if v == 5) == [825, 840, 924, 969, 975])
check("first 37-seam configuration: M = 2664, t = 666 -> 1997, 1999, 3329, 3331",
      next((M_, t) for M_ in range(111, 10000, 111) for t in range(333, M_ - 1, 333) if all(isprime(v) for v in q4(M_, t))) == (2664, 666))

# 7. the closure 3(alpha a + b) = a (mod m)
ok = True
for m in range(1, 31):
    for al in range(m):
        Sm = {(a, b) for a in range(m) for b in range(m) if (3 * (al * a + b) - a) % m == 0}
        ok &= len(Sm) == m and Sm == {((3 * t) % m, ((1 - 3 * al) * t) % m) for t in range(m)}
        ok &= sum(1 for a in range(m) if (a, a) in Sm) == math.gcd(3 * al + 2, m)
check("closure: m solutions, multiples of (3, 1 - 3 alpha), gcd(3 alpha + 2, m) diagonal points (m <= 30, all alpha)", ok)
check("closure examples: 3x51 = 153 -> 5, 3x136 = 408 -> 1, 3x1024 = 3072 -> 1 (mod 37); 90009, 930009 -> 3 (mod 21)",
      (153 % 37, 408 % 37, 3072 % 37, 90009 % 21, 930009 % 21) == (5, 1, 1, 3, 3))
check("base 10 never collapses mod 37: weights {1, 10, 26}, collapse weights 25 and 24 outside",
      {pow(10, w, 37) for w in range(3)} == {1, 10, 26} and pow(3, -1, 37) == 25 and (-50) % 37 == 24)

# 8. the 64-state JSON: triangle i + j + k = 2, S3 on the axes
cells = [(i, j, 2 - i - j) for i in range(3) for j in range(3 - i)]
pos = {c: n for n, c in enumerate(cells)}
act = lambda pm, x: int("".join(dict((pos[tuple(c[pm[q]] for q in range(3))], format(x, "06b")[n]) for n, c in enumerate(cells))[k] for k in range(6)), 2)
G = list(permutations(range(3)))
fixed = [sum(act(g, x) == x for x in range(64)) for g in G]
fixedc = [sum(63 - act(g, x) == x for x in range(64)) for g in G]
check("axis fixed counts 64 16 16 4 4 16; 20 orbits; complement fixes nothing; 10 orbits with complement", fixed == [64, 16, 16, 4, 4, 16] and sum(fixed) // 6 == 20 and fixedc == [0] * 6 and (sum(fixed) + sum(fixedc)) // 12 == 10)

# 9. p36: CRT-333 cells
A9 = {pow(2, i, 9): i for i in range(6)}
B37 = {pow(2, i, 37): i for i in range(36)}
U = [x for x in range(333) if math.gcd(x, 333) == 1]
co = lambda x: ((B37[x % 37] - A9[x % 9]) % 6, B37[x % 37] % 4)
check("216 units mod 333 in 24 cells of 9; coord is a homomorphism", Counter(map(co, U)) == Counter({c: 9 for c in product(range(6), range(4))})
      and all(co(x * y % 333) == ((co(x)[0] + co(y)[0]) % 6, (co(x)[1] + co(y)[1]) % 4) for x in U for y in U))
check("78,498 primes to 10^6, 78,496 in cells", len(PR) == 78498 and sum(1 for p in PR if 333 % p) == 78496)

# 10. FARM 059 algebra
check("A + B + C = 16, 2A + B = 12 -> C - B = 3A - 8 = 1 mod 3; (3, 6, 7); 10 x 28 x 3 = 840",
      all((a + 4) - (12 - 2 * a) == 3 * a - 8 and (3 * a - 8) % 3 == 1 for a in range(7)) and 10 * 28 * 3 == 840)

print("ALL PASS" if not FAILS else "SOME CHECKS FAILED: " + "; ".join(FAILS))
