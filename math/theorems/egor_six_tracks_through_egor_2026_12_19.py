# CLASS: COMPUTATION
"""
The owner, 2026-12-19: "run the six tracks through EGOR". The six tracks (pasted document, audited in
pasted_decade_lock_six_tracks_audit_2026_12_19.py) are written into EGOR's ledger and read back from the published release.

1. THROUGH EGOR. The engine walk 1 .. 9^4 (plant 1, run 6,560; seed order 1, 2, ..., 6561) is frozen by the backup API, pinned by SHA-256 and
   migrated into a release with five tables (inheriting the walk's 18 objects and 45,921 typed rows), then manifest, package, publish once
   (a second publish is refused):
     six_split(n, tr, tl, gap, tl37, tr_fix, tl_fix)   every seed: T_R(n) = floor(n/10) + last digit, T_L(n) = first digit + the rest,
                                                      the gap T_L - T_R, T_L mod 37, and where each split ends when repeated
     six_branch(n, a, b, u, h, nxt)                    every seed n >= 2: n - 1 = 2^a 3^b u, gcd(u, 6) = 1, h = a + 2b, nxt = (3n + 1)/4
                                                      when whole
     six_stream(seed, cut, k, chunk, tr, prime, r73, r137)  the seven seeds 37 73 137 167 197 1234 5678, cut 1, 2, 3, ... (cut = 1) and
                                                      2, 3, 4, ... (cut = 2), the first 9 chunks
     six_brick(d, m, s, dr)                            bricks from 1 + d, d = 0 .. 9, cut 2, 3, 4, ..., m = 1 .. 54, each cut summed
     six_period(q, ord10, block, digit_sum)            1/37, 1/73, 1/137
2. THE SIX TRACKS FROM THE LEDGER (read back by SQL from the published release), every one right:
   track 1: T_R = 10 on 10 seeds: the nine x + y = 10 numbers and 100; T_R = 20 on 10 seeds: the nine 1xy and 200 -- the nine of the paste
            are all the two-digit (and 1xy) ones; the decade ladders and the two both-prime pairs 37/137, 73/173 read back;
   track 2: the seven rows read back (1, 37, 137, 1371, 37137 ... are not all in the walk: 1, 37, 137, 1371 are; 1371371 and the rest are
            in six_stream); every gap in the walk is a multiple of 9, and repeating T_R or T_L ends at the digital root for all 6,561 seeds;
            every 1ab1 (1001 .. 1991, 100 seeds) has gap 9(ab - 11): 1371 -> 234, 1671 -> 504, 1971 -> 774;
   track 3: (3n + 1)/4 keeps (h, u) on every one of the 1,640 steps in the walk; every class (h, u) whose start 1 + 2^h u is in the walk has
            1 + floor(h/2) members -- 4,374 such classes hold 5,832 seeds; the other 546 classes start beyond 9^4 and show fewer
            members in the walk; 4,920 classes in all, the five components of the paste among them;
   track 4: ord 3, 8, 8 and the blocks 027, 01369863, 00729927 with digit sums 9, 36, 36; the length-8 chunk of 1234 is 0 mod 73 and
            137 in both cuts; 7137137 (cut 2) is 0 mod 73;
   track 5: 3 divides every brick sum exactly for d = 0, 3, 6, 9; the grids 333/666/999, 936/369/693, 639/963/396, and d = 9 = d = 0;
   track 6: chunks, primes and T_R of all seven seeds, from the release.

FALSIFICATION: any assertion failing.
"""
import pathlib
import sqlite3
import sys
import tempfile
import zipfile

from sympy import isprime, n_order

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402
from tools.egor_release import ReleaseBlocked, freeze, migrate, package, publish, sha256, verify_manifest  # noqa: E402

N4 = 9 ** 4


def TR(n):
    return n // 10 + n % 10


def TL(n):
    s = str(n)
    return int(s[0]) + (int(s[1:]) if len(s) > 1 else 0)


def fix(f, n):
    while n >= 10:
        n = f(n)
    return n


def branch(n):
    m, a, b = n - 1, 0, 0
    while m % 2 == 0:
        m, a = m // 2, a + 1
    while m % 3 == 0:
        m, b = m // 3, b + 1
    return a, b, m


def cut(seed, lengths):
    s, out, i = str(seed), [], 0
    for L in lengths:
        out.append(int("".join(s[(i + j) % len(s)] for j in range(L))))
        i += L
    return out


def dr(n):
    return 0 if n == 0 else 1 + (n - 1) % 9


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


SEEDS = (37, 73, 137, 167, 197, 1234, 5678)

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

    SPLIT = [(n, TR(n), TL(n), TL(n) - TR(n), TL(n) % 37, fix(TR, n), fix(TL, n)) for n in order]
    BR = []
    for n in order:
        if n == 1:
            continue
        a, b, u = branch(n)
        BR.append((n, a, b, u, a + 2 * b, (3 * n + 1) // 4 if (3 * n + 1) % 4 == 0 else None))
    ST = []
    for seed in SEEDS:
        for c, lengths in ((1, range(1, 10)), (2, range(2, 11))):
            for k, x in enumerate(cut(seed, lengths), 1):
                ST.append((seed, c, k, str(x), str(TR(x)), int(isprime(x)), x % 73, x % 137))
    BK = []
    for d in range(10):
        start = 1 + d
        for m in range(1, 55):
            s = sum(range(start, start + m + 1))
            BK.append((d, m, s, dr(s)))
            start += m + 1
    PER = []
    for p in (37, 73, 137):
        L = n_order(10, p)
        blk = str((10 ** L - 1) // p).zfill(L)
        PER.append((p, L, blk, sum(map(int, blk))))

    TB = [("six_split", [("n", "INTEGER PRIMARY KEY"), ("tr", "INTEGER"), ("tl", "INTEGER"), ("gap", "INTEGER"), ("tl37", "INTEGER"),
                         ("tr_fix", "INTEGER"), ("tl_fix", "INTEGER")], SPLIT),
          ("six_branch", [("n", "INTEGER PRIMARY KEY"), ("a", "INTEGER"), ("b", "INTEGER"), ("u", "INTEGER"), ("h", "INTEGER"),
                          ("nxt", "INTEGER")], BR),
          ("six_stream", [("seed", "INTEGER"), ("cut", "INTEGER"), ("k", "INTEGER"), ("chunk", "TEXT"), ("tr", "TEXT"), ("prime", "INTEGER"),
                          ("r73", "INTEGER"), ("r137", "INTEGER")], ST),
          ("six_brick", [("d", "INTEGER"), ("m", "INTEGER"), ("s", "INTEGER"), ("dr", "INTEGER")], BK),
          ("six_period", [("q", "INTEGER PRIMARY KEY"), ("ord10", "INTEGER"), ("block", "TEXT"), ("digit_sum", "INTEGER")], PER)]
    db, checked, files = release(live, td, TB, "EGOR_SIX_TRACKS")
    CHECKED = checked
    assert checked == (18, 4, 45921), checked
    assert files == ["egor.sqlite", "six_branch.csv", "six_brick.csv", "six_period.csv", "six_split.csv", "six_stream.csv"], files
    w = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db)).backup(w)
    try:
        w.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w.close()
    assert stopped                                                                  # EGOR's triggers came through the release

    # ---- track 1 ----
    TR10 = [n for (n,) in q(db, "SELECT n FROM six_split WHERE tr = 10 ORDER BY n")]
    TR20 = [n for (n,) in q(db, "SELECT n FROM six_split WHERE tr = 20 ORDER BY n")]
    assert TR10 == [19, 28, 37, 46, 55, 64, 73, 82, 91, 100]
    assert TR20 == [119, 128, 137, 146, 155, 164, 173, 182, 191, 200]
    assert [n + 100 for n in TR10[:9]] == TR20[:9] and q(db, "SELECT tr FROM six_split WHERE n = 1")[0][0] == 1
    PR = {n for n in range(1, N4 + 1) if isprime(n)}
    LADDER = {xy: [n for n in order if n < 1000 and n % 100 == xy and n in PR] for xy in TR10[:9]}
    assert LADDER == {19: [19, 419, 619, 719, 919], 28: [], 37: [37, 137, 337, 937], 46: [], 55: [], 64: [],
                      73: [73, 173, 373, 673, 773], 82: [], 91: [191, 491, 691, 991]}
    assert [xy for xy in TR10[:9] if xy in PR and xy + 100 in PR] == [37, 73]

    # ---- track 2 ----
    ROWS = {n: (r, l, g, m) for n, r, l, g, m in q(db, "SELECT n, tr, tl, gap, tl37 FROM six_split WHERE n IN (1, 37, 137, 1371)")}
    assert ROWS == {1: (1, 1, 0, 1), 37: (10, 10, 0, 10), 137: (20, 38, 18, 1), 1371: (138, 372, 234, 2)}
    assert q(db, "SELECT count(*) FROM six_split WHERE gap % 9 != 0")[0][0] == 0
    DRS = q(db, "SELECT n, tr_fix, tl_fix FROM six_split")
    assert len(DRS) == N4 and all(a == b == dr(n) for n, a, b in DRS)
    ONEAB1 = q(db, "SELECT n, gap FROM six_split WHERE n BETWEEN 1001 AND 1991 AND n % 10 = 1 ORDER BY n")
    assert len(ONEAB1) == 100 and all(g == 9 * ((n - 1001) // 10 - 11) for n, g in ONEAB1)
    G = dict(ONEAB1)
    assert (G[1371], G[1671], G[1971]) == (234, 504, 774)
    long_rows = {int(c): (int(t),) for c, t in q(db, "SELECT chunk, tr FROM six_stream WHERE seed = 137 AND cut = 1 AND k IN (5, 6, 7)")}
    assert long_rows == {37137: (3720,), 137137: (13720,), 1371371: (137138,)}
    assert [TL(n) - TR(n) for n in long_rows] == [3420, 23418, 234234] and [TL(n) % 37 for n in long_rows] == [36, 27, 3]

    # ---- track 3 ----
    BRANCH = {n: (a, b, u, h, nx) for n, a, b, u, h, nx in q(db, "SELECT n, a, b, u, h, nxt FROM six_branch")}
    assert len(BRANCH) == N4 - 1
    STEPS = [(n, nx) for n, (a, b, u, h, nx) in BRANCH.items() if nx is not None]
    assert len(STEPS) == q(db, "SELECT count(*) FROM six_branch WHERE a >= 2")[0][0] == 1640
    assert all(BRANCH[nx][2:4] == BRANCH[n][2:4] and BRANCH[nx][0] == BRANCH[n][0] - 2 and BRANCH[nx][1] == BRANCH[n][1] + 1
               for n, nx in STEPS)
    CLASSES = {}
    for n, (a, b, u, h, nx) in BRANCH.items():
        CLASSES.setdefault((h, u), []).append(n)
    full = {k: v for k, v in CLASSES.items() if 1 + 2 ** k[0] * k[1] <= N4}
    assert all(len(v) == 1 + k[0] // 2 for k, v in full.items())
    assert (len(CLASSES), len(full), sum(map(len, full.values()))) == (4920, 4374, 5832)
    assert all(len(v) < 1 + k[0] // 2 for k, v in CLASSES.items() if k not in full)      # the 546 others start beyond 9^4


    def run(n):
        out = [n]
        while BRANCH[out[-1]][4] is not None:
            out.append(BRANCH[out[-1]][4])
        return out


    COMP = {(4, 1): [17, 13, 10], (4, 7): [113, 85, 64], (4, 137): [2193, 1645, 1234], (6, 1): [65, 49, 37, 28], (7, 1): [129, 97, 73, 55]}
    for (h, u), c in COMP.items():
        assert run(c[0]) == c and sorted(CLASSES[(h, u)], reverse=True) == c

    # ---- track 4 ----
    assert q(db, "SELECT q, ord10, block, digit_sum FROM six_period ORDER BY q") == [
        (37, 3, "027", 9), (73, 8, "01369863", 36), (137, 8, "00729927", 36)]
    assert q(db, "SELECT chunk, r73, r137 FROM six_stream WHERE seed = 1234 AND length(chunk) = 8 ORDER BY cut") == [
        ("12341234", 0, 0), ("41234123", 0, 0)]
    assert q(db, "SELECT chunk, r73 FROM six_stream WHERE seed = 137 AND length(chunk) = 7 ORDER BY cut") == [
        ("1371371", 66), ("7137137", 0)]
    assert q(db, "SELECT chunk, r137 FROM six_stream WHERE cut = 2 AND k IN (1, 3) AND seed IN (137, 1234) ORDER BY seed, k") == [
        ("13", 13), ("7137", 13), ("12", 12), ("2341", 12)]

    # ---- track 5 ----
    ALL3 = [d for (d,) in q(db, "SELECT d FROM six_brick GROUP BY d HAVING sum(s % 3 != 0) = 0 ORDER BY d")]
    assert ALL3 == [0, 3, 6, 9]
    GRID = {}
    for d in (0, 3, 6, 9):
        v = [x for (x,) in q(db, "SELECT dr FROM six_brick WHERE d = ? AND m <= 9 ORDER BY m", (d,))]
        GRID[d] = [v[0:3], v[3:6], v[6:9]]
        w9 = [x for (x,) in q(db, "SELECT dr FROM six_brick WHERE d = ? ORDER BY m", (d,))]
        assert w9 == v * 6                                                              # the 9-term cycle over m = 1 .. 54
    assert GRID[0] == [[3, 3, 3], [6, 6, 6], [9, 9, 9]] == GRID[9]
    assert GRID[3] == [[9, 3, 6], [3, 6, 9], [6, 9, 3]] and GRID[6] == [r[::-1] for r in GRID[3]]
    assert q(db, "SELECT count(*) FROM six_brick WHERE s != (m + 1) * (m * (m + 2) + 2 * d) / 2")[0][0] == 0

    # ---- track 6 ----
    PRIMES = {seed: [int(c) for (c,) in q(db, "SELECT chunk FROM six_stream WHERE seed = ? AND cut = 1 AND prime = 1 ORDER BY k", (seed,))]
              for seed in SEEDS}
    assert PRIMES == {37: [3, 73], 73: [7, 37, 373], 137: [37, 137], 167: [67, 167, 1671671, 67167167], 197: [97, 197, 97197197],
                      1234: [23, 34123], 5678: [5, 67]}
    TRS = {seed: [int(t) for (t,) in q(db, "SELECT tr FROM six_stream WHERE seed = ? AND cut = 1 AND k <= 5 ORDER BY k", (seed,))]
           for seed in SEEDS}
    assert TRS == {37: [3, 10, 80, 380, 3740], 73: [7, 10, 40, 740, 7380], 137: [1, 10, 20, 138, 3720], 167: [1, 13, 23, 168, 6723],
                   197: [1, 16, 26, 198, 9726], 1234: [1, 5, 43, 343, 3415], 5678: [5, 13, 91, 791, 7863]}
    assert q(db, "SELECT chunk FROM six_stream WHERE seed = 197 AND cut = 2 AND k = 2")[0][0] == "719"

print("EGOR: walk 1 .. 9^4 -> release EGOR_SIX_TRACKS (six_split, six_branch, six_stream, six_brick, six_period); checked", CHECKED)
print("track 1: T_R = 10 on", TR10, "; T_R = 20 on", TR20)
print("track 2: every gap a multiple of 9; repeated T_R and T_L end at the digital root (6561 seeds); 1ab1 gap = 9(ab - 11), 100 seeds")
print("track 3: (3n+1)/4 keeps (h, u) on 1640 steps; 4374 classes start inside the walk, each with 1 + floor(h/2) members (5832 seeds)")
print("track 4: ord 3, 8, 8; length-8 chunks of 1234 are 0 mod 73 and 137 in both cuts; 7137137 = 0 mod 73 (cut 2), 1371371 = 66 (cut 1)")
print("track 5: 3 | every brick sum for d = 0, 3, 6, 9; grids 333/666/999, 936/369/693, 639/963/396")
print("track 6: primes and T_R of the seven seeds read back from the release")
print("all assertions passed")
