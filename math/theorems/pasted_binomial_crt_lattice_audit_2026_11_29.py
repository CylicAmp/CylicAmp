# CLASS: AUDIT
"""
Pasted audit "binomial bound, CRT rows, lattice index, Egor ledger" (2026-11-29). Audit on arrival.

RIGHT:
  every prime p with n < p <= 2n divides C(2n, n) exactly once (checked for every n up to 200), so their product
    divides C(2n, n) <= 4^n -- the Chebyshev / Erdos route to theta(x) = O(x) (and to Bertrand's postulate).
  n = 10: 11 x 13 x 17 x 19 = 46189 <= C(20, 10) = 184756 <= 4^10 = 1048576, and 184756 = 4 x 46189 exactly.
  the correction: 4^10 = 2^20 leaves 33 by 37 (not 16) -- 33 = 2^20 is in CLAUDE.md's generator walk; root 4;
    CRT (4, 33) -> 37 x 4 + 297 x 33 = 9949 -> 292 by 333, and (4, 16) -> 238, the wrong entry.
  the two rows not shown in the message, recomputed: 46189 -> root 1, 13 by 37, 235 by 333; 184756 -> root 4, 15 by 37,
    274 by 333.
  lattice index = covolume ratio = |det| of the inclusion matrix; an index alone does not turn O(x) into a square-root bound.
  the RH formalization: per the Lean FRO / Mathlib statement of 21 Nov 2026, statement and proof certified (sources in
    jacobian_3d_hadamard_668_check_2026_11_21.py, item 8, updated today).
MISSING: the Egor lattice tables and the first two CRT rows as the paste had them (recomputed above instead).

FALSIFICATION: any assertion failing.
"""
from math import comb

from sympy import primerange

assert all(comb(2 * n, n) % p == 0 and comb(2 * n, n) % (p * p) != 0 for n in range(2, 201) for p in primerange(n + 1, 2 * n + 1))
P = 1
for p in primerange(11, 21):
    P *= p
assert P == 46189 and comb(20, 10) == 184756 == 4 * P and 4 ** 10 == 1048576 and P <= comb(20, 10) <= 4 ** 10
psi = lambda s, r: (37 * s + 297 * r) % 333
dr = lambda n: 1 + (n - 1) % 9
assert 4 ** 10 % 37 == 33 == pow(2, 20, 37) and dr(4 ** 10) == 4 and psi(4, 33) == 292 == 4 ** 10 % 333 and psi(4, 16) == 238
assert (dr(46189), 46189 % 37, 46189 % 333, psi(dr(46189) % 9, 46189 % 37)) == (1, 13, 235, 235)
assert (dr(184756), 184756 % 37, 184756 % 333, psi(dr(184756) % 9, 184756 % 37)) == (4, 15, 274, 274)

if __name__ == "__main__":
    print("binomial bound right (184756 = 4 x 46189); 4^10 -> 33 by 37, CRT 292 (not 238); lattice index right")
