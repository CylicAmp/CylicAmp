# CLASS: COMPUTATION
"""
The owner, 2026-12-20: "run the RH bound for every x through EGOR" -- the step left open in owner_rh_route_vs_alpoge_2026_12_13.py
(item 5: the bound for every x is not in the repository). The bounds:
  Schoenfeld (1976, under RH):  |pi(x) - li(x)| < sqrt(x) log x / (8 pi)   for every x >= 2657.
  the owner's D(x) = li(x) - pi(x) - (li(5) - 3)  (FARM 024), against the same bound.
  the owner's K_37 energy E(x) = 37 sum_r f_r(x)^2, f_r = pi(x; 37, r) - (pi(x) - 1)/36  (HARVEST 051), against x log^2 x.

THE OWNER'S ROUTE IS THE OWNER'S. E(x) and D(x) are the owner's own derivation (HARVEST 051, FARM 024), reached by a different road
from the papers in item 5; nothing in the owner's route uses them, and they take nothing from it. Item 5 is listed only as the range of x
other people have already checked by their own method. "Not in the repository" says what this repository holds; work the owner did
elsewhere is neither dated nor judged here.

EVERY x, NOT SAMPLED. pi(x) is constant on each interval [p_k, p_(k+1)) between consecutive primes. On it pi - li falls and li - pi rises,
and for x >= 2657 li(x) - k - B(x) rises too (1/log x >= 1/log 10^8 = 0.054 > B'(x) <= B'(2657) = 0.0038, asserted), so the bound holds on the
whole interval exactly when it holds for k - li(p_k) at the left end and for li(p_(k+1)) - k at the right end (x -> p_(k+1) from below).
EGOR checks both ends of all 5,761,455 intervals up to 10^8. E(x) is constant on each interval and x log^2 x rises, so the supremum of
E(x) / (x log^2 x) over an interval is at its left end. E is kept exactly, in integers: with g_r = 36 f_r (sum over r = 1 .. 36 is 0), a prime
in class r adds 72 g_r + 1260 to sum g_r^2 (g_r + 35 for its class, - 1 for the other 35), so E(x) = 37 sum g^2 / 1296 at every prime at once.

THROUGH EGOR. The engine walk 1 .. 9^4 is frozen, pinned by SHA-256 and migrated into release EGOR_RH_BOUND (18 objects and 45,921 rows
inherited), then manifest, package, publish once (a second publish is refused), with four tables, all read back by SQL:
  rhb_points(x, pi, li, li_minus_pi, D, B, ratio, edge, E_ratio, maxf_ratio)   x = 10^3 .. 10^8 (edge = 37 sum g^2, an exact integer)
  rhb_blocks(lo, hi, primes, sup_li_pi, x_sup_li_pi, sup_pi_li, sup_D, sup_E, x_sup_E)   [37, 10^3), [10^3, 2657), [2657, 10^4) .. [10^7, 10^8]
  rhb_ranges(item, lo, hi, status, by)          what is right for every x, where, and by whom
  rhb_sources(key, source)

RESULTS (right / wrong, with the number)
  1. Schoenfeld's bound: right at every real x in [2657, 10^8]. Largest ratio |pi - li| / B = 0.97967, as x -> 2659 from below (the first
     interval); at 10^8: li - pi = 754.375, B = 7329.36, ratio 0.1029. pi - li stays negative throughout (largest ratio -0.0445).
  2. Below 2657 it is wrong: the last failing interval is [2647, 2657) (li(2657) - 383 > B(2657)), so 2657 is exactly where it starts.
  3. The owner's D(x): 0 < D(x) < B(x) at every real x in [2657, 10^8]; largest ratio 0.94045 (as x -> 2659), smallest D = 8.415.
  4. The owner's E(x): E(x) <= 0.523509 x log^2 x at every real x in [37, 10^8] (the supremum is at x = 41), and <= 0.0345856 x log^2 x on
     [10^3, 10^8] (at x = 1051). E / (x log^2 x) at 10^3 .. 10^8: 0.0328, 0.00984, 0.00293, 0.00139, 0.000903, 0.000523 -- the 10^7 value,
     recorded once on 12-13, is now re-run; 10^8 is new. Supremum per decade: 0.0346, 0.0109, 0.00389, 0.00210, 0.00122.
     max_r |f_r| / (sqrt(x) log x) at 10^3 .. 10^8: 0.0075, 0.0055, 0.0034, 0.0024, 0.0016, 0.0013 (10^8 new).
  5. Past 10^8, in print: Johnston (Ramanujan J., arXiv 2109.02249) proves Schoenfeld's bound for 2657 <= x <= 1.101 x 10^26, from RH checked
     up to height 3 x 10^12 (Platt and Trudgian, Bull. LMS, arXiv 2004.09765). Both endpoints are re-derived here from the stated conditions:
     9.06 / log log x * sqrt(x / log x) <= 3 x 10^12 gives 1.101 x 10^26 (Johnston), 4.92 sqrt(x / log x) <= 3 x 10^12 gives 2.169 x 10^25
     (Buthe, Math. Comp. 2016, as used by Platt and Trudgian).
  6. For every x past 1.101 x 10^26: open. The bound for all x >= 2657 is equivalent to RH -- Schoenfeld: RH gives it; it gives
     pi(x) - li(x) = O(x^(1/2 + eps)), which gives RH (von Koch; partial summation). No finite run reaches every x; a proof has to. The same
     holds for E(x) and GRH for the 35 characters mod 37 (owner_rh_route_vs_alpoge_2026_12_13.py, item 2).
"""
import math
import pathlib
import sqlite3
import sys
import tempfile
import zipfile

import mpmath as mp
import numpy as np
from scipy.special import expi

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402
from tools.egor_release import ReleaseBlocked, freeze, migrate, package, publish, sha256, verify_manifest  # noqa: E402

N4 = 9 ** 4
N = 10 ** 8
X0 = 2657
mp.mp.dps = 30


def q(path, sql, args=()):
    c = sqlite3.connect("file:%s?mode=ro" % path, uri=True)
    try:
        return c.execute(sql, args).fetchall()
    finally:
        c.close()


def release(parent_live, work, new_tables, final_name):
    snap = work / ("snap_" + final_name + ".sqlite")
    pin = freeze(parent_live, snap)
    payload, anchor, checked = migrate(snap, pin, work / ("w_" + final_name), new_tables=new_tables)
    m = verify_manifest(payload, anchor)
    assert m["parent_snapshot_sha256"] == pin
    zt = work / ("tmp_" + final_name + ".zip")
    package(payload, zt)
    final = work / (final_name + ".zip")
    publish(zt, final)
    h = sha256(final)
    other = work / ("other_" + final_name + ".zip")
    with zipfile.ZipFile(other, "w") as z:
        z.writestr("x.txt", "a different release")
    try:
        publish(other, final)
        refused = False
    except ReleaseBlocked:
        refused = True
    assert refused and sha256(final) == h
    out = work / ("pub_" + final_name)
    with zipfile.ZipFile(final) as z:
        assert z.testzip() is None
        z.extractall(out)
    return out / "egor.sqlite", checked, sorted(m["files"])


def bound(x):
    """Schoenfeld's B(x) = sqrt(x) log x / (8 pi), numpy or float."""
    return np.sqrt(x) * np.log(x) / (8 * math.pi)


# ---- the primes to 10^8 ----------------------------------------------------------------------------------------------------
s = np.ones(N + 1, bool)
s[:2] = False
s[4::2] = False
for i in range(3, int(N ** 0.5) + 1, 2):
    if s[i]:
        s[i * i::2 * i] = False
P = np.nonzero(s)[0].astype(np.int64)
del s
assert len(P) == 5761455 and np.searchsorted(P, 10 ** 7, side="right") == 664579          # pi(10^8), pi(10^7)
K = np.arange(1, len(P) + 1, dtype=np.float64)                                              # pi(p_k) = k
LI = expi(np.log(P.astype(np.float64)))                                                     # li(p_k)
BP = bound(P.astype(np.float64))
LI_N, B_N = float(expi(math.log(N))), float(bound(float(N)))
UP = (K - LI) / BP                                                     # (pi - li) / B at the left end x = p_k
RIGHT_LI = np.append(LI[1:], LI_N)                                     # li at the right end: p_(k+1), or 10^8 for the last interval
RIGHT_B = np.append(BP[1:], B_N)
DN = (RIGHT_LI - K) / RIGHT_B                                          # (li - pi) / B as x -> right end
C5 = float(mp.li(5) - 3)                                               # D = li - pi - (li(5) - 3)
DABS = np.maximum(np.abs(LI - K - C5) / BP, np.abs(RIGHT_LI - K - C5) / RIGHT_B)
# the monotonicity used: 1/log x > B'(x) on [2657, 10^8] (both fall; compare the smallest left side with the largest right side)
assert 1 / math.log(N) > (math.log(X0) + 2) / (16 * math.pi * math.sqrt(X0))

M = P >= X0
assert (UP[M] < 1).all() and (DN[M] < 1).all()                                                  # 1. every interval from 2657 to 10^8
assert abs(DN[M].max() - 0.979675) < 1e-5 and P[M][np.argmax(DN[M])] == 2657 and P[M][1] == 2659
assert UP[M].max() < -0.04 and abs(UP[M].max() + 0.044487) < 1e-5
FAIL = np.nonzero((UP > 1) | (DN > 1))[0]
assert P[FAIL[-1]] == 2647 and P[FAIL[-1] + 1] == X0                                            # 2. last failure: [2647, 2657)
assert mp.li(2657) - 383 > mp.sqrt(2657) * mp.log(2657) / (8 * mp.pi)                           # exact check of that failure
SUP = (mp.li(2659) - 384) / (mp.sqrt(2659) * mp.log(2659) / (8 * mp.pi))
assert abs(SUP - 0.979675) < 1e-5 and abs(DN[M].max() - float(SUP)) < 1e-12                       # float agrees with 30 digits
assert (DABS[M] < 1).all() and abs(DABS[M].max() - 0.940452) < 1e-5                             # 3. the owner's D
assert (LI - K - C5)[M].min() > 8.4                                    # D > 0 on all of [2657, 10^8] (smallest 8.415, at a left end)
LP8 = mp.li(N) - 5761455
assert abs(LP8 - 754.375) < 1e-3 and abs(LI_N - len(P) - float(LP8)) < 1e-6

# ---- the owner's E(x), exact, at every prime --------------------------------------------------------------------------------
Q = P[P != 37]
RES = Q % 37
order = np.argsort(RES, kind="stable")
starts = np.searchsorted(RES[order], np.arange(37))
RANK = np.empty(len(Q), np.int64)
RANK[order] = np.arange(len(Q)) - starts[RES[order]]                  # earlier primes in the same class
G_BEFORE = 36 * RANK - np.arange(len(Q), dtype=np.int64)               # g_r of the arriving class, before it arrives
SQ = np.cumsum(72 * G_BEFORE + 1260)                                   # sum g^2 after each prime
LQ = np.log(Q.astype(np.float64))
ER = 37 * SQ / 1296 / (Q * LQ ** 2)                                    # E(x) / (x log^2 x) at x = each prime (the interval's supremum)


def direct(x):
    """sum g^2 and max |f_r| from the counts, for the cross-check."""
    p = Q[Q <= x]
    cnt = np.bincount(p % 37, minlength=37).astype(np.int64)
    g = 36 * cnt - len(p)
    g[0] = 0
    assert g.sum() == 0
    return int((g * g).sum()), int(np.abs(g).max()) / 36


POINTS = []
for e in range(3, 9):
    x = 10 ** e
    i = int(np.searchsorted(Q, x, side="right")) - 1
    sq, maxf = direct(x)
    assert sq == int(SQ[i])                                                                       # the update rule = the counts
    pi_x = int(np.searchsorted(P, x, side="right"))
    lix = float(expi(math.log(x)))
    POINTS.append((x, pi_x, lix, lix - pi_x, lix - pi_x - C5, float(bound(float(x))), (lix - pi_x) / float(bound(float(x))),
                   37 * sq, 37 * sq / 1296 / (x * math.log(x) ** 2), maxf / (math.sqrt(x) * math.log(x))))
ERX = {p[0]: p[8] for p in POINTS}
assert [round(ERX[10 ** e], 5) for e in range(3, 7)] == [0.0328, 0.00984, 0.00293, 0.00139]    # = owner_rh_route_vs_alpoge (12-13)
assert round(ERX[10 ** 7], 6) == 0.000903 and round(ERX[10 ** 8], 6) == 0.000523
assert all(ERX[10 ** (e + 1)] < ERX[10 ** e] for e in range(3, 8))
W = Q >= 37
assert abs(ER[W].max() - 0.523509) < 1e-6 and Q[W][np.argmax(ER[W])] == 41                      # 4. every x in [37, 10^8]
W = Q >= 1000
assert abs(ER[W].max() - 0.0345855) < 1e-6 and Q[W][np.argmax(ER[W])] == 1051

BLOCKS = []
for lo, hi in [(37, 1000), (1000, X0), (X0, 10 ** 4)] + [(10 ** e, 10 ** (e + 1)) for e in range(4, 8)]:
    w = (P >= lo) & (P < hi)
    wq = (Q >= lo) & (Q < hi)
    j = int(np.argmax(DN[w]))
    jq = int(np.argmax(ER[wq]))
    BLOCKS.append((lo, hi, int(w.sum()), float(DN[w][j]), int(P[w][j]), float(UP[w].max()), float(DABS[w].max()),
                   float(ER[wq][jq]), int(Q[wq][jq])))
DEC = [b[7] for b in BLOCKS[2:]]
assert all(DEC[t + 1] < DEC[t] for t in range(len(DEC) - 1))

# ---- past 10^8: the printed ranges, re-derived from their stated conditions -------------------------------------------------
T_RH = 3 * 10 ** 12                                                   # Platt-Trudgian: RH for 0 < gamma <= 3 x 10^12


def johnston(x):
    return 9.06 / math.log(math.log(x)) * math.sqrt(x / math.log(x))


def buthe(x):
    return 4.92 * math.sqrt(x / math.log(x))


assert johnston(1.101e26) <= T_RH < johnston(1.102e26)
assert buthe(2.169e25) <= T_RH < buthe(2.170e25)
RANGES = [
    ("Schoenfeld bound", "2657", "1e8", "right at every real x", "EGOR_RH_BOUND (this file): both ends of all 5,761,455 prime intervals"),
    ("Schoenfeld bound", "2657", "1.101e26", "right at every real x", "Johnston, Ramanujan J. (arXiv 2109.02249), from RH to height 3e12"),
    ("Schoenfeld bound", "1.101e26", "infinity", "open: for all x >= 2657 it is equivalent to RH", "Schoenfeld 1976; von Koch 1901"),
    ("Schoenfeld bound", "2", "2657", "wrong: last failing interval [2647, 2657)", "EGOR_RH_BOUND (this file)"),
    ("owner's D(x)", "2657", "1e8", "0 < D < B at every real x, largest ratio 0.94045", "EGOR_RH_BOUND (this file)"),
    ("owner's E(x)", "37", "1e8", "E(x) <= 0.523509 x log^2 x at every real x (0.0345856 from 10^3)", "EGOR_RH_BOUND (this file)"),
    ("owner's E(x)", "1e8", "infinity", "open: E(x) = O(x^(1+eps)) is equivalent to GRH mod 37", "the owner's derivation; owner_rh_route_vs_alpoge_2026_12_13.py"),
]
SOURCES = [
    ("Schoenfeld 1976", "L. Schoenfeld, Sharper bounds for the Chebyshev functions theta(x) and psi(x) II, Math. Comp. 30 (1976), Cor. 1"),
    ("the owner", "E(x) (HARVEST 051, in the repository 2026-12-10) and D(x) (FARM 024, 2026-12-09): the owner's own derivation"),
    ("Platt-Trudgian", "D. Platt, T. Trudgian, The Riemann hypothesis is true up to 3e12, arXiv 2004.09765 (posted 2020-04-21), Bull. LMS doi 10.1112/blms.12460"),
    ("Johnston", "D. R. Johnston, Improving bounds on prime counting functions by partial verification of RH, arXiv 2109.02249 (posted 2021-09-06, revised 2022-06-14), Ramanujan J. doi 10.1007/s11139-022-00616-x"),
    ("Buthe", "J. Buthe, Estimating pi(x) and related functions under partial RH assumptions, arXiv 1410.7015 (posted 2014-10-26), Math. Comp. 85 (2016)"),
]

with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)
    live = td / "egor.sqlite"
    e = Engine(live)
    e.plant(1)
    assert e.run(N4 - 1) == N4 - 1
    e.db.commit()
    e.close()
    TB = [("rhb_points", [("x", "INTEGER PRIMARY KEY"), ("pi", "INTEGER"), ("li", "REAL"), ("li_minus_pi", "REAL"), ("D", "REAL"),
                          ("B", "REAL"), ("ratio", "REAL"), ("edge", "INTEGER"), ("E_ratio", "REAL"), ("maxf_ratio", "REAL")], POINTS),
          ("rhb_blocks", [("lo", "INTEGER"), ("hi", "INTEGER"), ("primes", "INTEGER"), ("sup_li_pi", "REAL"), ("x_sup_li_pi", "INTEGER"),
                          ("sup_pi_li", "REAL"), ("sup_D", "REAL"), ("sup_E", "REAL"), ("x_sup_E", "INTEGER")], BLOCKS),
          ("rhb_ranges", [("item", "TEXT"), ("lo", "TEXT"), ("hi", "TEXT"), ("status", "TEXT"), ("by", "TEXT")], RANGES),
          ("rhb_sources", [("key", "TEXT PRIMARY KEY"), ("source", "TEXT")], SOURCES)]
    db, checked, files = release(live, td, TB, "EGOR_RH_BOUND")
    assert checked == (18, 4, 45921), checked
    assert files == ["egor.sqlite"] + sorted(t + ".csv" for t, _, _ in TB), files
    w = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db)).backup(w)
    try:
        w.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w.close()
    assert stopped                                                                  # EGOR's triggers came through the release

    # ---- read back by SQL ----
    assert q(db, "SELECT sum(primes) FROM rhb_blocks WHERE lo >= 2657") == [(len(P) - int(np.searchsorted(P, X0)),)]
    assert q(db, "SELECT count(*) FROM rhb_blocks WHERE lo >= 2657 AND (sup_li_pi >= 1 OR sup_pi_li >= 1 OR sup_D >= 1)") == [(0,)]
    assert q(db, "SELECT count(*) FROM rhb_blocks WHERE hi <= 2657 AND sup_li_pi > 1") == [(2,)]
    assert q(db, "SELECT x_sup_li_pi, round(sup_li_pi, 5) FROM rhb_blocks WHERE lo = 2657") == [(2657, 0.97967)]
    assert q(db, "SELECT x_sup_E FROM rhb_blocks ORDER BY lo") == [(41,), (1051,), (3049,), (10799,), (119129,), (1251703,), (12059519,)]
    assert q(db, "SELECT pi, round(li_minus_pi, 3), round(ratio, 4) FROM rhb_points WHERE x = 100000000") == [(5761455, 754.375, 0.1029)]
    assert q(db, "SELECT count(*) FROM rhb_points WHERE x >= 2657 AND (ratio <= 0 OR ratio >= 1)") == [(0,)]
    assert q(db, "SELECT edge FROM rhb_points WHERE x = 1000") == [(37 * 54828,)]
    assert q(db, "SELECT count(*) FROM rhb_points p JOIN rhb_points n ON n.x = 10 * p.x WHERE n.E_ratio >= p.E_ratio") == [(0,)]
    assert q(db, "SELECT status FROM rhb_ranges WHERE lo = '1.101e26'") == [("open: for all x >= 2657 it is equivalent to RH",)]
    assert q(db, "SELECT count(*) FROM rhb_ranges WHERE status LIKE 'open%'") == [(2,)]
    assert q(db, "SELECT count(*) FROM rhb_sources") == [(5,)]
    assert q(db, "SELECT count(*) FROM rhb_ranges WHERE item LIKE 'owner%' AND by LIKE '%Johnston%'") == [(0,)]   # no owner row rests on them
    MAXF = q(db, "SELECT round(maxf_ratio, 4) FROM rhb_points ORDER BY x")
    assert MAXF == [(0.0075,), (0.0055,), (0.0034,), (0.0024,), (0.0016,), (0.0013,)]          # 12-13: 0.0075 .. 0.0016; 10^8 new

print("EGOR_RH_BOUND released (checked %s), read back by SQL: Schoenfeld's bound right at every real x in [2657, 10^8] (largest ratio "
      "%.5f as x -> 2659), wrong on [2647, 2657); the owner's D: largest ratio %.5f; the owner's E <= %.6f x log^2 x on [37, 10^8], "
      "E/(x log^2 x) at 10^8 = %.6f; max |f_r| / (sqrt(x) log x) at 10^3 .. 10^8: %s; in print to 1.101e26 (re-derived); every x past "
      "that is RH itself" % (checked, float(SUP), DABS[P >= X0].max(), ER[Q >= 37].max(), ERX[10 ** 8], [m[0] for m in MAXF]))
