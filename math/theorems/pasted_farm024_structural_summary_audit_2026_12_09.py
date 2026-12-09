# CLASS: AUDIT
"""
Audit of the pasted "Structural Audit & Status Summary: FARM 024 & CI Record (49b4919)" (owner's message, 2026-12-09), a summary of the FARM 024 prime-curve results that adds an
exact-offset form of D, spot checks, an intra-band lemma with its five boundary pairs, a table of digital roots and residues mod 6, and a PROVEN / NOT PROVEN list.
Earlier audit of the same results: pasted_farm024_prime_curve_extension_audit_2026_12_09.py (exact rational certificate to 10^5).

RIGHT (every number re-run, mpmath 40 digits, exact counts from sympy):
  * D(x) = li(x) - pi(x) - (li(5) - 3) is the same function as the integral from 5 to x of dt / ln t - (pi(x) - 3); D(5) = 0.
  * counts: pi(10^3) - 3 = 165, pi(10^4) - 3 = 1,226, pi(10^5) - 3 = 9,589, and 9,588 gaps between the primes 7 .. 99,991.
  * step-down at 7: D(7^-) = integral from 5 to 7 = 1.1224634560 and D(7) = 0.1224634560.
  * ratios sup D / (sqrt(x) / ln x): 2.2251, 2.1130, 1.9819 (the paste's 2.2250, 2.1129, 1.9819 agree to 1e-4).
  * the lemma (two lines, for consecutive odd primes inside (e^(2k), e^(2k+2))): right; re-run on all 9,588 gaps (every pair inside a band obeys it, smallest distance from a threshold 6.1e-4).
  * the five pairs that straddle a band edge are exactly (7, 11), (53, 59), (401, 409), (2971, 2999), (22013, 22027): consecutive primes, straddling e^2, e^4, e^6, e^8, e^10 (7.389056,
    54.59815, 403.42879, 2980.95799, 22026.46579), each with D(q) > D(p) (g >= ln q); the logs 3.970, 4.078, 5.994, 6.014, 8.006, 10.00002 are right.
  * the table: digital roots 2, 5, 1 and residues mod 6 of 11, 23, 55; 967 (4, 1); 997 (7, 1); 1259 and 1277 (8, 5) with g = 18; 8597 (2, 5); 88789 (4, 1).
  * Littlewood: pi(x) - li(x) = Omega(sqrt(x) log log log x / log x) (Wikipedia "Prime number theorem", fetched 2026-12-09), so D has unbounded values of both signs and changes sign infinitely
    often; a published theorem, not proved here.

FAULTS THAT CHANGE A NUMBER OR A STATEMENT:
  1. "li(5) - 3 = 0.6345883908": it is 0.6345883100 (the paste's value is 8.1e-8 too large; typo class).
  2. "int from 7 to 11 = 1.8384" is 1.8340; "int from 53 to 59 = 1.4912" is 1.4908 (1.3324 for 401 to 409 is right, truncated from 1.33247). All three exceed 1, so the signs are right.
  3. "ln 7 = 1.946 < 4 < ln 11 = 2.398" is false (4 > ln 11); the line means ln 7 < ln 11 < 4 = g (typo class; g > ln q is what gives D(q) > D(p)).
  4. "The ratios track the known O(sqrt(x) / ln x) envelope under RH": under RH the known bound is |pi(x) - li(x)| < sqrt(x) ln x / (8 pi) for x >= 2657 (Schoenfeld; Wikipedia "Prime number theorem",
     "Prime-counting function"); O(sqrt(x) / ln x) is false by the Littlewood Omega the same summary quotes (it has the extra factor log log log x, unbounded). Three decreasing ratios do not show
     boundedness. The data satisfy the RH bound (largest ratio to it 0.9645, at x near 2657).
  5. "D(x) < 0 occurs strictly prior to the classic sign change of li(x) - pi(x)": proved only at or before. D < 0 means li - pi < 0.6346; li - pi drops by 1 at each prime and rises between, so the first
     prime with li - pi < 0.6346 after its jump is the same prime as the first with li - pi < 0 when li - pi was in [0.6346, 1) just before it; whether it comes earlier is not known (no sign change of li - pi
     has been found).
  6. "Alternation of the peak primes between 1 and 5 mod 6": every prime above 3 is 1 or 5 mod 6, so the table's residue column carries no information (forced); three values alternate by chance with
     probability 2/8 = 1/4; the 99 primes where D before a jump sets a new running maximum (7 .. 88789, ending ..., 69991, 88589, 88643, 88771, 88789) are 40 = 1 and 59 = 5 mod 6 with 46 of 98 adjacent
     pairs equal (a strict alternation has none): there is no alternation, and the OPEN item (a density of a "sign-alternating sequence of peak primes") has no object. g = 18 at (1259, 1277) is 0 mod 6 for any
     two primes in the same class mod 6, and equal digital roots (8, 8) are the same statement as g = 0 mod 9.
The summary's PROVEN items are right except that "strictly prior" (fault 5) and the offset value (fault 1) are not as written; the Littlewood item is a cited theorem.
"""
import itertools
import math

import mpmath as mp
import sympy

mp.mp.dps = 40
li5 = mp.li(5)
P = list(sympy.primerange(7, 100001))
assert len(P) == 9589

# ----------------------------------------------------------------------------- the offset and the shifted function
offset = li5 - 3
assert abs(offset - mp.mpf("0.63458831003265186439")) < mp.mpf(10) ** -19
assert abs(offset - mp.mpf("0.6345883908")) > mp.mpf("8.0e-8")                                   # fault 1
D = lambda x, count: mp.li(x) - count - offset                                                      # li(x) - pi(x) - (li(5) - 3), pi(x) = count + 3
D2 = lambda x, count: (mp.li(x) - li5) - count                                                      # integral from 5 to x - (pi(x) - 3)
for x, count in ((5, 0), (7, 1), (100, 22), (997, 165), (99991, 9589)):
    assert abs(D(x, count + 3) - D2(x, count)) < mp.mpf(10) ** -35
assert abs(D(5, 3)) < mp.mpf(10) ** -38

# ----------------------------------------------------------------------------- counts and the step at 7
for X, n in ((10 ** 3, 165), (10 ** 4, 1226), (10 ** 5, 9589)):
    assert sympy.primepi(X) - sympy.primepi(5) == n == sum(1 for p in P if p <= X)
assert len(P) - 1 == 9588
assert abs((mp.li(7) - li5) - mp.mpf("1.12246345596495420490")) < mp.mpf(10) ** -18
assert abs((mp.li(7) - li5) - 1 - mp.mpf("0.12246345596495420490")) < mp.mpf(10) ** -18

# ----------------------------------------------------------------------------- the sup values and the ratios
after = [mp.li(p) - li5 - k for k, p in enumerate(P, 1)]
before = [a + 1 for a in after]
sup = {}
for X in (10 ** 3, 10 ** 4, 10 ** 5):
    idx = [k for k, p in enumerate(P) if p < X]
    best = max(idx, key=lambda k: before[k])
    sup[X] = (before[best], P[best])
assert [sup[X][1] for X in sup] == [967, 8597, 88789]
for X, claim, ratio_claim in ((10 ** 3, "10.18625", "2.2250"), (10 ** 4, "22.94189", "2.1129"), (10 ** 5, "54.43644", "1.9819")):
    s = sup[X][0]
    assert abs(s - mp.mpf(claim)) < 6e-6
    r = s / (mp.sqrt(X) / mp.log(X))
    assert abs(r - mp.mpf(ratio_claim)) < 2e-4
assert [round(float(sup[X][0] / (mp.sqrt(X) / mp.log(X))), 4) for X in sup] == [2.2251, 2.113, 1.9819]
# the RH bound (Schoenfeld) on the data: |pi - li| < sqrt(x) ln x / (8 pi) for x >= 2657
worst = max(abs(mp.li(p) - (k + 3)) / (mp.sqrt(p) * mp.log(p) / (8 * mp.pi)) for k, p in enumerate(P, 1) if p >= 2657)
assert 0.96 < worst < 1                                                                             # fault 4: the data sit under the sqrt(x) ln x bound, not a sqrt(x) / ln x one

# ----------------------------------------------------------------------------- the lemma and the five straddling pairs
bands = straddle = 0
margin = 1e9
pairs_straddling = []
for k in range(len(P) - 1):
    p, q = P[k], P[k + 1]
    g = q - p
    assert g % 2 == 0
    lp, lq = math.log(p), math.log(q)
    j = math.floor(lp / 2)
    delta = (mp.li(q) - mp.li(p)) - 1
    if (delta > 0) != (g >= lq):
        assert False, (p, q)                                                                          # the classification g >= ln q <-> increasing (both signs, every gap)
    if (delta < 0) != (g <= lp):
        assert False, (p, q)
    if q < math.exp(2 * j + 2):                                                                       # inside the band (e^(2j), e^(2j+2))
        bands += 1
        assert (g <= 2 * j and delta < 0) or (g >= 2 * j + 2 and delta > 0)
        margin = min(margin, (lp - g) if g <= 2 * j else (g - lq))
    else:
        straddle += 1
        pairs_straddling.append((p, q, g, delta > 0, g >= lq))
assert (bands, straddle) == (9588 - 5, 5)                                                             # the five edges e^2 .. e^10 are each straddled by one pair
assert [(p, q) for p, q, *_ in pairs_straddling] == [(7, 11), (53, 59), (401, 409), (2971, 2999), (22013, 22027)]
assert all(inc_ and ge for *_, inc_, ge in pairs_straddling) and 6e-4 < margin < 7e-4
five = [(p, q) for p, q, *_ in pairs_straddling]
edges = [mp.e ** (2 * k) for k in range(1, 6)]
for (p, q), e in zip(five, edges):
    assert sympy.isprime(p) and sympy.isprime(q) and sympy.nextprime(p) == q and p < e < q and q - p >= math.log(q)
    assert mp.li(q) - mp.li(p) - 1 > 0
for e, s in zip(edges, ("7.389056", "54.59815", "403.42879", "2980.95799", "22026.46579")):
    assert abs(e - mp.mpf(s)) < mp.mpf("6e-6")
ints = {pq: mp.li(pq[1]) - mp.li(pq[0]) for pq in five}
assert round(float(ints[(7, 11)]), 4) == 1.8340 and abs(ints[(7, 11)] - mp.mpf("1.8384")) > 0.004          # fault 2
assert round(float(ints[(53, 59)]), 4) == 1.4908 and abs(ints[(53, 59)] - mp.mpf("1.4912")) > 3e-4          # fault 2
assert int(ints[(401, 409)] * 10000) / 10000 == 1.3324 and abs(ints[(401, 409)] - mp.mpf("1.3324")) < 1e-4 # right (truncated)
assert all(v > 1 for v in ints.values())
assert not (math.log(7) < 4 < math.log(11)) and math.log(11) < 4 and 6 > math.log(59) > math.log(53)       # fault 3
for p, s in ((53, "3.970"), (59, "4.078"), (401, "5.994"), (409, "6.014"), (2999, "8.006"), (22027, "10.00002")):
    assert abs(math.log(p) - float(s)) <= 0.5 * 10 ** -(len(s.split('.')[1]))                     # right to the decimals printed

# ----------------------------------------------------------------------------- the table: digital roots and residues
dr = lambda n: 1 + (n - 1) % 9
table = {11: (2, 5), 23: (5, 5), 55: (1, 1), 967: (4, 1), 997: (7, 1), 1259: (8, 5), 1277: (8, 5), 8597: (2, 5), 88789: (4, 1)}
assert all((dr(n), n % 6) == v for n, v in table.items())
assert 1277 - 1259 == 18 == 2 * 3 ** 2 and 18 % 9 == 0 and 18 % 6 == 0
assert all((q - p) % 6 == 0 for p, q in zip(P, P[1:]) if p % 6 == q % 6)                           # forced: same class mod 6 => g = 0 mod 6
assert all(p % 6 in (1, 5) for p in P)                                                             # forced: the residue column carries no information (fault 6)
alternating = sum(1 for pat in itertools.product((1, 5), repeat=3) if pat[0] != pat[1] != pat[2])
assert alternating == 2 and alternating / 8 == 0.25
records, best = [], mp.mpf(-1)
for k, p in enumerate(P):
    if before[k] > best:
        best = before[k]
        records.append(p)
res = [p % 6 for p in records]
assert len(records) == 99 and records[-4:] == [88589, 88643, 88771, 88789]
assert (res.count(1), res.count(5)) == (40, 59) and sum(1 for a, b in zip(res, res[1:]) if a == b) == 46
assert 967 in records and 8597 in records and 88789 in records

# ----------------------------------------------------------------------------- the sign claim (fault 5), as logic checked on a toy model of the jumps
# li - pi falls by exactly 1 at a prime and rises between primes. If the value just before the first prime that takes it below c = 0.6346 is v, then v >= c and v - 1 < c,
# and it is the same prime that first takes it below 0 exactly when v < 1. Both cases occur for some v in [c, c + 1), so "strictly prior" needs data the problem does not give.
c = float(offset)
for v, same_prime in ((0.7, True), (0.99, True), (1.0, False), (1.5, False), (1.63, False)):
    first_below_c = v >= c and v - 1 < c
    first_below_0 = v - 1 < 0
    assert first_below_c and (first_below_0 == same_prime)
print("offset", mp.nstr(offset, 12), "| ratios", [round(float(sup[X][0] / (mp.sqrt(X) / mp.log(X))), 4) for X in sup], "| five straddling pairs", five,
      "| record primes", len(records), "residues mod 6 (1, 5):", (res.count(1), res.count(5)), "| RH-bound ratio", round(float(worst), 4))
print("all assertions passed")
