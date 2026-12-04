# CLASS: AUDIT
"""
Pasted table (2026-12-04): m | phi | lambda | ord_m(2) | lambda/ord for m = 9, 37, 73, 81, 333, 2701, 2997, the CRT
factorizations, the local orders, and "2^9-512 identity: 1". Every entry RIGHT (re-run below):
    9: 6 6 6 1 | 37: 36 36 36 1 | 73: 72 72 9 8 | 81: 54 54 54 1 | 333: 216 36 36 1 | 2701: 2592 72 36 2 | 2997: 1944 108 108 1
    333 = 3^2 x 37, 2701 = 37 x 73, 2997 = 3^4 x 37; local orders 2701: 36 (by 37), 9 (by 73); 2997: 54 (by 81), 36 (by 37).
    "2^9-512 identity: 1": 2^9 = 512 = 7 x 73 + 1, so 2^9 leaves 1 by 73 (the 1), and 2^3 = 8 does not -- ord_73(2) = 9.

BUILT ON THE REPO:
  The half-way power splits each composite modulus (the harvest's class-of-1 witness, harvest_built_on_owner_work_2026_12_04.py):
    2701: 2^18 = 147 = (-1 by 37, 1 by 73): gcd(146, 2701) = 73, gcd(148, 2701) = 37.
    333:  2^18 = 73  = (1 by 9, -1 by 37):  gcd(72, 333) = 9,   gcd(74, 333) = 37.
          73^2 = 5329 = 16 x 333 + 1: the owner's mirror prime 73 is the square root of 1 by 333 that doubling reaches at
          step 18 -- the element of order 2 in H = <10, 64> = {1, 10, 64, 73, 100, 307} (the Michael-prime group,
          records/HANDOFF_UNIFIED_2026_12_02.md section 8.2).
    2997: 2^54 = 406 = (1 by 81, -1 by 37): gcd(405, 2997) = 81, gcd(407, 2997) = 37; 407 = 11 x 37 is in the 37p family.
  In each case the split comes from the local halves differing (+1 on one prime, -1 on the other); by 37 the half-way
  power is always -1 because 2 has full order 36 there (2 is a primitive root by 37).
  ord_73(2) = 9 with lambda/ord = 8: doubling by 73 has eight 9-cycles (section 8.6 of the handoff, base 74). 2^9 - 1 = 511 =
  7 x 73 is the ledger's t465 total "segments over 0..8 folds = 511 = 7 x 73" (records/RUNNING_LEDGER_t387_t985_as_given.md):
  the same 511 is why 73 has order 9.
  ord_9(2) = 6 is the owner's doubling chain 1 -> 2 -> 4 -> 8 -> 7 -> 5.
  Square classes (harvest): Q(333) = 54, Q(2701) = 648, Q(2997) = 1944/4 = 486.

FALSIFICATION: any assertion failing.
"""
from math import gcd

from sympy import factorint, n_order, totient
from sympy.functions.combinatorial.numbers import reduced_totient

TABLE = {9: (6, 6, 6, 1), 37: (36, 36, 36, 1), 73: (72, 72, 9, 8), 81: (54, 54, 54, 1), 333: (216, 36, 36, 1),
         2701: (2592, 72, 36, 2), 2997: (1944, 108, 108, 1)}
for m, (ph, lam, o, r) in TABLE.items():
    assert (totient(m), reduced_totient(m), n_order(2, m)) == (ph, lam, o) and lam // o == r and lam % o == 0
assert {m: factorint(m) for m in (333, 2701, 2997)} == {333: {3: 2, 37: 1}, 2701: {37: 1, 73: 1}, 2997: {3: 4, 37: 1}}
assert (n_order(2, 37), n_order(2, 73), n_order(2, 81)) == (36, 9, 54)
assert 2 ** 9 == 512 == 7 * 73 + 1 and pow(2, 3, 73) == 8 and 2 ** 9 - 1 == 511 == 7 * 73

for m, half, x, res, g in ((2701, 18, 147, {37: 36, 73: 1}, (73, 37)), (333, 18, 73, {9: 1, 37: 36}, (9, 37)),
                           (2997, 54, 406, {81: 1, 37: 36}, (81, 37))):
    assert pow(2, half, m) == x and x * x % m == 1 and x not in (1, m - 1)
    assert {p: x % p for p in res} == res and (gcd(x - 1, m), gcd(x + 1, m)) == g
assert 73 * 73 == 5329 == 16 * 333 + 1
H = {1}
for _ in range(10):
    H = {h * k % 333 for h in H for k in (1, 10, 64)}
assert H == {1, 10, 64, 73, 100, 307} and 73 * 73 % 333 == 1
assert 407 == 11 * 37 and 405 == 5 * 81
assert [pow(2, k, 9) for k in range(6)] == [1, 2, 4, 8, 7, 5]
assert [totient(m) // 4 for m in (333, 2701, 2997)] == [54, 648, 486]

if __name__ == "__main__":
    print("table right; 2^18 = 147 by 2701, 2^18 = 73 by 333 (73^2 = 1 by 333), 2^54 = 406 by 2997 -- each splits its modulus")
