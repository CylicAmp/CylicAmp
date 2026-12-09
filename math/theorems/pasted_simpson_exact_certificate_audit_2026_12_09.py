# CLASS: AUDIT
"""
Audit of the owner's pasted file "Exact rational Simpson certificate on [5,1000]" (2026-12-09; the message is the file and nothing else, kept unchanged in
records/pasted_simpson_exact_certificate_as_given_2026_12_09.py; the JSON it writes is records/harvest022_exact_extrema.json). It is the next step after
math/theorems/pasted_log_integral_envelope_certificate_audit_2026_12_09.py (harvest021): the same band 0 <= D < 11, D(x) = L(x) - (pi(x) - 3), L(x) = integral of dt / ln t
from 5 to x, now with the exact extremes enclosed to about 2.2e-8 instead of 0.013 to 0.060.

HOW IT WORKS: ln of a rational by the series 2 atanh z (16 terms and a geometric tail; the "independent" enclosure uses 20 terms with direct powers, the same mathematics
computed a second way); 1/ln x at the 15,921 grid points j / 16 rounded outward at scale 10^12; Simpson on 7,960 panels of width 1/8 with weights 1, 4, 1; since f = 1/ln t has
f'''' > 0, Simpson overestimates: integral <= S <= S_upper and integral >= S_lower - ERR with ERR = sum over panels of (1/8)^5 / 2880 * 88 / a^4 (a the left end) =
88 / (2880 H^5) (5^-4 + H / (3 * 5^3)) = 473 / 22118400000 = 2.1385e-8. The extremes of D are at the primes (D rises between primes, drops by 1 at each).

RIGHT (every line re-run; checked against mpmath li(x) - li(5), not against the file's own arithmetic):
  * the file runs (9 s), passes its own assertions, and writes exactly the report below.
  * the analytic lemma: f'''' = 2 (3 L^3 + 11 L^2 + 18 L + 12) / (x^4 L^5), L = ln x, positive for x > 1, and 88 L^5 - (6 L^3 + 22 L^2 + 36 L + 24) =
    2 (L - 1)(44 L^4 + 44 L^3 + 41 L^2 + 30 L + 12) >= 0 for L >= 1, so f'''' <= 88 / x^4 on [5, 1000]. The sum over left endpoints is at most 5^-4 + H / (3 * 5^3) (checked
    against the exact sum). ERR = 473 / 22118400000 re-derived.
  * on all 7,960 panels the true Simpson error S - integral lies in [0, (1/8)^5 / 2880 * 88 / a^4] (mpmath, 30 digits).
  * the true D after each of the 165 jumps lies in the file's [lo, hi] (width 2.2e-8 at most); the true values: least D after a jump 0.12246345596495420 at p = 7, inside
    [0.12246343625, 0.12246345764]; sup of D before a jump 10.186254337466002 at p = 967, inside [10.1862543177, 10.1862543401]; D(1000) = 8.975069680119575, inside
    [8.97506966034, 8.97506968272]; the file's claims that p = 7 and p = 967 are the extremal primes are right (nearest rivals: p = 13 with D after the jump 0.76196, 0.639 above; p = 809 with D before the jump 9.90734, 0.279 below; the width is 2.2e-8).
  * the file uses no floating point and only the standard library (checked on its syntax tree); the only Decimal is the 35-digit print of exact fractions.
  * least integer constant 11: right (the sup is 10.18625).
No fault changes a number.

THE FILE'S "mutants_rejected" (6 entries): two of them, right_sum_as_upper and left_sum_as_lower, are produced by asserting that a literal tuple equals (1, 4, 1); the sum itself is
never run with those weights. Running them for real (below) shows the file refuses both anyway. It cannot see the quadrature term being dropped (ERR = 0): that mutant passes
the file's own assertions (their thresholds are 10.18625 and 10.18626, the term is 2e-8) and is caught here by the comparison with mpmath at all 165 primes.

NULL-CONTROL (real mutants of the file's text, each run through the file): refused by the file's own assertions: right sum as the upper sum, left sum as the lower sum, ceil replaced by
floor, the log tail dropped, Simpson weights (1, 2, 1), the constant 11 -> 10, DEN = 5 H S; passes the file and is caught by the mpmath comparison: ERR = 0.
"""
import ast
import json
import multiprocessing
import pathlib
import sys
import types
from fractions import Fraction as Q

import mpmath as mp
import sympy

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = (ROOT / "records" / "pasted_simpson_exact_certificate_as_given_2026_12_09.py").read_text()
TAIL = "    path=Path(__file__).with_name('harvest022_exact_extrema.json')\n    path.write_text(json.dumps(report,indent=2)+'\\n')\n    print(json.dumps(report,indent=2))\n"
assert SRC.count(TAIL) == 1
EXPOSED = SRC.replace(TAIL, "    return report, rows, endlo, endhi\n")      # same code, run() hands back its data instead of writing and printing
H = 8
PRIMES = list(sympy.primerange(7, 1000))
assert len(PRIMES) == 165


def load(text, name):
    mod = types.ModuleType(name)
    mod.__file__ = str(ROOT / "records" / "pasted_simpson_exact_certificate_as_given_2026_12_09.py")
    sys.modules[name] = mod
    exec(compile(text, name, "exec"), mod.__dict__)
    return mod


def true_D(mpdps=40):
    mp.mp.dps = mpdps
    li5 = mp.li(5)
    after = [mp.li(p) - li5 - k for k, p in enumerate(PRIMES, 1)]
    return li5, after


def bracket_failures(rows):
    li5, after = true_D()
    bad = 0
    for (p, lo, hi), d in zip(rows, after):
        assert p in PRIMES
        if not (mp.mpf(lo.numerator) / lo.denominator <= d <= mp.mpf(hi.numerator) / hi.denominator):
            bad += 1
    return bad


# ----------------------------------------------------------------------------- the paste, run for real
GIVEN = load(EXPOSED, "simpson_as_given")
report, rows, endlo, endhi = GIVEN.run()
on_disk = json.load(open(ROOT / "records" / "harvest022_exact_extrema.json"))
assert on_disk == report and report["primes"] == 165 and report["grid_points"] == 15921 and report["least_integer_constant"] == 11
assert report["quadrature_error_exact"] == "473/22118400000" and len(report["mutants_rejected"]) == 6
assert [r[0] for r in rows] == PRIMES

# ----------------------------------------------------------------------------- analytic lemma and ERR
x, L = sympy.symbols("x L", positive=True)
d4 = sympy.simplify(sympy.diff(1 / sympy.log(x), x, 4) * x ** 4 * sympy.log(x) ** 5)
assert sympy.simplify(d4 - 2 * (3 * sympy.log(x) ** 3 + 11 * sympy.log(x) ** 2 + 18 * sympy.log(x) + 12)) == 0
q = sympy.expand(88 * L ** 5 - (6 * L ** 3 + 22 * L ** 2 + 36 * L + 24))
assert sympy.expand(q - 2 * (L - 1) * (44 * L ** 4 + 44 * L ** 3 + 41 * L ** 2 + 30 * L + 12)) == 0
assert all(c > 0 for c in sympy.Poly(44 * L ** 4 + 44 * L ** 3 + 41 * L ** 2 + 30 * L + 12, L).all_coeffs())     # so q >= 0 for L >= 1 (x >= e)
mp.mp.dps = 30
for xv in (5, 7, 11, 100, 543.21, 1000):
    assert abs(mp.diff(lambda t: 1 / mp.log(t), xv, 4) - 2 * (3 * mp.log(xv) ** 3 + 11 * mp.log(xv) ** 2 + 18 * mp.log(xv) + 12) / (xv ** 4 * mp.log(xv) ** 5)) < mp.mpf(10) ** -18
    assert 0 < mp.diff(lambda t: 1 / mp.log(t), xv, 4) <= 88 / mp.mpf(xv) ** 4
ERR = Q(88, 2880 * H ** 5) * (Q(1, 5 ** 4) + Q(H, 3 * 5 ** 3))
assert ERR == Q(473, 22118400000)
exact_sum = sum(1 / (5 + Q(i, H)) ** 4 for i in range(7960))                   # sum over the 7,960 left endpoints
assert exact_sum <= Q(1, 5 ** 4) + Q(H, 3 * 5 ** 3) and Q(88, 2880 * H ** 5) * exact_sum < ERR

# per panel: 0 <= S - integral <= (1/8)^5 / 2880 * 88 / a^4
mp.mp.dps = 30
li = {j: mp.li(mp.mpf(5) + mp.mpf(j) / H) for j in range(7961)}
f = lambda t: 1 / mp.log(t)
worst_ratio = mp.mpf(0)
for j in range(7960):
    a = mp.mpf(5) + mp.mpf(j) / H
    w = mp.mpf(1) / H
    S = w / 6 * (f(a) + 4 * f(a + w / 2) + f(a + w))
    err = S - (li[j + 1] - li[j])
    bound = w ** 5 / 2880 * 88 / a ** 4
    assert 0 <= err <= bound, j
    worst_ratio = max(worst_ratio, err / bound)
assert 0.01 < worst_ratio < 0.2                                                   # the proved bound is at least 5x the true error on every panel, never violated

# ----------------------------------------------------------------------------- the report against the truth
li5, after = true_D()
assert bracket_failures(rows) == 0
widths = [hi - lo for _, lo, hi in rows]
assert Q(21, 10 ** 9) < max(widths) < Q(23, 10 ** 9)
D_after_7 = after[0]
before = [d + 1 for d in after]
pmin = report["minimum_post_jump"]
assert pmin["prime"] == 7 and mp.mpf(pmin["lower"]) <= D_after_7 <= mp.mpf(pmin["upper"])
assert abs(D_after_7 - mp.mpf("0.1224634559649542049")) < mp.mpf(10) ** -17
psup = report["supremum_pre_jump"]
i967 = PRIMES.index(967)
assert psup["prime"] == 967 and mp.mpf(psup["lower"]) <= before[i967] <= mp.mpf(psup["upper"])
assert abs(before[i967] - mp.mpf("10.186254337466002168")) < mp.mpf(10) ** -17 and 10.18625 < float(before[i967]) < 10.18626
d1000 = mp.li(1000) - li5 - 165
lo1000, hi1000 = (mp.mpf(s) for s in report["D_at_1000"])
assert lo1000 <= d1000 <= hi1000 and abs(d1000 - mp.mpf("8.97506968011957482")) < mp.mpf(10) ** -17
others_after = sorted(after[1:])
others_before = sorted((b for i, b in enumerate(before) if i != i967), reverse=True)
assert abs(others_after[0] - mp.mpf('0.76195963815547')) < mp.mpf(10) ** -12 and PRIMES[after.index(others_after[0])] == 13       # nearest rival of p = 7
assert abs(others_before[0] - mp.mpf('9.90734369660145')) < mp.mpf(10) ** -12 and PRIMES[before.index(others_before[0])] == 809      # nearest rival of p = 967
assert others_after[0] - D_after_7 > 0.63 and before[i967] - others_before[0] > 0.27 and before[i967] - d1000 > 1.2    # gaps far above the width 2.2e-8
assert before[i967] > 10 and before[i967] < 11 and before[i967] == max(max(before), d1000)
assert all(d > 0 for d in after) and d1000 > 0

# no floating point, standard library only (syntax tree of the file as given)
tree = ast.parse(SRC)
assert not [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
assert not [n for n in ast.walk(tree) if isinstance(n, ast.Name) and n.id in ("float", "log", "exp", "sqrt")]
mods = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names} | {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
assert mods == {"fractions", "math", "decimal", "pathlib", "json"}
assert "for name,weights in [('right_sum_as_upper',(0,0,6)),('left_sum_as_lower',(6,0,0))]:" in SRC and "assert weights==(1,4,1)" in SRC   # the two literal-tuple 'mutants'

# ----------------------------------------------------------------------------- null-control: real mutants, each run through the file
MUTANTS = {
    "right sum as the upper sum": ("upper+=sum(w*points[i+j][1] for j,w in enumerate(weights))", "upper+=6*points[i+2][1]", "refused"),
    "left sum as the lower sum": ("lower+=sum(w*points[i+j][0] for j,w in enumerate(weights))", "lower+=6*points[i][0]", "refused"),
    "ceil replaced by floor": ("def ceil(x): return -floor(-x)", "def ceil(x): return floor(x)", "refused"),
    "log tail dropped": ("return total,total+2*term/((2*n+1)*(1-z*z))", "return total,total", "refused"),
    "Simpson weights 1, 2, 1": ("weights=(1,4,1); verify_panel(weights)", "weights=(1,2,1); verify_panel(weights)", "refused"),
    "constant 11 -> 10": ("verify_band(11)\n", "verify_band(10)\n", "refused"),
    "DEN = 5 H S": ("DEN=6*H*S", "DEN=5*H*S", "refused"),
    "quadrature term ERR = 0": ("ERR=Q(88,2880*H**5)*", "ERR=Q(0)*Q(88,2880*H**5)*", "bracket"),
}


def run_mutant(item):
    label, (old, new, _) = item
    assert EXPOSED.count(old) == 1, label
    mod = load(EXPOSED.replace(old, new), "simpson_mutant")
    try:
        _, mrows, _, _ = mod.run()
    except AssertionError:
        return label, "refused"
    return label, "bracket" if bracket_failures(mrows) else "survived"


if __name__ == "__main__":
    with multiprocessing.get_context("fork").Pool(2) as pool:
        got = dict(pool.map(run_mutant, list(MUTANTS.items())))
    assert got == {k: v[2] for k, v in MUTANTS.items()}, got
    print("least D after a jump", float(D_after_7), "(p = 7) | sup D before a jump", float(before[i967]), "(p = 967) | D(1000)", float(d1000),
          "| bracket width at most", float(max(widths)), "| quadrature error", float(ERR), "| 8 of 8 real mutants caught")
    print("all assertions passed")
