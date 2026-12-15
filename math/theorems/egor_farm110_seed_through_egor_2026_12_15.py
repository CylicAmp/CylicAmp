# CLASS: COMPUTATION
"""
The owner, 2026-12-15: "run FARM 110 through EGOR". FARM 110 is in the repository only as the seed at the end of FARM 109
(records/pasted_farm109_ghost_sieve_as_given_2026_12_15.md, "Next RSL seed -- FARM 110"): combine residue lifting r_(L+1) in {r_L, r_L + 2^L},
repetition rigidity 2^(kL) | (D - A)x - B and the growth restriction 3^(6a)(a + 1) >= 2^(6N); target: every hypothetical nonperiodic,
nonconvergent branch has lim r_L = infinity. No FARM 110 output came with the message; this file runs that seed. FARM 109 itself:
pasted_farm109_ghost_sieve_audit_2026_12_15.py and egor_farm109_through_egor_2026_12_15.py.

1. THROUGH EGOR. Walk 1 .. 9^4 -> EGOR_LAYER4 -> EGOR_FARM109 (rebuilt as in those runs) -> a third V6.8 release EGOR_FARM110, frozen, pinned,
   migrated, packaged and published once (a second publish is refused), inheriting 25 objects, 11 tables, 358,618 typed rows unchanged:
     farm110_levels(l, unbounded, finite, growth_words, growth_fail, lift_fail, rep_fail, m)   the residue tree, L = 1..24
     farm110_records(n, sigma)                                                               stopping-time records, n <= 2,000,000
     farm110_periodic(u, w, a, x, r64)                  eventually periodic survivor branches u w^oo (|u| <= 3, w primitive, |w| <= 10)
2. RESULTS (read back by SQL from the published release):
   (a) The tree. A ghost class stays ghost below (r_L only rises, U_L only falls), so only non-ghost classes are followed. Unbounded classes
       L = 1..24 = OEIS A076227 (1, 1, 2, 3, 4, 8, ..., 2,114 at 16, ..., 286,581 at 24); finite classes: exactly 1 at every L = 2..24, the
       class of 1 (OEOE...), none at L = 1.
   (b) The three constraints remove 0 classes. On every unbounded class the growth restriction holds at every prefix (3^a > 2^N gives it),
       lifting holds on every parent -> child edge, and repetition rigidity holds on every repeated factor w^k, k >= 2 (checked L <= 16).
       They are true of every finite branch, so by themselves they cannot force lim r_L = infinity.
   (c) The growth restriction alone keeps more words than the residue sieve: words with every prefix passing it number 1, 1, 2, 3, 6, 10, 15,
       30, 51, 79, 158, 273, 546, 979, 1627, 3254, 5810, 11620, 21274, 36510, 73020, 132641, 226216, 452432 (L = 1..24) -- 3,254 against 2,114
       at L = 16, 452,432 against 286,581 at L = 24 (this sequence is not in OEIS, searched 2026-12-15).
   (d) m(L) = the smallest member >= 2 of a non-ghost class at level L = the smallest n >= 2 with T^j(n) >= n for every j <= L:
       3 (L = 1-3), 7 (4-6), 27 (7-58), 703 (59-80), 10087 (81-104), 35655 (105-134), 270271 (135-163), 362343 (164), 381727 (165-172),
       626331 (173-175), 1027431 (176-182), 1126015 (183-223) -- from the tree for L <= 24 and from the records for L <= 223, equal where both
       apply. The record starts are OEIS A060412 and their stopping times A060413 (same (3x + 1)/2 step); the walk's ledger gives the first five.
   (e) PROVEN: by lifting, r_L never decreases along a branch, so it stabilizes or tends to infinity; it stabilizes at n exactly when n follows
       the branch, and on a non-ghost branch that n never descends below itself. So
         every non-ghost branch except (OE)^oo escapes  <=>  every n >= 2 descends  <=>  m(L) -> infinity  <=>  the Collatz conjecture
       (every n reaches 1 by strong induction). FARM 110's target taken over all non-ghost branches is the whole conjecture; restricted to
       nonperiodic branches it is "no divergent orbit" (an integer branch that is eventually periodic is in a cycle, by repetition rigidity).
   (f) ADDED, PROVEN: every eventually periodic survivor branch u w^oo escapes. Its 2-adic point is x = (D_u x* - B_u)/A_u with
       x* = -B_w/(A_w - D_w) < 0, a negative rational p/q (q odd); r_n = x mod 2^n and r_n q - p > 0 give r_n >= (2^n + p)/q -> infinity.
       Checked on 504 branches (137 purely periodic), n <= 64. So inside the survivor tree the qualifier "nonperiodic" is automatic: only an
       aperiodic branch could stabilize there, and that is the open case FARM 110 names.

FALSIFICATION: any assertion failing.
"""

import math
import pathlib
import sqlite3
import sys
import tempfile
import zipfile
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402
from tools.egor_release import ReleaseBlocked, freeze, migrate, package, publish, sha256, verify_manifest  # noqa: E402

N4 = 9 ** 4


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def stop(n):
    if n == 1:
        return None
    x, a, B, j = n, 0, 0, 0
    while True:
        s = x & 1
        B = 3 ** s * B + s * 2 ** j
        a += s
        j += 1
        x = T(x)
        if x < n:
            return j, a, B, x


def odd_run(n):
    k, x = 0, n
    while x & 1:
        k += 1
        x = T(x)
    return k


def nu2(m):
    m = abs(m)
    return (m & -m).bit_length() - 1


def affine(word):
    a = B = 0
    for j, s in enumerate(word):
        B = 3 ** s * B + s * 2 ** j
        a += s
    return 3 ** a, B, 2 ** len(word)


def follows(x, word):
    for s in word:
        if (x & 1) != s:
            return False
        x = T(x)
    return True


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


def word_str(w):
    return "".join("EO"[s] for s in w)


def word_bits(s):
    return tuple(1 if c == "O" else 0 for c in s)


with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)
    live = td / "egor.sqlite"
    e = Engine(live)
    e.plant(1)
    assert e.run(N4 - 1) == N4 - 1
    e.db.commit()
    order = [v for (v,) in e.db.execute("SELECT value FROM seeds ORDER BY seq")]
    assert order == list(range(1, N4 + 1))
    e.close()

    # ---- release 1: EGOR_LAYER4, as in the Layer 4 run -----------------------------------------------------------------------------
    ORB = []
    for n in order:
        st = stop(n)
        if st is None:
            ORB.append((n, None, None, None, None, odd_run(n)))
        else:
            j, a, B, _ = st
            ORB.append((n, j, a, str(B), str(B // (2 ** j - 3 ** a)), odd_run(n)))
    CTL = []
    for L in range(1, 17):
        for start in (0, 1):
            lab, v, a, B = [1, 0], start, 0, 0
            for j in range(L):
                s = lab[v]
                B = 3 ** s * B + s * 2 ** j
                a += s
                v = 1 - v
            ok = 3 ** a < 2 ** L
            CTL.append((L, "O" if start == 0 else "E", a, str(B), str(B // (2 ** L - 3 ** a)) if ok else None, int(ok)))
    RES = []
    for k in range(1, 12):
        edges = {(n % 2 ** k, T(n) % 2 ** k, n & 1) for n in order}
        RES.append((k, len({u for u, _, _ in edges} | {v for _, v, _ in edges}), len(edges), int((2 ** k - 1, 2 ** k - 1, 1) in edges)))
    TB1 = [("layer4_orbit", [("n", "INTEGER PRIMARY KEY"), ("sigma", "INTEGER"), ("a", "INTEGER"), ("b", "TEXT"), ("cutoff", "TEXT"),
                             ("odd_run", "INTEGER NOT NULL")], ORB),
           ("layer4_control", [("l", "INTEGER"), ("start", "TEXT"), ("a", "INTEGER"), ("b", "TEXT"), ("m", "TEXT"), ("all_contract", "INTEGER")], CTL),
           ("layer4_residue", [("k", "INTEGER PRIMARY KEY"), ("nodes", "INTEGER"), ("edges", "INTEGER"), ("o_selfloop", "INTEGER")], RES)]
    db1, checked1, _ = release(live, td, TB1, "EGOR_LAYER4")
    assert checked1 == (18, 4, 45921), checked1

    # ---- release 2: EGOR_FARM109 ---------------------------------------------------------------------------------------------------
    REP = []
    for L in range(1, 8):
        for m in range(2 ** L):
            w = tuple((m >> i) & 1 for i in range(L))
            A, B, D = affine(w)
            for x in range(1, 257):
                val = (D - A) * x - B
                k, z = 0, x
                while k < 64 and follows(z, w):
                    for _ in w:
                        z = T(z)
                    k += 1
                REP.append((L, word_str(w), x, str(val), int(val == 0), None if val == 0 else nu2(val) // L, k))
    WORDS = []
    stack = [(0, 1, 0, None, ())]
    while stack:
        L, A, B, U, w = stack.pop()
        if L == 16:
            continue
        for s in (0, 1):
            A2, B2, L2 = A * 3 ** s, 3 ** s * B + s * 2 ** L, L + 1
            D2 = 2 ** L2
            U2 = U
            if A2 < D2:
                v = B2 // (D2 - A2)
                U2 = v if U2 is None else min(U2, v)
            r = (-B2 * pow(A2, -1, D2)) % D2 or D2
            cls = "unbounded" if U2 is None else ("ghost" if r > U2 else "finite")
            WORDS.append((L2, word_str(w + (s,)), r, U2, cls))
            stack.append((L2, A2, B2, U2, w + (s,)))
    FAC = [(j, math.log1p(1 / j) - 6 * math.log1p(1 / (6 * j + 3))) for j in range(1, 100001)]
    PRE = []
    for x0 in range(2, 10001):
        x, n, a, peak = x0, 0, 0, x0
        while x != 1:
            a += x & 1
            x = T(x)
            n += 1
            peak = max(peak, x)
        PRE.append((x0, n, a, peak))
    TB2 = [("farm109_repetition", [("l", "INTEGER"), ("word", "TEXT"), ("x", "INTEGER"), ("val", "TEXT"), ("fixed", "INTEGER"),
                                   ("k_bound", "INTEGER"), ("k_run", "INTEGER")], REP),
           ("farm109_words", [("l", "INTEGER"), ("word", "TEXT"), ("r", "INTEGER"), ("u", "INTEGER"), ("cls", "TEXT")], WORDS),
           ("farm109_factor", [("j", "INTEGER PRIMARY KEY"), ("margin", "REAL")], FAC),
           ("farm109_prefix", [("x0", "INTEGER PRIMARY KEY"), ("n", "INTEGER"), ("a", "INTEGER"), ("peak", "INTEGER")], PRE)]
    db2, checked2, files2 = release(db1, td, TB2, "EGOR_FARM109")
    assert checked2 == (21, 7, 52525) and 52525 == 45921 + 6561 + 32 + 11, checked2                 # as in the FARM 109 run
    assert files2 == ["egor.sqlite", "farm109_factor.csv", "farm109_prefix.csv", "farm109_repetition.csv", "farm109_words.csv"], files2

    # ---- release 3: EGOR_FARM110 -- the FARM 110 seed ------------------------------------------------------------------------------
    LMAX = 24
    A076227 = [1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734, 1295, 2114, 4228, 7495, 14990, 27328, 46611, 93222, 168807, 286581]

    def rep_fail(word, r):
        """Repetition rigidity on one class: every factor w^k (k >= 2) at position p must give 2^(k|w|) | (D_w - A_w) x_p - B_w."""
        xs, z = [], r
        for s in word:
            xs.append(z)
            z = T(z)
        bad, n = 0, len(word)
        for p in range(n):
            for ell in range(1, (n - p) // 2 + 1):
                w = word[p:p + ell]
                k = 1
                while word[p + k * ell:p + (k + 1) * ell] == w:
                    k += 1
                if k >= 2:
                    A, B, D = affine(w)
                    val = (D - A) * xs[p] - B
                    bad += val != 0 and val % D ** k != 0
        return bad

    GROW = [0]                                                                                   # the growth restriction alone, by a only
    GW = {}
    for L in range(1, LMAX + 1):
        GROW = [a + s for a in GROW for s in (0, 1) if 3 ** (6 * (a + s)) * (a + s + 1) >= 2 ** (6 * L)]
        GW[L] = len(GROW)
    LEV = []
    level = [(0, 0, None, (), None)]                                                             # non-ghost classes: (a, B, U, word, r)
    for L in range(1, LMAX + 1):
        nxt, unb, fin, gfail, lfail, mvals = [], 0, 0, 0, 0, []
        rfail = 0 if L <= 16 else None
        for a, B, U, w, r_par in level:
            for s in (0, 1):
                a2, B2 = a + s, 3 ** s * B + s * 2 ** (L - 1)
                A2, D2 = 3 ** a2, 2 ** L
                U2 = U
                if A2 < D2:
                    v = B2 // (D2 - A2)
                    U2 = v if U2 is None else min(U2, v)
                r = (-B2 * pow(A2, -1, D2)) % D2 or D2
                if U2 is not None and r > U2:
                    continue                                                                     # ghost: r only grows and U only falls below it
                w2 = w + (s,)
                if r_par is not None and r - r_par not in (0, 2 ** (L - 1)):
                    lfail += 1
                if U2 is None:
                    unb += 1
                    gfail += 3 ** (6 * a2) * (a2 + 1) < 2 ** (6 * L)
                    if L <= 16:
                        rfail += rep_fail(w2, r)
                else:
                    fin += 1
                low = r if r >= 2 else r + D2                                                    # smallest member >= 2
                if U2 is None or low <= U2:
                    mvals.append(low)
                nxt.append((a2, B2, U2, w2, r))
        level = nxt
        LEV.append((L, unb, fin, GW[L], gfail, lfail, rfail, min(mvals)))
    REC, best = [], 0
    for n in range(2, 2 * 10 ** 6 + 1):
        x, j = n, 0
        while True:
            x = T(x)
            j += 1
            if x < n:
                break
        if j > best:
            best = j
            REC.append((n, j))

    def prim(w):
        return all(w != w[:d] * (len(w) // d) for d in range(1, len(w)) if len(w) % d == 0)

    def noncontracting(w):
        a = 0
        for j, s in enumerate(w, 1):
            a += s
            if 3 ** a < 2 ** j:
                return False
        return True

    PER = []
    for lw in range(1, 11):
        for m in range(2 ** lw):
            w = tuple((m >> i) & 1 for i in range(lw))
            if not prim(w):
                continue
            for lu in range(0, 4):
                for mu in range(2 ** lu):
                    u = tuple((mu >> i) & 1 for i in range(lu))
                    if lu and u[-1] == w[-1]:
                        continue                                                                 # canonical: u w^oo not = u' w'^oo with u' shorter
                    Aw, Bw, Dw = affine(w)
                    if Aw < Dw or not noncontracting(u + w):
                        continue                                                                 # A_w > D_w and u w non-contracting: u w^oo is
                    Au, Bu, Du = affine(u)                                                       # non-contracting at every length
                    xs = Fraction(-Bw, Aw - Dw)                                                  # the 2-adic fixed point of w: negative
                    xr = (Du * xs - Bu) / Au                                                     # the branch's 2-adic point
                    p, qd = xr.numerator, xr.denominator
                    assert p < 0 and qd % 2 == 1
                    word = (u + w * 64)[:64]
                    rs = []
                    for n in range(1, 65):
                        A, B, D = affine(word[:n])
                        r = (-B * pow(A, -1, D)) % D or D
                        assert (r * qd - p) % D == 0 and r * qd - p >= D                         # r_n = x mod 2^n, so r_n >= (2^n + p)/q
                        rs.append(r)
                    assert all(x <= y for x, y in zip(rs, rs[1:])) and rs[-1] > 2 ** 60 // qd
                    PER.append((word_str(u), word_str(w), sum(w), "%d/%d" % (p, qd), str(rs[-1])))
    TB3 = [("farm110_levels", [("l", "INTEGER PRIMARY KEY"), ("unbounded", "INTEGER"), ("finite", "INTEGER"), ("growth_words", "INTEGER"),
                               ("growth_fail", "INTEGER"), ("lift_fail", "INTEGER"), ("rep_fail", "INTEGER"), ("m", "INTEGER")], LEV),
           ("farm110_records", [("n", "INTEGER PRIMARY KEY"), ("sigma", "INTEGER")], REC),
           ("farm110_periodic", [("u", "TEXT"), ("w", "TEXT"), ("a", "INTEGER"), ("x", "TEXT"), ("r64", "TEXT")], PER)]
    db, checked, files = release(db2, td, TB3, "EGOR_FARM110")
    CHECKED = checked
    assert checked == (25, 11, 358618) and 358618 == 52525 + 65024 + 131070 + 100000 + 9999, checked   # all of EGOR_FARM109
    assert files == ["egor.sqlite", "farm110_levels.csv", "farm110_periodic.csv", "farm110_records.csv"], files
    w_ = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db)).backup(w_)
    try:
        w_.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w_.close()
    assert stopped                                                                           # EGOR's triggers came through all three releases

    # ---- FARM 110 read back --------------------------------------------------------------------------------------------------------
    LV = q(db, "SELECT l, unbounded, finite, growth_words, growth_fail, lift_fail, rep_fail, m FROM farm110_levels ORDER BY l")
    assert [r[1] for r in LV] == A076227                                                        # the survivor tree = A076227, L = 1..24
    assert sum(r[4] for r in LV) == 0 and sum(r[5] for r in LV) == 0 and sum(r[6] for r in LV if r[6] is not None) == 0
    assert all(r[3] >= r[1] for r in LV)
    GROWTH = {r[0]: r[3] for r in LV}
    FIN = [r[2] for r in LV]
    MT = [r[7] for r in LV]
    REC_ = q(db, "SELECT n, sigma FROM farm110_records ORDER BY n")
    assert REC_ == [(2, 1), (3, 4), (7, 7), (27, 59), (703, 81), (10087, 105), (35655, 135), (270271, 164), (362343, 165), (381727, 173),
                    (626331, 176), (1027431, 183), (1126015, 224)]                              # OEIS A060412 / A060413
    walk, best = [], 0
    for n, sg in q(db, "SELECT n, sigma FROM layer4_orbit WHERE n >= 2 ORDER BY n"):
        if sg > best:
            best = sg
            walk.append((n, sg))
    assert walk == REC_[:5]                                                                     # the walk's own ledger gives the first five

    def m_of(L):
        return next(n for n, sg in REC_ if sg > L)

    assert MT == [m_of(L) for L in range(1, LMAX + 1)]                                           # tree minimum = smallest n >= 2 with sigma > L
    M_RUNS = []
    for L in range(1, 224):
        if not M_RUNS or M_RUNS[-1][0] != m_of(L):
            M_RUNS.append([m_of(L), L, L])
        M_RUNS[-1][2] = L
    PR = q(db, "SELECT u, w, a, x, r64 FROM farm110_periodic")
    for u, w, a, x, r64 in PR:
        p, qd = (int(t) for t in x.split("/"))
        word = (word_bits(u) + word_bits(w) * 64)[:64]
        A, B, D = affine(word)
        r = (-B * pow(A, -1, D)) % D or D
        assert r == int(r64) and (r * qd - p) % 2 ** 64 == 0 and r * qd - p >= 2 ** 64 and p < 0
        assert noncontracting(word)
    NPER = len(PR)
    NPURE = sum(1 for row in PR if row[0] == "")
    assert (NPER, NPURE) == (504, 137)
    assert FIN == [0] + [1] * 23
    assert [GROWTH[L] for L in range(1, 25)] == [1, 1, 2, 3, 6, 10, 15, 30, 51, 79, 158, 273, 546, 979, 1627, 3254, 5810, 11620, 21274, 36510,
                                                  73020, 132641, 226216, 452432]
    assert [tuple(r) for r in M_RUNS] == [(3, 1, 3), (7, 4, 6), (27, 7, 58), (703, 59, 80), (10087, 81, 104), (35655, 105, 134),
                                          (270271, 135, 163), (362343, 164, 164), (381727, 165, 172), (626331, 173, 175), (1027431, 176, 182),
                                          (1126015, 183, 223)]

print("EGOR: walk 1 .. 9^4 -> EGOR_LAYER4 -> EGOR_FARM109 -> EGOR_FARM110 (levels, records, periodic); checked", CHECKED)
print("survivor tree L = 1..24 = A076227; the three constraints remove 0 classes; growth alone keeps", GROWTH[16], "words at L = 16,", GROWTH[24], "at L = 24")
print("finite classes per level:", FIN)
print("m(L) = smallest n >= 2 not descending in L steps:", [tuple(r) for r in M_RUNS])
print("eventually periodic survivor branches checked: %d (%d purely periodic); every one escapes, r_64 >= (2^64 + p)/q" % (NPER, NPURE))
print("all assertions passed")
