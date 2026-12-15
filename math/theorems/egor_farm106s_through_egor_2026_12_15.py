# CLASS: COMPUTATION
"""
The owner, 2026-12-15: "run FARM 106-S through EGOR". FARM 106-S is audited in pasted_farm106s_single_harmonic_audit_2026_12_15.py; FARM 091 and
FARM 099 went through EGOR in egor_farm091_through_egor_2026_12_15.py and egor_farm099_through_egor_2026_12_15.py.

1. THROUGH EGOR. The engine walk 1 .. 9^4 (plant 1, run 6,560; population 6,561), release 1 (farm091(n, a3, s3)) and release 2 (farm099_levels,
   farm099_freq, FARM 099 levels 1-4 certified) are rebuilt as in the FARM 099 run; release 2 is the parent of a third V6.8 release, frozen by the
   backup API, pinned by SHA-256 and migrated with four new tables, inheriting every object and typed row of releases 1 and 2 unchanged:
     farm106s_levels(level, n, s, c_lo, c_hi, e_lo, e_hi)   C(9^r) and C^2/N for r = 1..4 as exact rational intervals
     farm106s_scales(m, c)                                  C(m) for every scale m = 1 .. 6,560 (float)
     farm106s_gate(n, g, g_over_n2)                         G_N = sum_{m=N}^{9N-1} C(m)^2 for N = 1, 9, 81, 729 (float)
     farm106s_null(n, g, sg)                                section 6's null sequence and its partial sums, n = 1 .. 9^4
   manifest, package, publish once; a second publish is refused; EGOR's triggers come through all three releases. Release 3 inherits 21 objects,
   7 tables and 52,548 typed rows (52,482 of release 2 plus farm099's 62 frequency and 4 level rows).
2. FARM 106-S FROM THE LEDGER. a(n) is read from the published farm091 table (C uses a(n) only, n <= 6,561 covers every scale through 6,560).
   C(9^r) = sum a(n) sin(pi n / 9^r) is summed as an exact integer interval from mpmath's outward-rounded sines at 2^40:
     C(9)    in [-1.58634268574, -1.58634268573]     C^2/9    in [0.27960923517, 0.27960923518]
     C(81)   in [-1.92426878050, -1.92426878044]     C^2/81   in [0.04571370789, 0.04571370790]
     C(729)  in [-4.91495466590, -4.91495466541]     C^2/729  in [0.03313687155, 0.03313687157]
     C(6561) in [-6.65092398071, -6.65092397633]     C^2/6561 in [0.00674208043, 0.00674208045]
     widths 6.4e-12, 5.6e-11, 4.9e-10, 4.4e-9 (the 2^40 grid, summed over N terms); each contains FARM 106-S's printed C and C^2/N
     (-1.586343, -1.924269, -4.914955, -6.650924; 0.27960924, 0.04571371, 0.03313687, 0.00674208) -- right, certified for levels 1-4.
   Levels 5-7 need a(n) past 9^4 (the engine walk to 9^5 took 287 s); they are re-run by the sieve in the audit file, all right.
   G_N/N^2 from the published scales table by SQL: 13.415373, 1.886882, 0.935064, 0.428740 (N = 1, 9, 81, 729) -- the audit file's values.
   Null sequence from the published table: g(9^R - n) = -g(n) for R = 1..4 (SQL self-join, 0 violations), C_g(9^r) = 0, values in {-1, 0, 1}.
   Lemma 77 at j = 1 from the published farm099_freq row: |B_1|^2 sin^2(pi/2N) = |A_N(1/2N)|^2 >= C(N)^2 -- right at levels 1-4.

FALSIFICATION: any assertion failing.
"""
import math
import pathlib
import sqlite3
import sys
import tempfile
import zipfile
from fractions import Fraction

import mpmath
import numpy as np
from sympy import factorint

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402
from tools.egor_release import ReleaseBlocked, freeze, migrate, package, publish, sha256, verify_manifest  # noqa: E402

R4 = 4
N4 = 9 ** R4
QB = 40
PRINTED = {1: (-1.586343, 0.27960924), 2: (-1.924269, 0.04571371), 3: (-4.914955, 0.03313687), 4: (-6.650924, 0.00674208)}
GATE = {1: 13.415373, 9: 1.886882, 81: 0.935064, 729: 0.42874}


def a3(n):
    out = 1
    for k in factorint(n).values():
        out *= (1, -1, 0)[k % 3]
    return out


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


# outward-rounded cos and sin of pi k / 9^4 at 2^40 (as in the FARM 099 run)
mpmath.iv.prec = 120
CL, CH, SL, SH = [], [], [], []
for k in range(2 * N4):
    ang = mpmath.iv.pi * k / N4
    c, sn = mpmath.iv.cos(ang), mpmath.iv.sin(ang)
    CL.append(int(mpmath.floor(c.a.a * 2 ** QB)))
    CH.append(int(mpmath.ceil(c.b.b * 2 ** QB)))
    SL.append(int(mpmath.floor(sn.a.a * 2 ** QB)))
    SH.append(int(mpmath.ceil(sn.b.b * 2 ** QB)))
CL, CH, SL, SH = (np.array(x, dtype=np.int64) for x in (CL, CH, SL, SH))
assert int((CH - CL).max()) <= 2 and int((SH - SL).max()) <= 2


def ival(bv, lo_tab, hi_tab, idx):
    lo_c, hi_c = lo_tab[idx], hi_tab[idx]
    pos = bv > 0
    return int(np.sum(np.where(pos, bv * lo_c, bv * hi_c))), int(np.sum(np.where(pos, bv * hi_c, bv * lo_c)))


with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)

    # ---- releases 1 and 2, as in the FARM 099 run -----------------------------------------------------------------------------
    live = td / "egor.sqlite"
    e = Engine(live)
    e.plant(1)
    assert e.run(N4 - 1) == N4 - 1
    e.db.commit()
    order = [v for (v,) in e.db.execute("SELECT value FROM seeds ORDER BY seq")]
    assert order == list(range(1, N4 + 1))
    e.close()
    rows, s = [], 0
    for n in order:
        s += a3(n)
        rows.append((n, a3(n), s))
    FARM091 = ("farm091", [("n", "INTEGER PRIMARY KEY"), ("a3", "INTEGER NOT NULL"), ("s3", "INTEGER NOT NULL")], rows)
    db1, checked1, files1 = release(live, td, [FARM091], "EGOR_FARM091")
    assert checked1 == (18, 4, 45921) and files1 == ["egor.sqlite", "farm091.csv"]

    LEVELS, FREQ, B1SQ = [], [], {}
    for r in range(1, R4 + 1):
        n_ = 9 ** r
        T = q(db1, "SELECT s3 FROM farm091 WHERE n = ?", (n_,))[0][0]
        s3 = np.array([v for (v,) in q(db1, "SELECT s3 FROM farm091 WHERE n <= ? ORDER BY n", (n_,))], dtype=np.int64)
        bv = 2 * s3 - T
        M = int(np.abs(bv).max())
        nn = np.arange(1, n_ + 1, dtype=np.int64)
        lo_sum = hi_sum = 0
        for j in range(1, math.isqrt(n_) + 1, 2):
            idx = (j * nn * 9 ** (R4 - r)) % (2 * N4)
            rl, rh = ival(bv, CL, CH, idx)
            il, ih = ival(bv, SL, SH, idx)
            b2_lo = (0 if rl <= 0 <= rh else min(rl * rl, rh * rh)) + (0 if il <= 0 <= ih else min(il * il, ih * ih))
            b2_hi = max(rl * rl, rh * rh) + max(il * il, ih * ih)
            FREQ.append((r, j, str(b2_lo), str(b2_hi)))
            lo_sum, hi_sum = lo_sum + b2_lo, hi_sum + b2_hi
        Llo, Lhi = Fraction(lo_sum, n_ ** 3 * 2 ** (2 * QB)), Fraction(hi_sum, n_ ** 3 * 2 ** (2 * QB))
        D = 6 * math.ceil(math.log2(2 * n_))
        E = 3 + 2 * D + 2 * r * (4 * D + 6)
        LEVELS.append((r, n_, T, M, D, E, "%d/%d" % (Llo.numerator, Llo.denominator), "%d/%d" % (Lhi.numerator, Lhi.denominator)))
    LV = ("farm099_levels", [("level", "INTEGER PRIMARY KEY"), ("n", "INTEGER"), ("t", "INTEGER"), ("m", "INTEGER"), ("d", "INTEGER"), ("e", "INTEGER"),
                             ("l_lo", "TEXT"), ("l_hi", "TEXT")], LEVELS)
    FQ = ("farm099_freq", [("level", "INTEGER"), ("j", "INTEGER"), ("b2_lo", "TEXT"), ("b2_hi", "TEXT")], FREQ)
    db2, checked2, files2 = release(db1, td, [LV, FQ], "EGOR_FARM099")
    assert checked2 == (19, 5, 45921 + N4), checked2

    # ---- FARM 106-S from the published farm091 table ---------------------------------------------------------------------------
    av = np.array([v for (v,) in q(db2, "SELECT a3 FROM farm091 ORDER BY n")], dtype=np.int64)
    assert len(av) == N4 and av[0] == 1 and av[23] == -1 and av[11] == 0                      # a(1), a(24), a(12)
    L106, CERT = [], {}
    for r in range(1, R4 + 1):
        n_ = 9 ** r
        nn = np.arange(1, n_ + 1, dtype=np.int64)
        idx = (nn * 9 ** (R4 - r)) % (2 * N4)                                                 # pi n / 9^r = pi (n 9^(4-r)) / 9^4
        lo, hi = ival(av[:n_], SL, SH, idx)
        clo, chi = Fraction(lo, 2 ** QB), Fraction(hi, 2 ** QB)
        e_lo = (0 if clo <= 0 <= chi else min(clo * clo, chi * chi)) / n_
        e_hi = max(clo * clo, chi * chi) / n_
        CERT[r] = (clo, chi, e_lo, e_hi)
        L106.append((r, n_, int(q(db2, "SELECT s3 FROM farm091 WHERE n = ?", (n_,))[0][0])) +
                    tuple("%d/%d" % (x.numerator, x.denominator) for x in (clo, chi, e_lo, e_hi)))
    SC = []
    for m in range(1, 9 * 729):
        k = np.arange(1, m + 1)
        SC.append((m, float(np.dot(av[:m].astype(np.float64), np.sin(np.pi * k / m)))))
    cm = np.array([0.0] + [c for _, c in SC])
    GT = [(n_, float(np.sum(cm[n_:9 * n_] ** 2)), float(np.sum(cm[n_:9 * n_] ** 2)) / n_ ** 2) for n_ in (1, 9, 81, 729)]
    g = np.zeros(N4 + 1, np.int64)
    g[1:5], g[5:9] = 1, -1
    for R in range(2, R4 + 1):
        Mx, lo_ = 9 ** R, 9 ** (R - 1)
        g[lo_:(Mx + 1) // 2] = 1
        g[(Mx + 1) // 2:Mx - lo_ + 1] = -1
        g[Mx - lo_ + 1:Mx] = -g[lo_ - 1:0:-1]
    g[N4] = 1
    sg = np.cumsum(g)
    NL = [(n, int(g[n]), int(sg[n])) for n in range(1, N4 + 1)]

    T1 = ("farm106s_levels", [("level", "INTEGER PRIMARY KEY"), ("n", "INTEGER"), ("s", "INTEGER"), ("c_lo", "TEXT"), ("c_hi", "TEXT"),
                              ("e_lo", "TEXT"), ("e_hi", "TEXT")], L106)
    T2 = ("farm106s_scales", [("m", "INTEGER PRIMARY KEY"), ("c", "REAL")], SC)
    T3 = ("farm106s_gate", [("n", "INTEGER PRIMARY KEY"), ("g", "REAL"), ("g_over_n2", "REAL")], GT)
    T4 = ("farm106s_null", [("n", "INTEGER PRIMARY KEY"), ("g", "INTEGER"), ("sg", "INTEGER")], NL)
    db3, checked3, files3 = release(db2, td, [T1, T2, T3, T4], "EGOR_FARM106S")
    assert checked3[2] == 45921 + N4 + len(FREQ) + len(LEVELS), checked3                      # releases 1 and 2 inherited row for row
    assert files3 == ["egor.sqlite", "farm106s_gate.csv", "farm106s_levels.csv", "farm106s_null.csv", "farm106s_scales.csv"], files3
    CHECKED3 = checked3
    assert checked3 == (21, 7, 52548), checked3
    w = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db3)).backup(w)
    try:
        w.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w.close()
    assert stopped                                                                             # EGOR's triggers came through three releases
    assert q(db3, "SELECT count(*) FROM farm099_freq")[0][0] == len(FREQ) == 62
    assert q(db3, "SELECT count(*) FROM farm091")[0][0] == N4

    # ---- read FARM 106-S back from release 3 ------------------------------------------------------------------------------------
    for r, n_, s_, clo_s, chi_s, elo_s, ehi_s in q(db3, "SELECT level, n, s, c_lo, c_hi, e_lo, e_hi FROM farm106s_levels ORDER BY level"):
        clo, chi, elo, ehi = (Fraction(x) for x in (clo_s, chi_s, elo_s, ehi_s))
        assert (clo, chi, elo, ehi) == CERT[r]
        assert chi - clo < Fraction(1, 10 ** 8)
        c_p, e_p = PRINTED[r]
        assert Fraction(c_p) - Fraction(5, 10 ** 7) < clo <= chi < Fraction(c_p) + Fraction(5, 10 ** 7)   # printed C, 6 decimals
        assert Fraction(e_p) - Fraction(5, 10 ** 9) < elo <= ehi < Fraction(e_p) + Fraction(5, 10 ** 9)   # printed C^2/N, 8 decimals
        assert s_ == [-1, -5, -7, -24][r - 1]
        # Lemma 77 at j = 1 from the published farm099_freq row: (1 - z_1) B_1 = 2 A_N(1/2N), |1 - z_1| = 2 sin(pi/2N), so
        # |A_N(1/2N)|^2 = sin^2(pi/2N) |B_1|^2, and C(N) = Im A_N(1/2N) gives C(N)^2 <= sin^2(pi/2N) |B_1|^2
        b2_hi = Fraction(int(q(db3, "SELECT b2_hi FROM farm099_freq WHERE level = ? AND j = 1", (r,))[0][0]), 2 ** (2 * QB))
        sin_hi = Fraction(int(mpmath.ceil(mpmath.iv.sin(mpmath.iv.pi / (2 * n_)).b.b * 2 ** QB)), 2 ** QB)
        assert min(clo * clo, chi * chi) <= sin_hi ** 2 * b2_hi
    for n_, g_over in q(db3, "SELECT n, g_over_n2 FROM farm106s_gate ORDER BY n"):
        assert round(g_over, 6) == GATE[n_]
        tot = q(db3, "SELECT SUM(c * c) FROM farm106s_scales WHERE m BETWEEN ? AND ?", (n_, 9 * n_ - 1))[0][0]
        assert abs(tot / n_ ** 2 - GATE[n_]) < 5e-7
    assert q(db3, "SELECT max(m), count(*) FROM farm106s_scales")[0] == (6560, 6560)
    gb = np.array([v for (v,) in q(db3, "SELECT g FROM farm106s_null ORDER BY n")], dtype=np.int64)
    assert set(gb.tolist()) <= {-1, 0, 1}
    for R in range(1, R4 + 1):
        bad = q(db3, "SELECT count(*) FROM farm106s_null x JOIN farm106s_null y ON x.n + y.n = ? WHERE x.g != -y.g", (9 ** R,))[0][0]
        assert bad == 0, R                                                                     # g(9^R - n) = -g(n)
        n_ = 9 ** R
        assert abs(float(np.dot(gb[:n_].astype(np.float64), np.sin(np.pi * np.arange(1, n_ + 1) / n_)))) < 1e-9 * n_
    assert q(db3, "SELECT sg FROM farm106s_null WHERE n = 6561")[0][0] == 1

print("EGOR: walk 1 .. 9^4 -> release 1 (farm091) -> release 2 (farm099) -> release 3 (farm106s_levels, _scales, _gate, _null); inherited", CHECKED3)
print("certified from the ledger: C(9^r) in", [(float(CERT[r][0]), float(CERT[r][1])) for r in range(1, 5)])
print("C^2/N in", [(float(CERT[r][2]), float(CERT[r][3])) for r in range(1, 5)], "-- FARM 106-S's printed values inside, levels 1-4")
print("G_N/N^2 from the published scales:", GATE, "; null sequence antisymmetric at 9, 81, 729, 6561, C_g = 0")
print("all assertions passed")
