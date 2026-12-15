# CLASS: COMPUTATION
"""
The owner, 2026-12-15: "run FARM 091 through EGOR". FARM 091 (computed in FARM, the owner's tool; audited at N = 9^8 in
pasted_farm091_block_criterion_audit_2026_12_14.py) through the repo's EGOR engine (egor_engine.py: in n - 1, normal n, out n + 1, accept x > 0) and
the V6.8 release design built 2026-12-14 (tools/egor_release.py).

1. THE WALK. Plant 1, run 9^4 - 1 = 6,560: population 6,561 = exactly 1 .. 9^4; comparisons 3 x 6,560 = 19,680; edges 19,679 (6,560 new, every one
   by out; 13,119 repeats); boundary 1 (in(1) = 0). Every seed n + 1 is born of n by out, so EGOR's seed order is FARM 091's prefix order, and each
   out-step adds one a3: S3(n + 1) = S3(n) + a3(n + 1) along every out-edge (checked in SQL on the published file).
   (9^4, not 9^8: the engine took 287 s for 9^5 in this session, its queue lookup grows with the population; the 9^8 numbers are in the numpy audit.)
2. FARM 091 INTO THE LEDGER, BY THE V6.8 RELEASE. The engine runs in WAL mode; the parent is frozen by the backup API and pinned by SHA-256; the live
   engine runs on (6,561 -> 6,571 seeds) and the snapshot does not move; the migration adds the table farm091(n, a3, s3) -- a3 by factorization,
   a3(p^k) = 1, -1, 0 for k = 0, 1, 2 by 3 -- and inherits 18 objects (4 tables, 2 indexes, 12 triggers) and 45,921 typed rows unchanged; manifest
   anchored; packaged; published once; a second publish is refused and the target is left as it was. Damage probes: one S3 value changed in
   farm091.csv after the manifest -> refused; an UPDATE of a seed in the published database -> stopped by EGOR's trigger.
   farm091.csv SHA-256 = 9fb0f0d4a0f72def68963a99d80d1457ad4765c151176d778c7c384df798fc6e (the CSV is deterministic; the .sqlite bytes are
   not pinned).
3. FARM 091 FROM THE PUBLISHED LEDGER (SQL on the released file):
     S3(9^R)   R = 1 2 3 4 -> -1  -5  -7  -24
     V(9^R)    R = 1 2 3 4 -> 14  619  43,301  1,794,964        -- the same as the N = 9^8 numpy run
     W = V/N^2 R = 1 2 3 4 -> 0.1728  0.0943  0.0815  0.0417   -- falling at every level up to 9^4 (the first rise is at 9^8)
     nine children of 9^4 (length 729): local 1,003,394 + cross -768,490 + offsets 1,560,060 = 1,794,964 = V
     E_r / N^2 at N = 9^4, r = 0..4: 0.000112 0.001049 0.009604 0.014463 0.087791 -- the largest is the top scale, E_4 / N^2 = S3(N)^2 / N
     = 576/6561 (at 9^8 it is r = 7, one below the top)
   and every prefix [1, n], n < 9^4, rebuilt from its aligned blocks (d_r blocks at scale r, d_r the base-9 digits of n) equals the ledger's S3(n).
4. THE EGOR LEVELS. FARM 091's aligned blocks are EGOR's nested levels at step 1: the nested 9-cycle (2026-12-13) has level-r period 10 x 9^r for inputs
   in steps of 10, and "the secondary extracts the next base-9 digit"; at step 1 the level-r period is 9^r, and the level-r base-9 digit of n is the
   number of scale-r blocks in FARM 091's decomposition of [1, n] (at most 8 -- the 9-cycle's digits 0..8).

FALSIFICATION: any assertion failing.
"""
import csv
import pathlib
import shutil
import sqlite3
import sys
import tempfile
import zipfile
from fractions import Fraction

from sympy import factorint

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402
from tools.egor_release import ReleaseBlocked, freeze, migrate, package, publish, sha256, verify_manifest  # noqa: E402

R = 4
N = 9 ** R
CSV_SHA256 = "9fb0f0d4a0f72def68963a99d80d1457ad4765c151176d778c7c384df798fc6e"
LEVEL_S = [-1, -5, -7, -24]
LEVEL_V = [14, 619, 43301, 1794964]                       # pasted_farm091_block_criterion_audit_2026_12_14.py, LEVEL_V[:4]
CHILDREN = (1003394, -768490, 1560060)
E_PIN = [4802, 45144, 413424, 622566, 3779136]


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


with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)

    # ---- 1. the walk -------------------------------------------------------------------------------------------------------
    live = td / "egor_farm091.sqlite"
    e = Engine(live)
    assert e.db.execute("PRAGMA journal_mode=WAL").fetchone()[0] == "wal"
    e.plant(1)
    assert e.run(N - 1) == N - 1
    e.db.commit()
    c = e.counts()
    assert (c["processed"], c["population"], c["comparisons"], c["edges"], c["boundary"]) == (N - 1, N, 3 * (N - 1), 3 * (N - 1) - 1, 1), c
    assert dict(e.db.execute("SELECT kind, count(*) FROM edges GROUP BY kind").fetchall()) == {"new": N - 1, "repeat": 2 * (N - 1) - 1}
    order = [v for (v,) in e.db.execute("SELECT value FROM seeds ORDER BY seq")]
    assert order == list(range(1, N + 1))                                         # EGOR's seed order is the prefix order
    assert e.db.execute("SELECT count(*) FROM seeds WHERE value > 1 AND NOT (parent = value - 1 AND op = 'out')").fetchone()[0] == 0

    # ---- 2. FARM 091 into the ledger, by the V6.8 release ---------------------------------------------------------------------
    rows, s = [], 0
    for n in order:                                                                # S3 summed along the out-chain
        s += a3(n)
        rows.append((n, a3(n), s))
    snap = td / "egor_farm091_snapshot.sqlite"
    pin = freeze(live, snap)
    e.run(10)
    assert e.counts()["population"] == N + 10 and q(snap, "SELECT count(*) FROM seeds")[0][0] == N   # the snapshot is frozen
    e.close()
    FARM = ("farm091", [("n", "INTEGER PRIMARY KEY"), ("a3", "INTEGER NOT NULL"), ("s3", "INTEGER NOT NULL")], rows)
    payload, anchor, checked = migrate(snap, pin, td / "work", new_tables=[FARM])
    assert checked == (18, 4, N + (3 * (N - 1) - 1) + 3 * (N - 1) + 1), checked   # objects, tables, typed rows inherited
    m = verify_manifest(payload, anchor)
    assert m["parent_snapshot_sha256"] == pin and sorted(m["files"]) == ["egor.sqlite", "farm091.csv"]
    csv_hash = sha256(payload / "farm091.csv")
    assert csv_hash == CSV_SHA256, csv_hash
    zip_tmp = td / "release_tmp.zip"
    package(payload, zip_tmp)
    final = td / "EGOR_FARM091.zip"
    publish(zip_tmp, final)
    h_final = sha256(final)
    other = td / "other.zip"
    with zipfile.ZipFile(other, "w") as z:
        z.writestr("x.txt", "a different release")
    try:
        publish(other, final)
        refused = False
    except ReleaseBlocked:
        refused = True
    assert refused and sha256(final) == h_final                                    # one publisher; target unchanged

    bad = td / "tampered"
    shutil.copytree(payload, bad)
    with open(bad / "farm091.csv", newline="") as f:
        t = list(csv.reader(f))
    t[100][2] = str(int(t[100][2]) + 1)
    with open(bad / "farm091.csv", "w", newline="") as f:
        csv.writer(f).writerows(t)
    try:
        verify_manifest(bad, anchor)
        caught = False
    except ReleaseBlocked:
        caught = True
    assert caught                                                                  # a changed S3 after the manifest is refused

    out = td / "published"
    with zipfile.ZipFile(final) as z:
        assert z.testzip() is None
        z.extractall(out)
    db = out / "egor.sqlite"
    w = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db)).backup(w)
    try:
        w.execute("UPDATE seeds SET value = 0 WHERE value = 1")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w.close()
    assert stopped                                                                 # EGOR's immutability triggers came through

    # ---- 3. FARM 091 from the published ledger --------------------------------------------------------------------------------
    assert q(db, "SELECT count(*) FROM farm091 f JOIN seeds s ON s.value = f.n")[0][0] == N
    assert q(db, """SELECT count(*) FROM seeds s JOIN farm091 f ON f.n = s.value JOIN farm091 g ON g.n = s.parent
                    WHERE s.op = 'out' AND f.s3 != g.s3 + f.a3""")[0][0] == 0      # one a3 per out-step
    assert q(db, "SELECT count(*) FROM seeds WHERE op = 'out'")[0][0] == N - 1
    assert [q(db, "SELECT s3 FROM farm091 WHERE n = ?", (9 ** r,))[0][0] for r in range(1, R + 1)] == LEVEL_S
    V = [q(db, "SELECT SUM(s3 * s3) FROM farm091 WHERE n <= ?", (9 ** r,))[0][0] for r in range(1, R + 1)]
    assert V == LEVEL_V
    W = [Fraction(V[r - 1], 81 ** r) for r in range(1, R + 1)]
    assert all(W[i + 1] < W[i] for i in range(R - 1))
    assert [round(float(x), 4) for x in W] == [0.1728, 0.0943, 0.0815, 0.0417]

    S = dict(q(db, "SELECT n, s3 FROM farm091"))
    S[0] = 0
    L = 9 ** (R - 1)
    loc = cross = off = 0
    for i in range(9):
        O = S[i * L]
        b = [S[i * L + k] - O for k in range(1, L + 1)]
        loc, cross, off = loc + sum(x * x for x in b), cross + 2 * O * sum(b), off + L * O * O
    assert (loc, cross, off) == CHILDREN and loc + cross + off == V[-1]

    E = []
    for r in range(R + 1):
        L = 9 ** r
        T = [t for (_, t) in q(db, "SELECT (n - 1) / ? AS j, SUM(a3) FROM farm091 GROUP BY j ORDER BY j", (L,))]
        assert len(T) == N // L
        E.append(L * sum(t * t for t in T))
    assert E[R] == N * LEVEL_S[-1] ** 2
    assert E == E_PIN and max(range(R + 1), key=lambda r: E[r]) == R   # at 9^4 the top scale, S3(N)^2 / N = 576/6561, is the largest

    # every prefix rebuilt from its aligned blocks = the ledger's S3; the block count at scale r is the base-9 digit of n
    for n in range(N):
        at, tot = 0, 0
        for r in range(R - 1, -1, -1):
            L = 9 ** r
            dgt = (n // L) % 9
            for _ in range(dgt):
                tot += S[at + L] - S[at]
                at += L
        assert at == n and tot == S[n]

print("EGOR walk 1 .. 9^4: population %d, comparisons %d, edges %d, boundary 1; FARM 091 released through V6.8 (%d objects, %d typed rows inherited)"
      % (N, 3 * (N - 1), 3 * (N - 1) - 1, checked[0], checked[2]))
print("from the published ledger: S3(9^R) =", LEVEL_S, " V =", V, " W =", [round(float(x), 4) for x in W])
print("children of 9^4: %d + %d + %d = %d;  E_r/N^2 =" % (loc, cross, off, V[-1]), [round(x / N ** 2, 6) for x in E])
print("farm091.csv sha256", csv_hash)
print("all assertions passed")
