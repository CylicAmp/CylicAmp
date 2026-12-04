# CLASS: AUDIT
"""
The owner's EGOR growth rule (P03, 2026-12-04): each step n -> n + 1 adds one unit, which is g(n) = 100/n % of what is there;
three observation surfaces S- = n - 1, S0 = n, S+ = n + 1, relative (1 - 1/n, 1, 1 + 1/n); the cumulative product
prod_{n=1}^{N} (1 + 1/n) = N + 1. Every line RIGHT: the table 100%, 50%, 33.33..%, 25%, 20%, 16.66..%, 14.285714..%, 12.5%,
11.11..%, 10%, and 1% at 100 -> 101; the surfaces; the telescoping product. Re-run here exactly for n = 1..10,000 with four
checks per step (40,000), the same counts as the run.

BUILT ON THE REPO:
  This is the owner's step-share chart (records/RUNNING_LEDGER_t387_t985_as_given.md, t398-t405): n -> n + 1 adds 1/n of the
    start and 1/(n + 1) of the end, and each step's share of its end is the next step's share of its start. The 1..8 rates are
    also in the November 17 handoff, section 5.4 ("100/n %"), and the full-then-half runs k, 2k, 3k are its first two steps
    (+100%, +50%).
  The three surfaces (n - 1, n, n + 1) are the owner's equilibrium triple: (n - 1, n, n + 1) -> (n, n, n), sum 3n kept, and
    nnn = 111n = 37 x 3n (theorem_435_equilibrium_projection_grid.py). Relative to S0 the outer surfaces average to 1.
  The outer surfaces multiplied: (1 - 1/n)(1 + 1/n) = 1 - 1/n^2 -- the bracket of the coprime product. Over every n >= 2 it
    telescopes to (N + 1)/(2N) -> 1/2; over the primes it is 6/pi^2 (pasted_coprime_probability_built_2026_12_04.py).
  Sum against product: the shares 1/n add up without bound (Euler's harmonic series, why the primes never end), while the
    growth factors multiply to exactly N + 1; ln(N + 1) = sum ln(1 + 1/n).

FALSIFICATION: any assertion failing.
"""
from fractions import Fraction as F
from math import log

TABLE = {1: "100", 2: "50", 3: "33.333", 4: "25", 5: "20", 6: "16.666", 7: "14.285714", 8: "12.5", 9: "11.111", 10: "10",
         100: "1"}
for n, txt in TABLE.items():
    g = F(100, n)
    assert str(float(g)).startswith(txt.rstrip("0").rstrip(".") if "." in txt else txt)
checks, prod, prod2 = 0, F(1), F(1)
for n in range(1, 10001):
    g = F(100, n)
    assert (n + 1 - n) / F(n) * 100 == g; checks += 1                                        # one unit = 100/n %
    lo, mid, hi = F(n - 1, n), F(1), F(n + 1, n)
    assert (lo, hi) == (1 - F(1, n), 1 + F(1, n)) and lo + mid + hi == 3; checks += 1        # surfaces, average 1
    prod *= 1 + F(1, n)
    assert prod == n + 1; checks += 1                                                         # telescoping
    assert F(1, n + 1) == F(100, n + 1) / 100; checks += 1                                    # end share = next start share
    if n >= 2:
        prod2 *= (1 - F(1, n)) * (1 + F(1, n))
assert checks == 40000 and prod2 == F(10001, 20000)
assert all(((n - 1) + n + (n + 1)) == 3 * n and 111 * n == 37 * 3 * n for n in range(1, 10))
assert abs(sum(log(1 + 1 / n) for n in range(1, 10001)) - log(10001)) < 1e-9

if __name__ == "__main__":
    print("growth rule right: g(n) = 100/n %, surfaces (1 - 1/n, 1, 1 + 1/n), prod (1 + 1/n) = N + 1; 40,000 checks")
