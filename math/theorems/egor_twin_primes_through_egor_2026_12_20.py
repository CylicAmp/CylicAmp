# CLASS: COMPUTATION
"""
The owner, 2026-12-20: "run the twin primes through EGOR". Earlier: the owner's walk (tools/owner_engine.py; owner_work #403, #410:
"You do the one behind you, you do yourself, and then you do the one to your right", "remember whats connected to whatever is current
while predicting the future .. verify as i rinse and repeat") -- at every n, behind + yourself = 2n - 1 and yourself + right = 2n + 1,
predicted a twin pair only at place 3 of 1 2 3, then verified; run to n = 10^13 in owner_engine_walk_10t_2026_10_24.py (30,198,862,775
pairs, missed 0). The 199 / 109 pairs went through the EGOR engine on 12-14 (egor_twin_primes_199_109_2026_12_14.py). The forbidden
residue 35 by 37 is in twin_prime_gf37.py. What this file adds: the whole set below 10^8 through the release, the rules proved for every
n, and each pattern tested against the count it must have before anything is read into it.

1. THE WALK, n = 2 .. 5 x 10^7 (2n + 1 up to 10^8 + 1): 50,000,000 numbers, place 3 predicted 16,666,666, twin pairs 440,312, missed 0.
   Twin pairs below 10^3 .. 10^8: 35, 205, 1,224, 8,169, 58,980, 440,312 = OEIS A007508 -- right.
   MISSED 0 FOR EVERY n, PROVED (not only to 5 x 10^7): of 2n - 1, 2n, 2n + 1 one is a multiple of 3. At place 1 (n = 1 by 3) it is
   2n + 1, at place 2 it is 2n - 1, and from n = 3 on that number is larger than 3, so not prime. Only place 3 is left. Right for every n.
   Machine-checked in Lean (2026-12-21): WALK_PLACE_THREE in lean/CylicAmp.lean -- n >= 3, 2n - 1 and 2n + 1 prime -> 3 | n; built
   with warnings as errors, linted, axioms propext and Quot.sound only.
2. THE MIDPOINT 2n. Every twin midpoint after (3, 5) is a multiple of 6 (2n with n at place 3), so its root is 3, 6 or 9 -- right for
   every pair, proved by the same line (in Lean: TWIN_CENTER_DIV6, p > 3 -> 6 | p + 1). Below 10^8: root 3: 146,705, root 6: 147,163, root 9: 146,443 of 440,311; a third each is
   146,770.3; chi-square 1.81 on 2 degrees of freedom -- the three roots come equally often, none is favoured.
3. THROUGH THE EGOR ENGINE (in n - 1, normal n, out n + 1): all 205 midpoints below 10^4 planted, one round each (run(205) processes
   exactly them): in = the lower twin, out = the upper twin, for all 205 -- the engine's in and out of 2n are the walk's behind +
   yourself and yourself + right. The walk 1 .. 9^4 that the release inherits holds 6,561 seeds; the twin pairs inside it, by an SQL join
   of tw_pairs with the inherited seeds: 151 (both members <= 6,561).
4. BY 37 (the twin-prime framework: which orbits hold p and p + 2). For p > 37: p is never 35 by 37 (then 37 | p + 2) and never 0 --
   right for every pair. The other 35 residues: 440,307 pairs, 12,580.2 each if even; chi-square 18.13 on 34 degrees of freedom -- even,
   no residue favoured. By the 12 orbits of 26n: the orbit {17, 22, 35} has 2 open residues, every other 3, so its share must be 2/35,
   the rest 3/35; chi-square 8.72 on 11 degrees of freedom (19.7 at 5%) -- no orbit favoured (the miss-test of T282: a count that just
   follows the number of open residues carries no information about the orbit). The upper member p + 2 is never 0 or 2 by 37, so
   for it the orbit {2, 15, 20} has the 2 open residues; its chi-square, same test: 4.93 on 11 degrees of freedom.
5. HARDY-LITTLEWOOD: pi_2(x) against 2 C_2 Li_2(x), C_2 = 0.6601618158..., Li_2(x) = integral from 2 to x of dt / log^2 t:
   ratio 0.764, 0.957, 0.980, 0.990, 1.0038, 0.99987 at 10^3 .. 10^8 (at 10^8: 440,312 against 440,367.8).
6. BRUN: sum of 1/p + 1/(p + 2) over the pairs below 10^8 = 1.7588156; with the Hardy-Littlewood tail 4 C_2 / log x: 1.9021679
   (Brun's constant is estimated 1.902160583..., an extrapolation that assumes the same conjecture).

FOR EVERY n -- WHAT IS PROVED AND WHAT IS OPEN
  proved, every n: the place-3 rule (missed 0), the midpoint root 3 / 6 / 9, the forbidden residue 35 by 37.
  proved (published): Brun 1919, the sum of 1/p over twin primes converges; Chen 1973, infinitely many p with p + 2 prime or a product
    of two primes; Zhang 2013, infinitely many prime gaps below 70,000,000; Maynard 2013 and Polymath 8b 2014: gaps at most 246.
  open: infinitely many twin pairs (the twin prime conjecture), and Hardy-Littlewood's count. A run stops at a finite x -- here 10^8,
    in the repository 2 x 10^13 -- so "infinitely many" takes a proof, not a run.

FALSIFICATION: any assertion failing.
"""
import math
import pathlib
import sqlite3
import sys
import tempfile
import zipfile

import mpmath as mp
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402
from tools.egor_release import ReleaseBlocked, freeze, migrate, package, publish, sha256, verify_manifest  # noqa: E402

N4 = 9 ** 4
NW = 5 * 10 ** 7                                     # the walk's last n
A007508 = [35, 205, 1224, 8169, 58980, 440312]       # twin pairs below 10^3 .. 10^8
ORBITS = {"IC": (1, 10, 26), "SOVEREIGN_SPIRAL": (3, 4, 30), "D7": (7, 33, 34), "SA_ORB": (9, 12, 16), "ORBIT_11": (11, 27, 36),
          "OUTLIER_ORB": (21, 25, 28), "DARK_A": (2, 15, 20), "NQR_5": (5, 13, 19), "TESLA_ORB": (6, 8, 23), "NQR_14": (14, 29, 31),
          "NQR_17": (17, 22, 35), "SEED_ORB": (18, 24, 32)}
ORBIT_OF = {r: k for k, rs in ORBITS.items() for r in rs}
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


def root(x):
    return 1 + (x - 1) % 9


# ---- 1. the walk ------------------------------------------------------------------------------------------------------------
LIM = 2 * NW + 1
s = np.ones(LIM + 1, bool)
s[:2] = False
s[4::2] = False
for i in range(3, int(LIM ** 0.5) + 1, 2):
    if s[i]:
        s[i * i::2 * i] = False
n = np.arange(2, NW + 1, dtype=np.int64)
HIT = n[s[2 * n - 1] & s[2 * n + 1]]
del n
PREDICTED = NW // 3                                                   # place 3: n = 3, 6, ..., 49,999,998
assert PREDICTED == 16666666 and len(HIT) == 440312
MISSED = int(((HIT >= 3) & (HIT % 3 != 0)).sum())
assert MISSED == 0 and HIT[0] == 2                                    # (3, 5) at n = 2, every other pair at place 3
for place, culprit in ((1, +1), (2, -1)):                             # the proof for every n: the multiple of 3 is 2n + culprit
    assert all((2 * x + culprit) % 3 == 0 for x in range(place, 300, 3))
LEAN = (ROOT / "lean" / "CylicAmp.lean").read_text(encoding="utf-8")         # the same rule for every n, machine-checked
assert "theorem WALK_PLACE_THREE (n : ℕ) (hn : 3 ≤ n) (h1 : Nat.Prime (2 * n - 1)) (h2 : Nat.Prime (2 * n + 1)) :\n    3 ∣ n := by" in LEAN
assert "(hgt : p > 3) : 6 ∣ (p + 1) := by" in LEAN and "#print axioms WALK_PLACE_THREE" in LEAN and "sorry" not in LEAN
LOW = 2 * HIT - 1
COUNTS = [int((LOW + 2 < 10 ** k).sum()) for k in range(3, 9)]
assert COUNTS == A007508

# ---- 2. the midpoint roots ---------------------------------------------------------------------------------------------------
MID = LOW[1:] + 1                                                     # after (3, 5)
assert (MID % 6 == 0).all()
R = 1 + (MID - 1) % 9
ROOTS = {r: int((R == r).sum()) for r in (3, 6, 9)}
assert ROOTS == {3: 146705, 6: 147163, 9: 146443} and sum(ROOTS.values()) == 440311
E3 = 440311 / 3
CHI_ROOTS = sum((v - E3) ** 2 / E3 for v in ROOTS.values())
assert abs(CHI_ROOTS - 1.81) < 0.01 and CHI_ROOTS < 5.99                       # 5.99 = chi-square 2 df at 5%

# ---- 4. by 37 ---------------------------------------------------------------------------------------------------------------
BIG = LOW[LOW > 37]
CNT = np.bincount(BIG % 37, minlength=37)
assert CNT[0] == 0 and CNT[35] == 0 and len(BIG) == 440307
OPEN = [r for r in range(1, 37) if r != 35]
ER = len(BIG) / 35
CHI_RES = sum((CNT[r] - ER) ** 2 / ER for r in OPEN)
assert abs(CHI_RES - 18.13) < 0.01 and CHI_RES < 48.6                          # 48.6 = chi-square 34 df at 5%
ORB_ROWS, CHI_ORB = [], 0.0
for k, rs in ORBITS.items():
    open_r = [r for r in rs if r != 35]
    got = int(sum(CNT[r] for r in rs))
    exp = len(BIG) * len(open_r) / 35
    CHI_ORB += (got - exp) ** 2 / exp
    up = int(sum(CNT[r] for r in range(1, 37) if (r + 2) % 37 in rs))     # pairs whose upper member p + 2 lies in this orbit
    ORB_ROWS.append((k, ",".join(map(str, rs)), len(open_r), got, exp, got / len(BIG), up))
assert dict((r[0], r[2]) for r in ORB_ROWS)["NQR_17"] == 2 and sum(r[2] for r in ORB_ROWS) == 35
assert CHI_ORB < 19.7 and abs(CHI_ORB - 8.715) < 0.001                          # 19.7 = chi-square 11 df at 5%
assert sum(r[3] for r in ORB_ROWS) == sum(r[6] for r in ORB_ROWS) == len(BIG)
CNTU = np.bincount((BIG + 2) % 37, minlength=37)                      # the upper member: never 0, and never 2 (then 37 | p)
assert CNTU[0] == 0 and CNTU[2] == 0
CHI_UP = sum((r[6] - len(BIG) * len([x for x in ORBITS[r[0]] if x != 2]) / 35) ** 2 / (len(BIG) * len([x for x in ORBITS[r[0]] if x != 2]) / 35)
             for r in ORB_ROWS)
assert CHI_UP < 19.7 and abs(CHI_UP - 4.933) < 0.001                            # upper member by orbit: DARK_A {2, 15, 20} has 2 open, the rest 3

# ---- 5. Hardy-Littlewood, 6. Brun ---------------------------------------------------------------------------------------------
C2 = mp.mpf("0.660161815846869573927812110014555778432623360284733413319448")


def li2(x):
    x = mp.mpf(x)
    return mp.li(x) - x / mp.log(x) - mp.li(2) + 2 / mp.log(2)


HL = [float(2 * C2 * li2(10 ** k)) for k in range(3, 9)]
RATIO = [c / h for c, h in zip(COUNTS, HL)]
assert [round(r, 3) for r in RATIO[:4]] == [0.764, 0.957, 0.980, 0.990] and round(RATIO[4], 4) == 1.0038 and round(RATIO[5], 5) == 0.99987
assert abs(HL[5] - 440367.8) < 0.1
PB = LOW[LOW + 2 < 10 ** 8].astype(np.float64)
BRUN = float(np.sum(1.0 / PB) + np.sum(1.0 / (PB + 2)))
BRUN_TAIL = BRUN + 4 * float(C2) / math.log(1e8)
assert abs(BRUN - 1.7588156) < 1e-6 and abs(BRUN_TAIL - 1.9021679) < 1e-6
DEC = [(k, 10 ** k, c, h, c / h) for k, c, h in zip(range(3, 9), COUNTS, HL)]

# ---- 3. the EGOR engine on the midpoints below 10^4 ---------------------------------------------------------------------------
PAIRS4 = [(int(p), int(p) + 2) for p in LOW if p + 2 < 10 ** 4]
assert len(PAIRS4) == 205
eng = Engine(":memory:")
for p, _ in PAIRS4:
    eng.plant(p + 1)
assert eng.run(len(PAIRS4)) == 205
INOUT = dict(((sd, op), res) for sd, op, res in eng.db.execute("SELECT seed, op, result FROM comparisons"))
ENGINE_ROWS = [(p + 1, INOUT[(p + 1, "in")], INOUT[(p + 1, "out")], root(p + 1)) for p, _ in PAIRS4]
assert all((i, o) == pr for (m, i, o, _), pr in zip(ENGINE_ROWS, PAIRS4))
assert eng.counts()["processed"] == 205
eng.close()
STATUS = [
    ("place-3 rule, missed 0", "proved for every n", "the multiple of 3 among 2n - 1, 2n, 2n + 1"),
    ("midpoint root 3, 6 or 9", "proved for every pair after (3, 5)", "midpoint = 6m"),
    ("p never 35 or 0 by 37 (p > 37)", "proved for every pair", "twin_prime_gf37.py"),
    ("sum of 1/p over twin primes converges", "proved", "Brun 1919"),
    ("infinitely many p with p + 2 prime or a product of two primes", "proved", "Chen 1973"),
    ("infinitely many prime gaps <= 246", "proved", "Zhang 2013 (70,000,000); Maynard 2013; Polymath 8b 2014"),
    ("infinitely many twin pairs", "open", "the twin prime conjecture"),
    ("pi_2(x) ~ 2 C_2 Li_2(x)", "open", "Hardy-Littlewood 1923; ratio 0.99987 at 10^8 here"),
]

with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)
    live = td / "egor.sqlite"
    e = Engine(live)
    e.plant(1)
    assert e.run(N4 - 1) == N4 - 1
    e.db.commit()
    e.close()
    TB = [("tw_decades", [("k", "INTEGER PRIMARY KEY"), ("x", "INTEGER"), ("pairs", "INTEGER"), ("hl", "REAL"), ("ratio", "REAL")], DEC),
          ("tw_walk", [("item", "TEXT PRIMARY KEY"), ("value", "INTEGER")],
           [("numbers", NW - 1), ("predicted_place3", PREDICTED), ("pairs", len(HIT)), ("missed", MISSED)]),
          ("tw_roots", [("root", "INTEGER PRIMARY KEY"), ("pairs", "INTEGER")], sorted(ROOTS.items())),
          ("tw_residues", [("r", "INTEGER PRIMARY KEY"), ("pairs", "INTEGER")], [(r, int(CNT[r])) for r in range(37)]),
          ("tw_orbits", [("orbit", "TEXT PRIMARY KEY"), ("residues", "TEXT"), ("open", "INTEGER"), ("pairs", "INTEGER"),
                         ("expected", "REAL"), ("share", "REAL"), ("upper_pairs", "INTEGER")], ORB_ROWS),
          ("tw_pairs", [("p", "INTEGER PRIMARY KEY"), ("q", "INTEGER")], PAIRS4),
          ("tw_engine", [("mid", "INTEGER PRIMARY KEY"), ("in_value", "INTEGER"), ("out_value", "INTEGER"), ("root", "INTEGER")], ENGINE_ROWS),
          ("tw_status", [("item", "TEXT PRIMARY KEY"), ("status", "TEXT"), ("by", "TEXT")], STATUS)]
    db, checked, files = release(live, td, TB, "EGOR_TWIN_PRIMES")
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
    assert q(db, "SELECT pairs FROM tw_decades ORDER BY k") == [(c,) for c in A007508]
    assert q(db, "SELECT value FROM tw_walk WHERE item = 'missed'") == [(0,)]
    assert q(db, "SELECT sum(pairs) FROM tw_roots") == [(440311,)]
    assert q(db, "SELECT pairs FROM tw_residues WHERE r IN (0, 35)") == [(0,), (0,)]
    assert q(db, "SELECT sum(pairs), sum(upper_pairs), sum(open) FROM tw_orbits") == [(440307, 440307, 35)]
    assert q(db, "SELECT count(*) FROM tw_engine WHERE out_value - in_value != 2 OR mid - in_value != 1") == [(0,)]
    assert q(db, "SELECT count(*) FROM tw_engine e JOIN tw_pairs p ON p.p = e.in_value AND p.q = e.out_value") == [(205,)]
    assert q(db, "SELECT count(*) FROM tw_engine WHERE mid > 4 AND root NOT IN (3, 6, 9)") == [(0,)]
    IN_WALK = q(db, "SELECT count(*) FROM tw_pairs p JOIN seeds a ON a.value = p.p JOIN seeds b ON b.value = p.q")[0][0]
    assert IN_WALK == 151 == sum(1 for p, q2 in PAIRS4 if q2 <= N4)
    assert q(db, "SELECT max(value) FROM seeds") == [(N4,)]
    assert q(db, "SELECT count(*) FROM tw_status WHERE status = 'open'") == [(2,)]

print("EGOR_TWIN_PRIMES released (checked %s), read back by SQL: the walk to n = 5 x 10^7 -> %d pairs, missed %d (proved for every n); "
      "below 10^3 .. 10^8: %s = OEIS A007508; midpoint roots %s (chi-square %.2f, 2 df); by 37: 0 at 35 and 0, chi-square %.2f (34 df), "
      "orbits %.2f (11 df); Hardy-Littlewood ratio %s; Brun partial %.7f, with tail %.7f; EGOR in/out of all 205 midpoints below 10^4 = "
      "the pairs; %d pairs inside the inherited walk" % (checked, len(HIT), MISSED, COUNTS, ROOTS, CHI_ROOTS, CHI_RES, CHI_ORB,
                                                         [round(r, 5) for r in RATIO], BRUN, BRUN_TAIL, IN_WALK))
