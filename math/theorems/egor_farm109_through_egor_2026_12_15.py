# CLASS: COMPUTATION
"""
The owner, 2026-12-15: "run FARM 109 through EGOR", with EGOR's replay of the FARM 109 archive (computed in the owner's EGOR; word for word in
records/pasted_farm109_archive_replay_as_given_2026_12_15.md). FARM 109 is audited in pasted_farm109_ghost_sieve_audit_2026_12_15.py; Layer 4
went through EGOR in egor_layer4_through_egor_2026_12_15.py.

1. THROUGH EGOR. The engine walk 1 .. 9^4 (plant 1, run 6,560) and release 1 EGOR_LAYER4 (layer4_orbit, layer4_control, layer4_residue) are rebuilt
   as in the Layer 4 run; release 1 is the parent of a second V6.8 release EGOR_FARM109, frozen by the backup API, pinned by SHA-256 and migrated
   with four new tables, inheriting every object and typed row of the walk and of EGOR_LAYER4 unchanged:
     farm109_repetition(l, word, x, val, fixed, k_bound, k_run)  every word of length 1..7 against x = 1..256 (the archive's experiment):
                                                                 val = (D - A) x - B, k_bound = floor(nu_2(val)/L), k_run = repetitions observed
     farm109_words(l, word, r, u, cls)                           every word of length 1..16: r_L, U_L (NULL = no contracting prefix), class
     farm109_factor(j, margin)                                   j = 1..100,000: log(1 + 1/j) - 6 log(1 + 1/(6j + 3))
     farm109_prefix(x0, n, a, peak)                              x0 = 2..10,000: steps to 1 (the archive's prefixes), odd steps, peak
   manifest, package, publish once; a second publish is refused; EGOR's triggers come through both releases.
2. FARM 109 FROM THE LEDGER (read back by SQL from the published release):
   repetition: 65,024 = 256 x 254 rows; 6 fixed (val = 0): OE, OEOE, OEOEOE at x = 1 and EO, EOEO, EOEOEO at x = 2 -- the 1 -> 2 cycle;
     on the other 65,018, k_run = k_bound on every row (the largest k equals floor(nu_2/L), the audit's addition, on the archive's own cases);
     the longest run is k = 8, twice: E at x = 256 = 2^8 and O at x = 255 (nu_2(255 + 1) = 8);
   words: 131,070 rows; census by GROUP BY = 12/1/3, 236/1/19, 3,869/1/226, 15,649/1/734, 63,421/1/2,114 at L = 4, 8, 12, 14, 16; the unbounded
     column L = 1..16 = OEIS A076227; the one finite class at every L = 2..16 is the first L letters of OEOE... (the orbit 1 -> 2 -> 1) with r = U = 1;
     lifting r_(L+1) - r_L in {0, 2^L} on all 131,068 parent -> child pairs; each r_L follows its word;
   factor: 100,000 rows, margin > 0 on every row and (6j + 4)^6 j <= (6j + 3)^6 (j + 1) recomputed for every published j;
   prefix: 9,999 rows, sum n = 567,644, max n = 165 at x0 = 6171; each published (x0, n, a) re-walked: T^n(x0) = 1 first at n, a odd steps;
     2^(6N) x_N^6 <= x_0^6 3^(6a)(a + 1) on all 567,644 prefixes, with equality exactly on the 9,995 all-even prefixes (a = 0;
     9,995 = sum of nu_2(x0) = 10,000 - 5, the five 1s of 10,000 in binary);
   ledger: 65,024 + 131,070 + 100,000 + 567,644 = 863,738 counted from the four published tables -- FARM 109's total.
The archive's SHA-256 8c4930e009f16e410673b403bae4190d017c6c80ac2bb6dcb89a63abe8940f08 (FARM_109_harvest.zip, 5,117 bytes) is kept as given;
recomputing it needs the zip itself.

FALSIFICATION: any assertion failing.
"""
import math
import pathlib
import sqlite3
import sys
import tempfile
import zipfile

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
    db, checked, files = release(db1, td, TB2, "EGOR_FARM109")
    CHECKED = checked
    assert checked == (21, 7, 52525) and 52525 == 45921 + 6561 + 32 + 11, checked                  # walk + EGOR_LAYER4 inherited unchanged
    assert files == ["egor.sqlite", "farm109_factor.csv", "farm109_prefix.csv", "farm109_repetition.csv", "farm109_words.csv"], files
    w_ = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db)).backup(w_)
    try:
        w_.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w_.close()
    assert stopped                                                                           # EGOR's triggers came through both releases

    # ---- repetition, read back ----------------------------------------------------------------------------------------------------
    NREP = q(db, "SELECT count(*) FROM farm109_repetition")[0][0]
    assert NREP == 65024 == 256 * sum(2 ** L for L in range(1, 8)) == 256 * 254
    FIXED = q(db, "SELECT word, x FROM farm109_repetition WHERE fixed = 1 ORDER BY l, word")
    assert FIXED == [("EO", 2), ("OE", 1), ("EOEO", 2), ("OEOE", 1), ("EOEOEO", 2), ("OEOEOE", 1)], FIXED
    assert q(db, "SELECT count(*) FROM farm109_repetition WHERE fixed = 0")[0][0] == 65018
    assert q(db, "SELECT count(*) FROM farm109_repetition WHERE fixed = 0 AND k_run != k_bound")[0][0] == 0
    assert q(db, "SELECT min(k_run) FROM farm109_repetition WHERE fixed = 1")[0][0] == 64                # the 1 -> 2 cycle repeats forever
    KMAX = q(db, "SELECT max(k_run) FROM farm109_repetition WHERE fixed = 0")[0][0]
    assert KMAX == 8 and q(db, "SELECT word, x FROM farm109_repetition WHERE fixed = 0 AND k_run = 8 ORDER BY word") == [("E", 256), ("O", 255)]
    for L, word, x, val, fixed, kb, kr in q(db, "SELECT * FROM farm109_repetition WHERE fixed = 0"):
        w = word_bits(word)
        A, B, D = affine(w)
        assert int(val) == (D - A) * x - B and kb == nu2(int(val)) // L and int(val) % D ** kr == 0
        z = x
        for _ in range(kr):
            assert follows(z, w)
            for _ in w:
                z = T(z)
        assert not follows(z, w)                                                             # the (k_run + 1)-th repetition fails
    # ---- words, read back ---------------------------------------------------------------------------------------------------------
    assert q(db, "SELECT count(*) FROM farm109_words")[0][0] == 131070 == 2 ** 17 - 2
    CEN = {}
    for L, cls, c in q(db, "SELECT l, cls, count(*) FROM farm109_words GROUP BY l, cls"):
        CEN.setdefault(L, {})[cls] = c
    TABLE = {4: (16, 12, 3), 8: (256, 236, 19), 12: (4096, 3869, 226), 14: (16384, 15649, 734), 16: (65536, 63421, 2114)}
    for L, (tot, rej, unb) in TABLE.items():
        assert sum(CEN[L].values()) == tot and CEN[L]["ghost"] == rej and CEN[L]["unbounded"] == unb and CEN[L]["finite"] == 1
    A076227 = [1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734, 1295, 2114]                # oeis.org/A076227, n = 1..16
    assert [CEN[L].get("unbounded", 0) for L in range(1, 17)] == A076227
    FIN = q(db, "SELECT l, word, r, u FROM farm109_words WHERE cls = 'finite' ORDER BY l")
    assert FIN == [(L, ("OE" * 8)[:L], 1, 1) for L in range(2, 17)], FIN                       # the orbit of 1, L = 2..16
    R = {word: r for word, r in q(db, "SELECT word, r FROM farm109_words")}
    lifts = 0
    for word, r in R.items():
        L = len(word)
        if L < 16:
            for c in "OE":
                assert R[word + c] - r in (0, 2 ** L)
                lifts += 1
        assert 1 <= r <= 2 ** L and follows(r, word_bits(word))
    assert lifts == 131068
    # ---- factor, read back --------------------------------------------------------------------------------------------------------
    assert q(db, "SELECT count(*), min(margin) > 0, min(j), max(j) FROM farm109_factor")[0] == (100000, 1, 1, 100000)
    for (j,) in q(db, "SELECT j FROM farm109_factor"):
        assert (6 * j + 4) ** 6 * j <= (6 * j + 3) ** 6 * (j + 1)
    # ---- prefixes, read back ------------------------------------------------------------------------------------------------------
    assert q(db, "SELECT count(*), sum(n) FROM farm109_prefix")[0] == (9999, 567644)
    NMAX, NARG = q(db, "SELECT n, x0 FROM farm109_prefix ORDER BY n DESC, x0 LIMIT 1")[0]
    assert (NMAX, NARG) == (165, 6171)
    checks = equal = 0
    for x0, n, a_tot, peak in q(db, "SELECT x0, n, a, peak FROM farm109_prefix"):
        x, a, pk, seen = x0, 0, x0, {x0}
        for N in range(1, n + 1):
            a += x & 1
            x = T(x)
            pk = max(pk, x)
            assert (x == 1) == (N == n) and x not in seen                                      # 1 reached first at n, states distinct
            seen.add(x)
            lhs, rhs = 2 ** (6 * N) * x ** 6, x0 ** 6 * 3 ** (6 * a) * (a + 1)
            assert lhs <= rhs and (lhs == rhs) == (a == 0)
            checks += 1
            equal += lhs == rhs
        assert a == a_tot and pk == peak
    assert checks == 567644
    EQUAL = equal
    assert EQUAL == 9995 == 10000 - bin(10000).count("1")                                    # sum of nu_2(x0), x0 <= 10,000 (Legendre)
    # ---- the ledger ---------------------------------------------------------------------------------------------------------------
    TOTAL = NREP + q(db, "SELECT count(*) FROM farm109_words")[0][0] + q(db, "SELECT count(*) FROM farm109_factor")[0][0] + checks
    assert TOTAL == 863738

print("EGOR: walk 1 .. 9^4 -> EGOR_LAYER4 -> EGOR_FARM109 (repetition, words, factor, prefix); checked", CHECKED)
print("repetition: 65,024 rows, 6 fixed (OE^k at 1, EO^k at 2), k_run = floor(nu_2/L) on all 65,018 others; largest k_run", KMAX)
print("words: 131,070; census right at 4, 8, 12, 14, 16; unbounded = A076227; finite = OEOE.. (L = 2..16), r = U = 1; 131,068 lifts in {0, 2^L}")
print("factor: 100,000 j, margin > 0; prefix: 9,999 starts, 567,644 checks, max 165 at 6171, equality on %d all-even prefixes" % EQUAL)
print("ledger from the published tables: 863,738")
print("all assertions passed")
