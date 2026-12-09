# CLASS: AUDIT
"""
Audit of the pasted "Structural Audit & Ledger Verification: FARM 024 Crossing Certificate" (owner's message, 2026-12-09). The summary describes a ledger of up- and down-crossings of the
levels tau = 0, 11, 23 by D(x) = li(x) - pi(x) - (li(5) - 3) (rows with left_x, right_x, deficit_lower, deficit_upper) and quotes values from it. The ledger itself is not in the paste, so it was rebuilt:
tools/prime_curve_certificate.py (exact rational brackets of D at every prime to 10^5) gives every event with a certified decision, written to records/farm024_crossing_ledger_2026_12_09.csv, and
every number of the summary is checked against it and against mpmath.

DEFINITIONS (the summary's section 1): D rises on a prime gap (p, q) (D' = 1 / ln x) and drops by 1 at each prime. An up-crossing of tau is a gap with D(p) < tau <= D(q^-); a down-crossing is a
prime q with D(q^-) >= tau > D(q) = D(q^-) - 1. Every decision below is certified: the bracket of the compared value does not straddle tau (the closest any value comes to tau is 0.0013).

RIGHT (re-run):
  * the mechanics of section 1; tau = 0: D(5) = 0, D(7^-) = 1.12246346, D(7) = 0.12246346, D never below 0.1224 on (5, 10^5] (one up-crossing at the anchor, no down-crossing).
  * tau = 11: the first up-crossing is the gap (1259, 1277), g = 18, D(1277^-) = 11.3536411488 (inside [11.353641074, 11.353641152]) and D(1277) = 10.3536411 < 11 (a down-crossing at 1277);
    (1381, 1399) is the third up-crossing and a sustained one: D = 11.30164, 11.68151, 12.61106, 12.16188, 11.43721 at 1399, 1409, 1423, 1427, 1429 and 10.98771 at 1433 (down-crossing);
    the last down-crossing is at 4297 (D = 10.38318), the last up-crossing is the gap (4297, 4327), g = 30, D(4327^-) = 13.96777, and D stays above 11 at every prime to 99,991.
  * tau = 23: the first up-crossing is the gap (11551, 11579), g = 28, D(11579^-) = 23.5574277684 (inside [23.557427630, 23.557427771]), D(11579) = 22.5574278 (a down-crossing at 11579); the last
    down-crossing is at 60167 and the last up-crossing is the gap (60169, 60209), after which D stays above 23 (D(60209) = 24.2057) to 99,991.
  * the values D(p^-) and gaps for 14281 (26.02741, g = 30), 17291 (26.45897, 34), 22613 (26.17054, 40), 58309 (26.31534, 38), 59333 (26.55680, 52); among the tau = 23 up-crossing rows to 60209 the
    largest D(q^-) is at 59333 (26.556802); the net count above each level at the ends (+1 at 4327, +1 at 60209).

FAULTS THAT CHANGE A NUMBER OR A STATEMENT:
  1. The crossing counts. tau = 11: 52 up-crossings and 51 down-crossings (all by x = 4327), not 32 and 31. tau = 23: 279 and 278 (all by x = 60209), not 114 and 113. No natural reading gives the
     summary's numbers: the up-crossings after which D stays above tau at the next prime number 19 (tau = 11) and 79 (tau = 23), the immediate ones (a down at the same prime) 33 and 200. The nets (+1, +1) are right.
  2. "Every reported interval has width 8e-11 to 1.4e-10 ... absolute precision <= 1.5e-10": the two brackets the summary quotes are [11.353641074, 11.353641152] (width 7.8e-8) and
     [23.557427630, 23.557427771] (width 1.41e-7), a thousand times wider than that claim. They are correct (the true values 11.3536411488 and 23.5574277684 lie inside, the second 2.7e-9 below
     its upper end); the rebuilt brackets are 1.5e-10 (at 1277) and 5.1e-10 (at 11579) wide, 7.8e-10 at most to 60,300.
  3. "Deepest decade peaks within tau >= 23 ... 14281, 17291, 22613, 58309, 59333": as the five largest D(q^-) among the tau = 23 up-crossing rows to 60209 the list is wrong: the five largest are 59333 (26.55680),
     17291 (26.45897), 58309 (26.31534), 22613 (26.17054) and 20477 (26.08686, the gap (20443, 20477), g = 34); 14281 (26.02741) is sixth. And "the maximal pre-jump peak for tau = 23 up to x = 60209 is at
     59333^-" is right only among those rows: over all primes to 60209 the largest D(p^-) is 42.19032 at 55603.
NOT CHECKABLE FROM THE PASTE, and not needed: the ledger's own rows (the claims "zero drift" and "difference exactly 1.000000000" between the up row at p^- and the down row at p are true by construction of
D(p) = D(p^-) - 1, and hold in the rebuilt ledger to the last digit). The summary's "Taylor / Gauss-Legendre" is a guess; the FARM 024 report said adaptive Simpson, and the rebuilt certificate is Simpson per gap.
"""
import csv
import importlib.util
import math
import pathlib
import sys
from fractions import Fraction as Q

import mpmath as mp
import sympy

ROOT = pathlib.Path(__file__).resolve().parents[2]


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


PC = load("prime_curve_certificate_for_crossing_audit", "tools/prime_curve_certificate.py")
mp.mp.dps = 40
fr = lambda x: mp.mpf(x.numerator) / x.denominator
C = PC.PrimeCurve(100000)
P = C.primes
IDX = {p: k for k, p in enumerate(P)}
assert P[0] == 5 and P[1] == 7 and len(P) - 1 == 9589

# the brackets contain the 45-digit truth at every prime (the decisions below rest on this)
li5 = mp.li(5)
truth_after = [mp.li(p) - li5 - k for k, p in enumerate(P)]
assert all(fr(C.D_after(k)[0]) <= truth_after[k] <= fr(C.D_after(k)[1]) for k in range(len(P)))
assert max(C.D_after(k)[1] - C.D_after(k)[0] for k in range(len(P))) < Q(1, 10 ** 9)


def side(bracket, tau):
    """+1 if the whole bracket is >= tau, -1 if it is < tau; refuses a bracket that straddles tau."""
    lo, hi = bracket
    if lo >= tau:
        return 1
    if hi < tau:
        return -1
    raise ArithmeticError("the bracket straddles the level: no certified decision")


def events(tau):
    ups, downs = [], []
    closest = None
    for k in range(1, len(P)):
        prev_after, q_before, q_after = C.D_after(k - 1), C.D_before(k), C.D_after(k)
        if k == 1:
            prev_side = -1 if tau > 0 else 1                         # D(5) = 0 exactly
        else:
            prev_side = side(prev_after, tau)
        qb, qa = side(q_before, tau), side(q_after, tau)
        for br in (prev_after, q_before, q_after):
            for end in br:
                d = abs(end - tau)
                closest = d if closest is None or d < closest else closest
        if prev_side < 0 and qb > 0:
            ups.append((k, qa > 0))
        if qb > 0 and qa < 0:
            downs.append(k)
    return ups, downs, closest


ev = {tau: events(tau) for tau in (11, 23)}
u11, d11, close11 = ev[11]
u23, d23, close23 = ev[23]
assert float(close11) > 0.004 and float(close23) > 0.0012                      # the closest any bracket end comes to a level

# ----------------------------------------------------------------------------- counts (fault 1)
upto = lambda lst, X, key: sum(1 for e in lst if P[key(e)] <= X)
assert (len(u11), len(d11)) == (52, 51) and (len(u23), len(d23)) == (279, 278)
assert (upto(u11, 4327, lambda e: e[0]), upto(d11, 4327, lambda k: k)) == (52, 51)
assert (upto(u23, 60209, lambda e: e[0]), upto(d23, 60209, lambda k: k)) == (279, 278)
assert (len(u11), len(d11)) != (32, 31) and (len(u23), len(d23)) != (114, 113)
sustained11, sustained23 = sum(1 for _, s in u11 if s), sum(1 for _, s in u23 if s)
assert (sustained11, len(u11) - sustained11, sustained23, len(u23) - sustained23) == (19, 33, 79, 200)
assert 32 not in (len(u11), len(d11), sustained11, len(u11) - sustained11) and 114 not in (len(u23), len(d23), sustained23, len(u23) - sustained23)
# the nets: +1 above each level at the end of the last crossing
assert len(u11) - len(d11) == 1 == len(u23) - len(d23)
k_last_up11, k_last_up23 = u11[-1][0], u23[-1][0]
assert (P[k_last_up11 - 1], P[k_last_up11]) == (4297, 4327) and (P[k_last_up23 - 1], P[k_last_up23]) == (60169, 60209)
assert P[d11[-1]] == 4297 and P[d23[-1]] == 60167
assert all(C.D_after(k)[0] >= 11 for k in range(k_last_up11, len(P))) and all(C.D_after(k)[0] >= 23 for k in range(k_last_up23, len(P)))

# ----------------------------------------------------------------------------- tau = 0
assert C.D_after(0) == (0, 0) and all(C.D_after(k)[0] > Q(12, 100) for k in range(1, len(P)))      # no down-crossing of 0: the least value after a jump is 0.1224 (at 7)
assert abs(C.D_before(1)[0] - Q("1.12246345")) < Q(1, 10 ** 8) and abs(C.D_after(1)[0] - Q("0.12246345")) < Q(1, 10 ** 8)

# ----------------------------------------------------------------------------- tau = 11
assert (P[u11[0][0] - 1], P[u11[0][0]]) == (1259, 1277) and P[u11[0][0]] - P[u11[0][0] - 1] == 18 and not u11[0][1]
lo, hi = C.D_before(IDX[1277])
assert Q("11.353641074") <= lo and hi <= Q("11.353641152") and abs(lo - Q("11.3536411488")) < Q(1, 10 ** 8)
assert abs(C.D_after(IDX[1277])[0] - Q("10.3536411")) < Q(1, 10 ** 6) and P[IDX[1277]] in [P[k] for k in d11]
third = u11[2]
assert (P[third[0] - 1], P[third[0]]) == (1381, 1399) and third[1] and P[third[0]] - P[third[0] - 1] == 18
for p, v in ((1399, "11.30164"), (1409, "11.68151"), (1423, "12.61106"), (1427, "12.16188"), (1429, "11.43721"), (1433, "10.98771")):
    br = C.D_after(IDX[p])
    assert br[0] <= Q(v) + Q(1, 2 * 10 ** 5) and br[1] >= Q(v) - Q(1, 2 * 10 ** 5)
    assert abs(br[0] - Q(v)) <= Q(1, 2 * 10 ** 5)
assert all(C.D_after(IDX[p])[0] >= 11 for p in (1399, 1409, 1423, 1427, 1429)) and C.D_after(IDX[1433])[1] < 11 and IDX[1433] in d11
assert (P[u11[-1][0] - 1], P[u11[-1][0]]) == (4297, 4327) and P[4297 and IDX[4327]] - 4297 == 30
assert abs(C.D_after(IDX[4297])[0] - Q("10.38318")) < Q(1, 2 * 10 ** 5) and abs(C.D_before(IDX[4327])[0] - Q("13.96777")) < Q(1, 2 * 10 ** 5)

# ----------------------------------------------------------------------------- tau = 23
assert (P[u23[0][0] - 1], P[u23[0][0]]) == (11551, 11579) and P[IDX[11579]] - 11551 == 28 and not u23[0][1]
lo, hi = C.D_before(IDX[11579])
assert Q("23.557427630") <= lo and hi <= Q("23.557427771") and abs(lo - Q("23.5574277684")) < Q(1, 10 ** 8)
assert abs(C.D_after(IDX[11579])[0] - Q("22.5574278")) < Q(1, 10 ** 7) and IDX[11579] in d23
assert abs(C.D_after(IDX[60209])[0] - Q("24.2057264")) < Q(1, 10 ** 6)
claimed = {14281: ("26.02741", 30), 17291: ("26.45897", 34), 22613: ("26.17054", 40), 58309: ("26.31534", 38), 59333: ("26.55680", 52)}
for p, (v, g) in claimed.items():
    k = IDX[p]
    assert P[k] - P[k - 1] == g and abs(C.D_before(k)[0] - Q(v)) <= Q(1, 2 * 10 ** 5)
rows23 = sorted(((C.D_before(k)[0], P[k - 1], P[k]) for k, _ in u23 if P[k] <= 60209), reverse=True)
top5 = [r[2] for r in rows23[:5]]
assert top5 == [59333, 17291, 58309, 22613, 20477] and set(top5) != set(claimed) and 14281 == rows23[5][2]          # fault 3
assert abs(rows23[4][0] - Q("26.08686")) < Q(1, 2 * 10 ** 5) and rows23[4][2] - rows23[4][1] == 34 and rows23[0][2] == 59333
all_before = max(((C.D_before(k)[0], P[k]) for k in range(1, len(P)) if P[k] <= 60209))
assert all_before[1] == 55603 and abs(all_before[0] - Q("42.19032")) < Q(1, 2 * 10 ** 5)

# ----------------------------------------------------------------------------- the width claim (fault 2)
w1, w2 = Q("11.353641152") - Q("11.353641074"), Q("23.557427771") - Q("23.557427630")
assert w1 == Q(78, 10 ** 9) and w2 == Q(141, 10 ** 9)
assert w1 / Q(14, 10 ** 11) > 500 and w2 / Q(14, 10 ** 11) > 500 and w1 / Q(8, 10 ** 11) > 900                        # versus the claimed 8e-11 .. 1.4e-10
w_1277, w_11579 = (C.D_before(IDX[p])[1] - C.D_before(IDX[p])[0] for p in (1277, 11579))
assert Q(15, 10 ** 11) < w_1277 < Q(16, 10 ** 11) and Q(50, 10 ** 11) < w_11579 < Q(52, 10 ** 11)          # 1.53e-10 and 5.10e-10 (7.8e-10 at most to 60,300)
assert abs(fr(Q("23.557427771")) - truth_after[IDX[11579]] - 1) < mp.mpf("3e-9") and truth_after[IDX[11579]] + 1 < fr(Q("23.557427771"))     # the true value is 2.7e-9 below the quoted upper end

# ----------------------------------------------------------------------------- the ledger, written and re-read
SCALE = 10 ** 12


def dec(x, up):
    n = -((-x.numerator * SCALE) // x.denominator) if up else (x.numerator * SCALE) // x.denominator
    return "%d.%012d" % (n // SCALE, n % SCALE)


rows = [("0", "up", 5, 7, *[dec(C.D_before(1)[i], i == 1) for i in (0, 1)], *[dec(C.D_after(1)[i], i == 1) for i in (0, 1)])]
for tau, (ups, downs, _) in ((11, ev[11]), (23, ev[23])):
    for k, sustained in ups:
        rows.append((str(tau), "up", P[k - 1], P[k], *[dec(C.D_before(k)[i], i == 1) for i in (0, 1)], *[dec(C.D_after(k)[i], i == 1) for i in (0, 1)]))
    for k in downs:
        rows.append((str(tau), "down", P[k], P[k], *[dec(C.D_before(k)[i], i == 1) for i in (0, 1)], *[dec(C.D_after(k)[i], i == 1) for i in (0, 1)]))
rows.sort(key=lambda r: (int(r[0]), r[3], 0 if r[1] == "up" else 1))
assert len(rows) == 1 + 52 + 51 + 279 + 278
header = ("tau", "event", "left_x", "right_x", "D_before_lower", "D_before_upper", "D_after_lower", "D_after_upper")
path = ROOT / "records" / "farm024_crossing_ledger_2026_12_09.csv"
text_rows = [header] + rows
with path.open("w", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows(text_rows)
back = list(csv.reader(path.open()))
assert back[0] == list(header) and len(back) == 1 + len(rows) and [tuple(r) for r in back[1:]] == [tuple(str(x) for x in r) for r in rows]
for r in back[1:]:                                                              # the jump: the bracket after the jump is the bracket before it minus 1 (to the 12 digits written)
    lo_b, hi_b, lo_a, hi_a = (Q(x) for x in r[4:8])
    assert abs((lo_b - lo_a) - 1) <= Q(1, 10 ** 11) and abs((hi_b - hi_a) - 1) <= Q(1, 10 ** 11)
    assert lo_b <= hi_b and lo_a <= hi_a and hi_b - lo_b < Q(1, 10 ** 9)

# ----------------------------------------------------------------------------- null-control: the checks can come back negative
try:
    side((Q("11.3536411") , Q("11.3536412")), Q("11.35364115"))
except ArithmeticError:
    pass
else:
    raise AssertionError("a bracket straddling the level was decided")
wrong_rule = sum(1 for k in range(1, len(P)) if C.D_after(k)[0] >= 11 and C.D_after(k - 1)[1] < 11)            # counting by the value after the jump only
assert wrong_rule == sustained11 and wrong_rule != len(u11)
assert sum(1 for k in range(1, len(P)) if C.D_before(k)[0] >= Q(115, 10) and C.D_after(k - 1)[1] < Q(115, 10)) != len(u11)       # another level: the counts move

print("tau = 11: %d up / %d down (sustained %d, immediate %d) | tau = 23: %d up / %d down (sustained %d, immediate %d) | ledger rows %d | closest bracket end to a level %.4f / %.4f"
      % (len(u11), len(d11), sustained11, len(u11) - sustained11, len(u23), len(d23), sustained23, len(u23) - sustained23, len(rows), float(close11), float(close23)))
print("all assertions passed")
