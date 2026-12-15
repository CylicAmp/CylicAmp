# CLASS: COMPUTATION
"""
The owner, 2026-12-15: "run FARM 099 through EGOR", with EGOR's evidence ledger for FARM 099 (six rows: exact parameter formulas, integer overflow
absence, Lemma 78's error bound, mutation reproduction, the structural survival mechanism, the asymptotic RH Fourier bound). FARM 099 is audited in
pasted_farm099_certified_fourier_diamond_audit_2026_12_15.py; FARM 091 went through EGOR in egor_farm091_through_egor_2026_12_15.py.

1. THROUGH EGOR. The engine walk 1 .. 9^4 (plant 1, run 6,560; population 6,561) and the FARM 091 release (table farm091(n, a3, s3)) are rebuilt; that
   published file is the parent of a second V6.8 release: frozen by the backup API, pinned by SHA-256, and migrated with two new tables --
   farm099_levels(level, n, t, m, d, e, l_lo, l_hi) and farm099_freq(level, j, b2_lo, b2_hi) -- inheriting every object and typed row of the first
   release unchanged (farm091 included); manifest, package, publish once; the second publish is refused.
2. FARM 099 FROM THE LEDGER, CERTIFIED. b_n = 2 s3(n) - T read from the published farm091 table; cos and sin of pi k / 6561 enclosed by mpmath's
   outward-rounded interval arithmetic and scaled to integers at 2^40; Re B_j and Im B_j summed as exact integer intervals; |B_j|^2 and
   L_N/N^2 = (1/N^3) sum_{odd j <= sqrt N} |B_j|^2 as exact rational intervals, each under 10^-12 wide:
     level 1 0.162004289453, 2 0.024849602151, 3 0.069500706624, 4 0.030077400411
   each inside FARM 099's interval; the level-3 rebound is certified here too (level 2's upper end < level 3's lower end), and level 4 < level 3.
   M = max |b_n| read by SQL from the ledger: 3, 7, 33, 54.
3. EGOR'S LEDGER ROWS:
   row 1 right: D = 6 ceil(log2 2N) = 30 48 66 84 102 126 144 and E = 3 + 2D + s(4D + 6) with s = 2r radix-3 stages (N = 3^(2r)) = 315 891 1755 2907
     4347 6375 8439; E_7 + D_7 = 8,439 + 144 = 8,583. More: with Q = 2^31 and M = max |b_n| these reproduce FARM 099's table -- rounding the exact
     B_j / (N M) to the Q-grid and applying Lemma 79 gives every lower and upper end of all seven rows to within 1.6 x 10^-8 (the rows are printed to
     10^-8, rounded outward).
   row 2: the numbers are right -- M_7 = 1,779, M_7 Q = 1,779 x 2^31 = 3,820,373,409,792 = 3.82e12 < 2^63 - 1; Q/1000 = 2,147,483 (2^31 = 2,147,483,648);
     8,583 << 2,147,483. The premise bounds the inputs; whether int64 holds inside a butterfly (an intermediate times a root-table entry is up to
     Q^2 = 2^62, and a radix-3 butterfly adds three such terms) needs the transform code, which is not in the message.
   row 3: consistent -- every one of the seven certified intervals contains the true value (all seven, FARM 099 audit) and the formula reproduces every
     width; the induction itself did not come with the message.
   row 4: 20/27 right -- 7 of the 27 three-cell energies do not depend on the root, so 20 is the most a corrupted root can be caught on; 192/243 needs
     the sample and the corruption.
   row 5: not reproduced: over all 19,683 nine-cell sequences the exact root-free conditions hold for 19 (every Chebyshev coefficient 0), 351 (the
     energy rational), 835 (R_1 = 0), 891 or 1,521 (one reduced coefficient 0) -- at most 7.7%, against 51 of 243 = 21%; so the 51 depend on the sample
     and on the corruption's size, and c_1 is not defined in the message.
   row 6: right that it is open: by the FARM 099 audit, L_{9^r} = O(9^((2+eps) r)) is equivalent to RH.

FALSIFICATION: any assertion failing.
"""
import itertools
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
QB = 40                                                    # this file's own enclosure scale, 2^40
TABLE = {1: (0.16200408, 0.16200450), 2: (0.02484938, 0.02484982), 3: (0.06949876, 0.06950265), 4: (0.03007558, 0.03007922),
         5: (0.06509102, 0.06510511), 6: (0.03689110, 0.03690962), 7: (0.03513978, 0.03516618)}
D_ROW = [30, 48, 66, 84, 102, 126, 144]
E_ROW = [315, 891, 1755, 2907, 4347, 6375, 8439]
M_ROW = [3, 7, 33, 54, 257, 658, 1779]
Q = 2 ** 31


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


with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)

    # ---- 1. EGOR walk and the FARM 091 release (release 1) -------------------------------------------------------------------
    live = td / "egor.sqlite"
    e = Engine(live)
    assert e.db.execute("PRAGMA journal_mode=WAL").fetchone()[0] == "wal"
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

    # ---- 2. FARM 099 from the published ledger, certified ------------------------------------------------------------------------
    mpmath.iv.prec = 120
    COS_LO, COS_HI, SIN_LO, SIN_HI = [], [], [], []
    for k in range(2 * N4):                                    # angle pi k / 9^4
        ang = mpmath.iv.pi * k / N4
        c, sn = mpmath.iv.cos(ang), mpmath.iv.sin(ang)
        COS_LO.append(int(mpmath.floor(c.a.a * 2 ** QB)))
        COS_HI.append(int(mpmath.ceil(c.b.b * 2 ** QB)))
        SIN_LO.append(int(mpmath.floor(sn.a.a * 2 ** QB)))
        SIN_HI.append(int(mpmath.ceil(sn.b.b * 2 ** QB)))
    CL, CH, SL, SH = (np.array(x, dtype=np.int64) for x in (COS_LO, COS_HI, SIN_LO, SIN_HI))
    assert int((CH - CL).max()) <= 2 and int((SH - SL).max()) <= 2      # 2 where the value is on the 2^40 grid (cos pi/3 = 1/2)

    def ival(bv, lo_tab, hi_tab, idx):
        lo_c, hi_c = lo_tab[idx], hi_tab[idx]
        pos = bv > 0
        lo = int(np.sum(np.where(pos, bv * lo_c, bv * hi_c)))
        hi = int(np.sum(np.where(pos, bv * hi_c, bv * lo_c)))
        return lo, hi

    LEVELS, FREQ, CERT = [], [], {}
    for r in range(1, R4 + 1):
        n_ = 9 ** r
        T = q(db1, "SELECT s3 FROM farm091 WHERE n = ?", (n_,))[0][0]
        s3 = np.array([v for (v,) in q(db1, "SELECT s3 FROM farm091 WHERE n <= ? ORDER BY n", (n_,))], dtype=np.int64)
        bv = 2 * s3 - T
        M = q(db1, "SELECT MAX(ABS(2 * s3 - ?)) FROM farm091 WHERE n <= ?", (T, n_))[0][0]
        assert M == int(np.abs(bv).max()) == M_ROW[r - 1]
        assert int(np.abs(bv).max()) * 2 ** QB * n_ < 2 ** 62                                  # no int64 overflow in this file's sums
        nn = np.arange(1, n_ + 1, dtype=np.int64)
        lo_sum = hi_sum = 0
        for j in range(1, math.isqrt(n_) + 1, 2):
            idx = (j * nn * 9 ** (R4 - r)) % (2 * N4)                                       # pi j n / 9^r = pi (j n 9^(4-r)) / 9^4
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
        CERT[r] = (Llo, Lhi)

    # ---- release 2: FARM 099 on top of the FARM 091 release ----------------------------------------------------------------------
    LV = ("farm099_levels", [("level", "INTEGER PRIMARY KEY"), ("n", "INTEGER"), ("t", "INTEGER"), ("m", "INTEGER"), ("d", "INTEGER"), ("e", "INTEGER"),
                             ("l_lo", "TEXT"), ("l_hi", "TEXT")], LEVELS)
    FQ = ("farm099_freq", [("level", "INTEGER"), ("j", "INTEGER"), ("b2_lo", "TEXT"), ("b2_hi", "TEXT")], FREQ)
    db2, checked2, files2 = release(db1, td, [LV, FQ], "EGOR_FARM099")
    assert checked2 == (19, 5, 45921 + N4), checked2                                         # farm091 inherited row for row
    assert files2 == ["egor.sqlite", "farm099_freq.csv", "farm099_levels.csv"]
    assert q(db2, "SELECT count(*) FROM farm099_freq")[0][0] == 2 + 5 + 14 + 41
    w = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db2)).backup(w)
    try:
        w.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w.close()
    assert stopped                                                                             # EGOR's triggers came through both releases

    # ---- read FARM 099 back from release 2 -----------------------------------------------------------------------------------
    back = {}
    for r, lo_s, hi_s in q(db2, "SELECT level, l_lo, l_hi FROM farm099_levels ORDER BY level"):
        lo_f, hi_f = Fraction(lo_s), Fraction(hi_s)
        assert (lo_f, hi_f) == CERT[r]
        assert Fraction(TABLE[r][0]) < lo_f <= hi_f < Fraction(TABLE[r][1])                     # inside FARM 099's interval
        assert hi_f - lo_f < Fraction(1, 10 ** 12)
        back[r] = (lo_f, hi_f)
    assert back[2][1] < back[3][0] and back[4][1] < back[3][0]                                 # the level-3 rebound, certified here
    for r in range(1, 5):
        fft_val = Fraction([0.16200428945300913, 0.02484960215128744, 0.06950070662405158, 0.03007740041144347][r - 1])
        assert back[r][0] - Fraction(1, 10 ** 15) < fft_val < back[r][1] + Fraction(1, 10 ** 15)   # the FARM 099 audit's FFT value

# ---- 3. EGOR's ledger rows ----------------------------------------------------------------------------------------------------
assert [6 * math.ceil(math.log2(2 * 9 ** r)) for r in range(1, 8)] == D_ROW
assert [(2 * 9 ** r - 1).bit_length() * 6 for r in range(1, 8)] == D_ROW                       # the ceilings by integers
assert [3 + 2 * D + 2 * r * (4 * D + 6) for r, D in zip(range(1, 8), D_ROW)] == E_ROW
assert E_ROW[6] + D_ROW[6] == 8583 and 9 ** 7 == 3 ** 14
assert M_ROW[6] * Q == 3820373409792 and round(M_ROW[6] * Q / 1e12, 2) == 3.82 and M_ROW[6] * Q < 2 ** 63 - 1
assert Q // 1000 == 2147483 and 8583 < Q // 1000 and Q * Q == 2 ** 62 and 3 * Q * Q > 2 ** 63 - 1


def primes_upto(m):
    s_ = np.ones(m + 1, bool)
    s_[:2] = False
    for i in range(2, math.isqrt(m) + 1):
        if s_[i]:
            s_[i * i::i] = False
    return [int(p) for p in np.nonzero(s_)[0]]


N7 = 9 ** 7
IDX = np.arange(N7 + 1, dtype=np.int32)
a = np.ones(N7 + 1, np.int8)
a[0] = 0
prod = np.ones(N7 + 1, np.int32)
for p in primes_upto(math.isqrt(N7)):
    k, pk = 1, p
    while pk <= N7:
        prod[pk::pk] *= p
        if k % 3 in (0, 1):
            a[pk::pk] *= -1
        k, pk = k + 1, pk * p
    mm = N7 // (p * p)
    v = np.zeros(mm, np.int8)
    qq = p
    while qq <= mm:
        v[qq - 1::qq] += 1
        qq *= p
    view = a[p * p::p * p]
    view[(v % 3) == 0] = 0
a[prod < IDX] *= -1
del prod, IDX
S = np.cumsum(a, dtype=np.int64)
worst = 0.0
for r in range(1, 8):                                                                        # the parameters reproduce the table
    n_ = 9 ** r
    T = int(S[n_])
    b = 2 * S[1:n_ + 1] - T
    M = int(np.abs(b).max())
    assert M == M_ROW[r - 1]
    E = E_ROW[r - 1]
    x = np.zeros(2 * n_)
    x[1:n_ + 1] = b
    f = np.conj(np.fft.fft(x)[np.arange(1, math.isqrt(n_) + 1, 2)]) / (n_ * M)                 # f_j = B_j / (N M)
    rr, tt = np.round(Q * f.real), np.round(Q * f.imag)
    C = rr ** 2 + tt ** 2
    d = 2 * E * (np.abs(rr) + np.abs(tt)) + E ** 2
    lo = M ** 2 / (n_ * Q ** 2) * float(np.sum(np.maximum(0, C - d)))
    hi = M ** 2 / (n_ * Q ** 2) * float(np.sum(C + d))
    worst = max(worst, abs(lo - TABLE[r][0]), abs(hi - TABLE[r][1]))
assert worst < 1.7e-8, worst

# ---- rows 4 and 5: the census counts -------------------------------------------------------------------------------------------


def reduce_cubic(c):
    c = list(c)
    for deg in range(len(c) - 1, 2, -1):
        h = c[deg]
        if h:
            c[deg] = 0
            c[deg - 2] += h * Fraction(6, 8)
            c[deg - 3] += h * Fraction(1, 8)
    return tuple((c + [0, 0, 0])[:3])


CHEB = [[Fraction(1)], [Fraction(0), Fraction(1)]]
for m_ in range(2, 25):
    nxt = [Fraction(0)] + [2 * c for c in CHEB[-1]]
    for i_, c in enumerate(CHEB[-2]):
        nxt[i_] -= c
    CHEB.append(nxt)
COSR = [reduce_cubic(t) for t in CHEB]


def conditions(n_):
    js = [j for j in range(1, math.isqrt(n_) + 1) if j % 2]
    cnt = {"all Chebyshev 0": 0, "rational": 0, "R1 = 0": 0, "p1 = 0": 0, "p2 = 0": 0}
    for seq in itertools.product((-1, 0, 1), repeat=n_):
        Sx = list(itertools.accumulate(seq))
        bx = [2 * y - Sx[-1] for y in Sx]
        Rd = [sum(bx[i] * bx[i + dd] for i in range(n_ - dd)) for dd in range(n_)]
        p = [Fraction(0)] * 3
        coef = {}
        for j in js:
            for dd in range(1, n_):
                kk = (9 // n_) * j * dd
                coef[kk] = coef.get(kk, 0) + 2 * Rd[dd]
                for i_ in range(3):
                    p[i_] += 2 * Rd[dd] * COSR[kk][i_]
        cnt["all Chebyshev 0"] += all(v == 0 for v in coef.values())
        cnt["rational"] += p[1] == 0 and p[2] == 0
        cnt["R1 = 0"] += Rd[1] == 0
        cnt["p1 = 0"] += p[1] == 0
        cnt["p2 = 0"] += p[2] == 0
    return cnt


assert conditions(3)["all Chebyshev 0"] == 7                                                  # 27 - 7 = 20: row 4's 20/27
c9 = conditions(9)
assert c9 == {"all Chebyshev 0": 19, "rational": 351, "R1 = 0": 835, "p1 = 0": 891, "p2 = 0": 1521}, c9
assert max(c9.values()) / 19683 < 0.08 < Fraction(51, 243)                                    # none is near 51/243 = 21%

print("EGOR: walk 1 .. 9^4 -> release 1 (farm091) -> release 2 (farm099_levels, farm099_freq); %d objects, %d typed rows inherited" % (checked2[0], checked2[2]))
print("certified from the ledger: L_N/N^2 =", [float(back[r][0]) for r in range(1, 5)], "-- inside FARM 099's rows 1-4; rebound at 3 certified")
print("ledger row 1: D =", D_ROW, "E =", E_ROW, "; with Q = 2^31, M =", M_ROW, "all seven rows reproduced to %.1e" % worst)
print("row 5 counts over 19,683:", c9)
print("all assertions passed")
