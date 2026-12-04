# CLASS: AUDIT
"""
Pasted (2026-12-04): the chance that two numbers are coprime as a product over primes -- 8 = 2 x 2 x 2 and 15 = 3 x 5
share nothing; 8 and 12 share 2; a prime p divides both with chance 1/p^2, so it misses with 1 - 1/p^2 (3/4, 8/9, 24/25);
the brackets multiply (divisibility by different primes is independent); the partial products 0.75, 0.67, 0.64, 0.63
settle toward one number; these are Euler's brackets 1/(1 - 1/p) (whose product is 1 + 1/2 + 1/3 + ..., why the primes
never end) flipped and squared. Every line RIGHT (checked below). The number it settles on is
    prod (1 - 1/p^2) = 1 / zeta(2) = 6 / pi^2 = 0.6079271...      (Euler, zeta(2) = pi^2/6).

BUILT ON THE REPO:
  The grid 1..9: 55 of the 81 ordered pairs are coprime (0.679). 1..37: 863 of 37^2 = 1369 (0.630). 1..100: 6,087 of
    10,000. 1..1000: 608,383 of 10^6 (0.6084) -> 6/pi^2.
  The bracket for 37 is 1368/1369: 1369 = 37^2 is the p = q modulus of the harvest (666 square classes) and 1368 = 37^2 - 1
    is the factor in the F37 rank-one count (37^2 - 1)(37 + 1) = 51,984 (harvest_built_on_owner_work_2026_12_04.py).
    The product through 37 is 0.611259.
  The numerators p^2 - 1 = (p - 1)(p + 1) are the two neighbours of p multiplied: 3, 8, 24, 48, 120, 168, 288, 360, 528, ...
    For p >= 5 one neighbour is a multiple of 4 and one of 3, so 24 | p^2 - 1 and the root is 3, 6 or 9 -- the same reason
    the owner's ledger gives for twin centres being multiples of 6 (records/RUNNING_LEDGER_t387_t985_as_given.md,
    statement 9).
  Archimedes' 96-gon bounds 3 10/71 < pi < 3 1/7 (ancient_sources_check_2026_11_29.py) pin the limit:
    0.60744 < 6/pi^2 < 0.60822.
  Euler's bracket product diverging is the primes never ending; Euclid's route (IX.20, 2 x 3 x 5 x 7 x 11 x 13 + 1 =
    30031 = 59 x 509) is in ancient_sources_check_2026_11_29.py.
  The same product is the density of squarefree numbers; 37^2 = 1369 is the first non-squarefree number of the 37 family.

FALSIFICATION: any assertion failing.
"""
from fractions import Fraction as F
from math import gcd, pi

from sympy import factorint, primerange

assert factorint(8) == {2: 3} and factorint(15) == {3: 1, 5: 1} and gcd(8, 15) == 1 and gcd(8, 12) == 4
assert [F(p * p - 1, p * p) for p in (2, 3, 5)] == [F(3, 4), F(8, 9), F(24, 25)]
prod, partial = F(1), []
for p in primerange(2, 50):
    prod *= F(p * p - 1, p * p)
    partial.append(float(prod))
assert [round(x, 2) for x in partial[:4]] == [0.75, 0.67, 0.64, 0.63]
assert all(a > b for a, b in zip(partial, partial[1:])) and partial[-1] > 6 / pi ** 2
# independence of divisibility by 2 and 3 on a full period of 6 x 6 pairs
pairs = [(a, b) for a in range(36) for b in range(36)]
assert sum(1 for a, b in pairs if a % 2 == 0 == b % 2 and a % 3 == 0 == b % 3) * 36 == sum(1 for a, b in pairs if a % 6 == 0 == b % 6) * 36
assert F(sum(1 for a, b in pairs if not (a % 2 == 0 == b % 2) and not (a % 3 == 0 == b % 3)), len(pairs)) == F(3, 4) * F(8, 9)

cop = lambda N: sum(1 for a in range(1, N + 1) for b in range(1, N + 1) if gcd(a, b) == 1)
assert (cop(9), cop(37), cop(100)) == (55, 863, 6087)
assert abs(cop(1000) / 10 ** 6 - 6 / pi ** 2) < 5e-4 and cop(1000) == 608383
p37 = F(1)
for p in primerange(2, 38):
    p37 *= F(p * p - 1, p * p)
assert round(float(p37), 6) == 0.611259 and 37 ** 2 - 1 == 1368 and (37 ** 2 - 1) * 38 == 51984
assert all((p * p - 1) % 24 == 0 and (p * p - 1) % 9 in (0, 3, 6) for p in primerange(5, 10000))
assert F(6) / F(22, 7) ** 2 < F(6) / F(int(pi * 10 ** 12), 10 ** 12) ** 2 < F(6) / F(223, 71) ** 2
assert 2 * 3 * 5 * 7 * 11 * 13 + 1 == 30031 == 59 * 509

if __name__ == "__main__":
    print(f"0.75, 0.67, 0.64, 0.63 -> 6/pi^2 = {6 / pi ** 2:.7f}; grid 1..9: 55/81; 1..1000: 608,383; bracket at 37 = 1368/1369")
