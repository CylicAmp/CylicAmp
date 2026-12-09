# CLASS: AUDIT
"""
Audit of the owner's pasted file "Exact rational certificate for the anchored logarithmic-integral envelope" (2026-12-09; the message is the file and nothing else,
kept unchanged in records/pasted_log_integral_envelope_certificate_as_given_2026_12_09.py; the CSV it writes is records/harvest021_prime_curve.csv).

WHAT IT CLAIMS (its own output): with L(x) = integral from 5 to x of dt / ln t and pi(x) - 3 = the number of primes in (5, x],
      L(x) - 11 < pi(x) - 3 <= L(x)   for every real x in [5, 1000],   L(1000) in [173.94537960375, 174.0049608175],   largest upper bound at a jump 10.2161.
HOW: ln of a rational by the series 2 atanh z with 12 terms and a geometric tail bound (z = (x - 1) / (x + 1) after halving x below 2, ln 2 from z = 1/3); 1/ln t is
decreasing, so on a grid of step 1/8 the right-endpoint sum is a lower sum and the left-endpoint sum an upper sum; every 1/ln value is rounded outward at scale 10^8;
D(x) = L(x) - (pi(x) - 3) rises between primes and drops by 1 at each prime, so its least value on [p, next prime) is at p (after the jump) and its sup at the
next prime (before the jump): the file asserts "lower sum at p > count" and "upper sum at p < count - 1 + 11" at the 165 primes 7..997 and at x = 1000.

RIGHT (re-run, and against an independent reference):
  * the file runs (1.8 s) and passes its own assertions; the output lines are exactly those above.
  * the series bounds bracket ln x at all 7,961 grid points j / 8 (j = 40..8000) to 50 digits (mpmath); the rounded reciprocal bounds bracket 10^8 / ln x at all of them.
  * the true L (mpmath li(x) - li(5), li(5) = 3.634588310032652) lies inside the certified bracket at all 165 primes (bracket widths 0.01343 to 0.05957).
  * D at the jumps, exactly: least value after a jump 0.1224634559649542 at p = 7; sup before a jump 10.186254337466002 at p = 967; D(1000) = 8.975069680119575;
    D(5) = 0. So the band is 0 <= D < 10.18626, and 11 is the least integer constant (10 fails at p = 967). The paste's 10.2161 (exactly 8172880913 / 800000000; its float print 10.216101141249993 differs by 7e-15) is an upper bound on that 10.18626.
  * a brute-force grid of 995,001 real x (step 0.001, double precision) gives max D = 10.186109, min D = 0, inside the band.
No fault in the file changes a number.

WHAT IT ADDS: a proof, by exact rational arithmetic, that the anchored band holds on [5, 1000]; the sharp values are above. It certifies nothing outside [5, 1000]
(the grid, the prime list and the constant 11 are for that range) and says nothing about the sign of li(x) - pi(x) at larger x.

NULL-CONTROL (the harness and my checks can fail): six mutants of the paste's text. Constant 11 -> 10 and the lower-sum test shifted by 1 are refused by the paste's own
assertions (at p = 967 and p = 7). Right sum used as the upper sum, left sum as the lower sum, the series tail dropped, and the upper rounding made a floor are NOT refused by
the paste's assertions (they only compare sums with counts) but are caught by the bracket checks here (true L outside the bracket; ln x or 10^8 / ln x outside its bounds).
"""
import bisect
import csv
import importlib.util
import math
import pathlib
import sys
import types
from fractions import Fraction as Q

import mpmath as mp
import numpy as np
import sympy
from scipy.special import expi

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = (ROOT / "records" / "pasted_log_integral_envelope_certificate_as_given_2026_12_09.py").read_text()
mp.mp.dps = 50


def load(text, name):
    mod = types.ModuleType(name)
    mod.__file__ = str(ROOT / "records" / "pasted_log_integral_envelope_certificate_as_given_2026_12_09.py")
    sys.modules[name] = mod
    exec(compile(text, name, "exec"), mod.__dict__)
    return mod


def bracket_failures(mod):
    """Independent checks of a loaded certificate module: (grid points where the ln or 10^8/ln bounds miss the truth, primes where the true L is outside the bracket)."""
    H, S = mod.H, mod.S
    grid_bad = 0
    for j in range(5 * H, 1000 * H + 1):
        x = Q(j, H)
        lo, hi = mod.log_bounds(x)
        ln = mp.log(mp.mpf(j) / H)
        if not (mp.mpf(lo.numerator) / lo.denominator <= ln <= mp.mpf(hi.numerator) / hi.denominator):
            grid_bad += 1
            continue
        rl, ru = mod.reciprocal_bounds(x)
        inv = S / ln
        if not (rl <= inv <= ru):
            grid_bad += 1
    rows, end = mod.certify()
    li5 = mp.li(5)
    row_bad = 0
    for p, count, lo, hi, den in rows:
        true = mp.li(p) - li5
        if not (mp.mpf(lo) / den <= true <= mp.mpf(hi) / den):
            row_bad += 1
    return grid_bad, row_bad


# ----------------------------------------------------------------------------- the paste as given
GIVEN = load(SRC, "log_integral_as_given")
rows, end = GIVEN.certify()
assert len(rows) == 165 and end[2] == 8 * 10 ** 8
low_end, high_end, den = end
assert round(float(low_end / den), 11) == 173.94537960375 and round(float(high_end / den), 10) == 174.0049608175
deficit = max(1 + Q(r[3], r[4]) - r[1] for r in rows)
assert abs(float(deficit) - 10.216101141249993) < 1e-12          # the paste prints this with float arithmetic; exact value 10.21610114125
csv_rows = list(csv.DictReader(open(ROOT / "records" / "harvest021_prime_curve.csv")))
assert len(csv_rows) == 165 and [(int(c["prime"]), int(c["count"]), int(c["L_lower_numerator"]), int(c["L_upper_numerator"]), int(c["common_denominator"]))
                                for c in csv_rows] == [tuple(r) for r in rows]
primes = list(sympy.primerange(7, 1000))
assert len(primes) == 165 and [r[0] for r in rows] == primes and [r[1] for r in rows] == list(range(1, 166))

grid_bad, row_bad = bracket_failures(GIVEN)
assert (grid_bad, row_bad) == (0, 0)
widths = [mp.mpf(r[3] - r[2]) / r[4] for r in rows]
assert 0.0134 < min(widths) < 0.0135 and 0.0595 < max(widths) < 0.0596

# the exact extremes of D(x) = L(x) - (pi(x) - 3)
li5 = mp.li(5)
L = lambda x: mp.li(x) - li5
after = [L(p) - k for k, p in enumerate(primes, 1)]
before = [L(p) - (k - 1) for k, p in enumerate(primes, 1)]
assert abs(li5 - mp.mpf("3.63458831003265186439")) < mp.mpf(10) ** -18
assert min(after) == after[0] and abs(after[0] - mp.mpf("0.12246345596495420490")) < mp.mpf(10) ** -18 and primes[0] == 7
i_sup = max(range(165), key=lambda i: before[i])
assert primes[i_sup] == 967 and abs(before[i_sup] - mp.mpf("10.18625433746600216789")) < mp.mpf(10) ** -18
assert abs(L(1000) - 165 - mp.mpf("8.97506968011957482325")) < mp.mpf(10) ** -18 and before[i_sup] > 10 and before[i_sup] < float(deficit) < 11
assert abs(L(1000) - mp.mpf("173.97506968011957482325")) < mp.mpf(10) ** -18 and float(low_end / den) < 173.97506968 < float(high_end / den)
# D rises between primes and drops by exactly 1 at each prime, so the values above are the extremes (check: L is increasing)
assert all(L(primes[i + 1]) > L(primes[i]) for i in range(164))

# brute force on a real grid (double precision li through the exponential integral)
xs = np.linspace(5, 1000, 995001)
cnt = np.searchsorted(np.array(primes), xs, side="right")
D = expi(np.log(xs)) - float(li5) - cnt
assert abs(D.max() - 10.186108865950189) < 1e-9 and D.min() > -1e-9 and D.min() < 1e-9 and D.max() < float(deficit)

# ----------------------------------------------------------------------------- null-control
MUTANTS = [
    ("constant 11 -> 10 (both tests)", [("assert high<(count-1+11)*den, (p,'lower')", "assert high<(count-1+10)*den, (p,'lower')")], "certify"),
    ("lower test shifted by 1", [("assert low>count*den, (p,'upper')", "assert low>(count+1)*den, (p,'upper')")], "certify"),
    ("right sum used as the upper sum", [("high+=prev_hi", "high+=cur_hi")], "bracket"),
    ("left sum used as the lower sum", [("low+=cur_lo", "low+=prev_lo")], "bracket"),
    ("series tail dropped", [("total+2*power/((2*N+1)*(1-z*z))", "total")], "bracket"),
    ("upper rounding made a floor", [("-(-upper.numerator//upper.denominator)", "upper.numerator//upper.denominator")], "bracket"),
]
for label, reps, where in MUTANTS:
    text = SRC
    for old, new in reps:
        assert text.count(old) == 1, (label, old)
        text = text.replace(old, new)
    mod = load(text, "log_integral_mutant")
    if where == "certify":
        try:
            mod.certify()
        except AssertionError:
            continue
        raise AssertionError("mutant not refused by the paste's own assertions: " + label)
    g, r = bracket_failures(mod)
    assert g + r > 0, "mutant not caught by the bracket checks: " + label

print("certified band: 0 <= D < 10.18626 (sup at p = 967), least integer constant 11; L(1000) =", float(L(1000)),
      "| bracket widths", float(min(widths)), float(max(widths)), "| 6 of 6 mutants caught")
print("all assertions passed")
