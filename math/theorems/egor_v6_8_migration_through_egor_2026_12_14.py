# CLASS: COMPUTATION
"""
The owner, 2026-12-14: "run the V6.8 migration through EGOR", with
  "PROVEN: Lemma 18: Atomic Hard-Link Publication Invariant (Single publisher wins, target preserved)
           Lemma 19: Typed SQLite Storage Injectivity (tau(1) != tau(1.0) and _rowid_ disambiguation)
           Probe Suite Results: 12 passed, 0 failed (wal, snapshot, hardlink, manifest, types, -O gate)
           Scope verified: Synthetic release controls pass independently without external state dependencies"
The V6.8 script and the V6.7 database are not in the repository; the design the owner's two pastes give is built in
tools/egor_release.py and run here on a database made by the repository's EGOR engine (egor_engine.py), next to the owner's
V4.5 migration code (records/pasted_egor_v4_5_farm_fibonacci_as_given_2026_12_13.py) under the same probes.

THE MIGRATION THROUGH EGOR (parent: EGOR engine, plant 1, run 100, in WAL mode with the writer open):
  parent 101 seeds / 299 edges / 300 comparisons / 1 boundary; a copy of the main file alone holds 0 seeds;
  frozen snapshot (backup API) 101 seeds, pinned by SHA-256; the live engine runs 10 more (111 seeds), the snapshot stays 101;
  migrated: 18 inherited schema objects (4 tables, 1 index, 1 autoindex, 12 immutability triggers) and 701 inherited rows, each
  checked typed with its rowid; new table v68_twin_runs (17 + 90t | 19 + 90t, t = 0..3, from today's twin-prime run);
  manifest anchored outside the payload; published by hard link; a second publication is refused and the target is unchanged.

LEMMA 18 -- right: 200 races of 2 publishers and 50 of 8, one winner each, the target holds the winner's bytes; a later publisher
  is refused and the target keeps its SHA-256.
LEMMA 19 -- right: tau(v) = (typeof(v), v) separates integer 1, real 1.0, text '1', blob b'1' and NULL, while Python (1 == 1.0)
  and SQLite (SELECT 1 = 1.0) both call 1 and 1.0 equal; with _rowid_ in the key, two identical rows stay two rows. In an INTEGER
  column SQLite itself stores 1.0 as 1, so the type change shows only in untyped columns.

PROBES (13: the paste's 12 and one on EGOR's own triggers) -- V6.8 design handles all 13; the V4.5 code, for comparison:
   1 wal            V6.8: snapshot complete, 101 of 101      V4.5 (shutil.copyfile): child 0 of 101; its own assert stops it
   2 snapshot       V6.8: checks against the frozen 101      V4.5 (ATTACH the live parent): fails a correct child (111 live)
   3 hardlink       V6.8: second publication refused          V4.5 (ZipFile 'w'): the earlier release overwritten
   4 manifest       V6.8: edited manifest refused (anchor)    V4.5: SHA256SUMS inside the payload, regenerated -> passes
   5 types          V6.8: 1 -> 1.0 caught                     V4.5: passes (1 == 1.0)
   6 -O gate        V6.8 under -O: still blocked              V4.5 under -O: a changed value passes (assert removed)
   7 deleted row    both catch
   8 modified rule  both catch
   9 replaced CSV   V6.8: caught by the manifest              V4.5: passes
  10 parent identity V6.8: other parent refused (pin)         V4.5: no pin, migrates it
  11 duplicate rows V6.8: one of two identical rows deleted, caught    V4.5 (EXCEPT, set semantics): passes
  12 rowid / keys   V6.8: rowids renumbered caught; WITHOUT ROWID verified by key, type change caught
                    V4.5: renumbering passes; a WITHOUT ROWID parent stops it with an error (no rowid)
  13 EGOR triggers  V6.8: dropped immutability trigger caught V4.5: passes (it compares tables only)

FALSIFICATION: any assertion failing.
"""
import os
import pathlib
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import threading
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
from egor_engine import Engine  # noqa: E402
from egor_release import (ReleaseBlocked, freeze, migrate, package, publish, sha256, typed_rows,  # noqa: E402
                          verify_inherited, verify_manifest)

V45_SRC = '''
import sqlite3
def v45_verify(child, parent, old_names):
    # the owner's V4.5 check (records/pasted_egor_v4_5_farm_fibonacci_as_given_2026_12_13.py), arguments in place of globals
    c = sqlite3.connect(str(child))
    c.execute('ATTACH DATABASE ? AS parent', (str(parent),))
    for n in old_names:
        if n == 'recursive_operators':
            assert c.execute(f'SELECT count(*) FROM (SELECT * FROM parent."{n}" EXCEPT SELECT * FROM main."{n}")').fetchone()[0] == 0
            continue
        assert c.execute(f'SELECT count(*) FROM main."{n}"').fetchone() == c.execute(f'SELECT count(*) FROM parent."{n}"').fetchone()
        for a, b in zip(c.execute(f'SELECT * FROM main."{n}" ORDER BY rowid'), c.execute(f'SELECT * FROM parent."{n}" ORDER BY rowid')): assert a == b
    assert c.execute('PRAGMA main.integrity_check').fetchone() == ('ok',)
    c.close()
'''
NS = {}
exec(V45_SRC, NS)
v45_verify = NS["v45_verify"]

EGOR_TABLES = ["boundary", "comparisons", "edges", "seeds"]
TWIN = ("v68_twin_runs", [("t", "INTEGER"), ("lower", "INTEGER"), ("upper", "INTEGER"), ("both_prime", "INTEGER")],
        [(0, 17, 19, 1), (1, 107, 109, 1), (2, 197, 199, 1), (3, 287, 289, 0)])
NEWOP = ("v68_twin_run", "n = 17 + 90t", "lower, upper = n, n + 2", "rows 0 1 2 twin", "2026-12-14")


def count(path, table):
    c = sqlite3.connect(str(path))
    try:
        return c.execute('SELECT count(*) FROM "%s"' % table).fetchone()[0]
    finally:
        c.close()


def outcome(fn, *a):
    try:
        fn(*a)
        return "passed"
    except (AssertionError, ReleaseBlocked):
        return "caught"
    except Exception as ex:                                          # noqa: BLE001
        return "error: " + type(ex).__name__


def egor_parent(path, wal=False, extra=True, keys=False, runs=100):
    e = Engine(path)
    if wal:
        assert e.db.execute("PRAGMA journal_mode=WAL").fetchone()[0] == "wal"
        e.db.execute("PRAGMA wal_autocheckpoint=0")
    e.plant(1)
    e.run(runs)
    if extra:
        e.db.executescript("""
            CREATE TABLE recursive_operators(name TEXT, domain TEXT, formula TEXT, invariant TEXT, source TEXT);
            INSERT INTO recursive_operators VALUES ('v45_alternating', 'm >= 1', 'A = 11m^2 + m', 'A - S = 9m^2', 'V4.5');
            INSERT INTO recursive_operators VALUES ('v45_alternating', 'm >= 1', 'A = 11m^2 + m', 'A - S = 9m^2', 'V4.5');
            INSERT INTO recursive_operators VALUES ('v73_mirror', 'n digits', 'sum = 11(n-1) S', 'quotient 22', 'V7.3');
            CREATE TABLE v67_ledger(n INTEGER, value);
            INSERT INTO v67_ledger VALUES (1, 1), (2, 'two'), (3, 3.5), (4, NULL), (5, x'05');
        """)
    if keys:
        e.db.executescript("""
            CREATE TABLE v67_keys(a INTEGER, b INTEGER, v, PRIMARY KEY (a, b)) WITHOUT ROWID;
            INSERT INTO v67_keys VALUES (1, 1, 1), (1, 2, 2), (2, 1, 3);
        """)
    e.db.commit()
    return e


with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)

    # ==== the migration through EGOR ===============================================================================
    live = td / "egor_v6_7.sqlite"
    e = egor_parent(live, wal=True, extra=False)
    assert [count(live, t) for t in ("seeds", "edges", "comparisons", "boundary")] == [101, 299, 300, 1]
    shutil.copyfile(live, td / "plain_copy.sqlite")
    assert count(td / "plain_copy.sqlite", "seeds") == 0                          # probe 1: the WAL is not in the main file
    snap = td / "egor_v6_7_snapshot.sqlite"
    pin = freeze(live, snap)
    assert count(snap, "seeds") == 101
    e.run(10)                                                                      # the live engine keeps going
    assert count(live, "seeds") == 111 and count(snap, "seeds") == 101            # probe 2: the snapshot is frozen
    payload, anchor, checked = migrate(snap, pin, td / "work", new_tables=[TWIN])
    assert checked == (18, 4, 701), checked
    c = sqlite3.connect(snap)
    kinds = sorted(r[0] for r in c.execute("SELECT type FROM sqlite_master"))
    c.close()
    assert kinds.count("table") == 4 and kinds.count("index") == 2 and kinds.count("trigger") == 12
    assert count(payload / "egor.sqlite", "v68_twin_runs") == 4 and count(payload / "egor.sqlite", "seeds") == 101
    m = verify_manifest(payload, anchor)
    assert m["parent_snapshot_sha256"] == pin and sorted(m["files"]) == ["egor.sqlite", "v68_twin_runs.csv"]
    zip_tmp = td / "release_tmp.zip"
    package(payload, zip_tmp)
    final = td / "EGOR_v6_8.zip"
    publish(zip_tmp, final)
    h_final = sha256(final)
    other = td / "release_other.zip"
    with zipfile.ZipFile(other, "w") as z:
        z.writestr("x.txt", "a different release")
    assert outcome(publish, other, final) == "caught" and sha256(final) == h_final     # probe 3: target preserved
    # V4.5 on the same WAL parent: plain copy, then its own check against the live parent
    assert outcome(v45_verify, td / "plain_copy.sqlite", live, EGOR_TABLES) == "caught"
    assert outcome(v45_verify, payload / "egor.sqlite", live, EGOR_TABLES) == "caught"   # a correct child, failed against 111
    assert outcome(verify_inherited, payload / "egor.sqlite", snap) == "passed"
    shutil.copyfile(final, td / "v45_final.zip")
    h0 = sha256(td / "v45_final.zip")
    with zipfile.ZipFile(td / "v45_final.zip", "w") as z:                      # V4.5's ZipFile(z, 'w') on an existing name
        z.writestr("x.txt", "a different release")
    assert sha256(td / "v45_final.zip") != h0
    e.close()

    # ==== Lemma 18 ==================================================================================================
    def race(n, trial):
        tgt = td / ("race_%d_%d" % (n, trial))
        bar = threading.Barrier(n)
        won = []

        def go(i):
            src = td / ("race_%d_%d_src%d" % (n, trial, i))
            src.write_bytes(b"publisher %d" % i)
            bar.wait()
            try:
                publish(src, tgt)
                won.append(i)
            except ReleaseBlocked:
                pass

        ts = [threading.Thread(target=go, args=(i,)) for i in range(n)]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
        return won, tgt.read_bytes()

    for n, trials in ((2, 200), (8, 50)):
        for trial in range(trials):
            won, data = race(n, trial)
            assert len(won) == 1 and data == b"publisher %d" % won[0]

    # ==== Lemma 19 ==================================================================================================
    c = sqlite3.connect(":memory:")
    c.execute("CREATE TABLE u(v)")
    c.executemany("INSERT INTO u VALUES (?)", [(1,), (1.0,), ("1",), (b"1",), (None,), (1,)])
    tau = [tuple(r) for r in c.execute("SELECT typeof(v), v FROM u ORDER BY rowid")]
    assert tau[:5] == [("integer", 1), ("real", 1.0), ("text", "1"), ("blob", b"1"), ("null", None)]
    assert len(set(tau[:5])) == 5 and 1 == 1.0 and c.execute("SELECT 1 = 1.0").fetchone()[0] == 1
    assert tau[0] == tau[5] and typed_rows(c, "u")[1][0] != typed_rows(c, "u")[1][5]   # _rowid_ keeps the two 1s apart
    c.execute("CREATE TABLE ti(v INTEGER)")
    c.execute("INSERT INTO ti VALUES (1.0)")
    assert c.execute("SELECT typeof(v) FROM ti").fetchone()[0] == "integer"      # an INTEGER column stores 1.0 as 1
    c.close()

    # ==== probes 4 to 13 on fresh migrations ==========================================================================
    def fresh(tag, keys=False):
        w = td / tag
        w.mkdir()
        egor_parent(w / "parent.sqlite", extra=not keys, keys=keys).close()
        s = w / "snap.sqlite"
        p = freeze(w / "parent.sqlite", s)
        kw = dict(new_tables=[TWIN])
        if not keys:
            kw.update(appended=[("recursive_operators", [NEWOP])], extended=("recursive_operators",))
        pl, an, _ = migrate(s, p, w, **kw)
        return w, s, p, pl, an, kw

    def names(path):
        c = sqlite3.connect(str(path))
        try:
            return [r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
        finally:
            c.close()

    def sql(path, *stmts):
        c = sqlite3.connect(str(path))
        try:
            for s_ in stmts:
                c.execute(s_)
            c.commit()
        finally:
            c.close()

    EXT = ("recursive_operators",)
    R = {}

    w, s, p, pl, an, kw = fresh("p4")                                              # 4 manifest
    (pl / "v68_twin_runs.csv").write_text("t,lower,upper,both_prime\n0,17,19,1\n")
    mf = pl / "MANIFEST.json"
    mf.write_text(mf.read_text().replace(sha256(pl / "egor.sqlite"), sha256(pl / "egor.sqlite")).replace(
        __import__("json").loads(mf.read_text())["files"]["v68_twin_runs.csv"], sha256(pl / "v68_twin_runs.csv")))
    sums = "".join(sha256(f) + "  " + f.name + "\n" for f in sorted(pl.iterdir()) if f.is_file() and f.name != "SHA256SUMS.txt")
    (pl / "SHA256SUMS.txt").write_text(sums)                                       # V4.5 style: sums regenerated inside
    R[4] = (outcome(verify_manifest, pl, an),
            "passed" if all(sha256(pl / ln.split("  ")[1]) == ln.split("  ")[0] for ln in sums.splitlines()) else "caught")

    w, s, p, pl, an, kw = fresh("p5")                                              # 5 types
    sql(pl / "egor.sqlite", "UPDATE v67_ledger SET value = 1.0 WHERE n = 1")
    R[5] = (outcome(verify_inherited, pl / "egor.sqlite", s, EXT), outcome(v45_verify, pl / "egor.sqlite", w / "parent.sqlite", names(s)))

    w, s, p, pl, an, kw = fresh("p6")                                              # 6 -O gate
    sql(pl / "egor.sqlite", "UPDATE v67_ledger SET value = 2 WHERE n = 1")
    (w / "v45.py").write_text(V45_SRC + "\nimport sys, json\nv45_verify(sys.argv[1], sys.argv[2], json.loads(sys.argv[3]))\n"
                              "print('published anyway')\n")
    import json as _json
    a45 = [sys.executable, "-O", str(w / "v45.py"), str(pl / "egor.sqlite"), str(w / "parent.sqlite"), _json.dumps(names(s))]
    r45o = subprocess.run(a45, capture_output=True, text=True)
    r45 = subprocess.run([a for a in a45 if a != "-O"], capture_output=True, text=True)
    code68 = ("import sys; sys.path.insert(0, %r); from egor_release import verify_inherited; "
              "verify_inherited(%r, %r, ('recursive_operators',)); print('published anyway')" % (str(ROOT / "tools"), str(pl / "egor.sqlite"), str(s)))
    r68o = subprocess.run([sys.executable, "-O", "-c", code68], capture_output=True, text=True)
    assert r45.returncode != 0 and "AssertionError" in r45.stderr
    assert r45o.returncode == 0 and "published anyway" in r45o.stdout
    assert r68o.returncode != 0 and "ReleaseBlocked" in r68o.stderr and "published anyway" not in r68o.stdout
    R[6] = ("caught", "passed")

    w, s, p, pl, an, kw = fresh("p7")                                              # 7 deleted row
    sql(pl / "egor.sqlite", "DELETE FROM v67_ledger WHERE n = 3")
    R[7] = (outcome(verify_inherited, pl / "egor.sqlite", s, EXT), outcome(v45_verify, pl / "egor.sqlite", w / "parent.sqlite", names(s)))

    w, s, p, pl, an, kw = fresh("p8")                                              # 8 modified rule
    sql(pl / "egor.sqlite", "UPDATE recursive_operators SET formula = 'A = 11m^2' WHERE rowid = 3")
    R[8] = (outcome(verify_inherited, pl / "egor.sqlite", s, EXT), outcome(v45_verify, pl / "egor.sqlite", w / "parent.sqlite", names(s)))

    w, s, p, pl, an, kw = fresh("p9")                                              # 9 replaced CSV
    (pl / "v68_twin_runs.csv").write_text("t,lower,upper,both_prime\n0,17,19,1\n1,107,109,1\n2,197,199,1\n3,287,289,1\n")
    R[9] = (outcome(verify_manifest, pl, an), "passed")                           # V4.5 has no re-check of a written payload

    w, s, p, pl, an, kw = fresh("p10")                                             # 10 parent identity
    egor_parent(w / "other_parent.sqlite", runs=101).close()
    s2 = w / "other_snap.sqlite"
    freeze(w / "other_parent.sqlite", s2)
    w2 = w / "second"
    w2.mkdir()
    R[10] = (outcome(migrate, s2, p, w2, [TWIN]), outcome(v45_verify, s2, s2, names(s2)))

    w, s, p, pl, an, kw = fresh("p11")                                             # 11 duplicate rows
    sql(pl / "egor.sqlite", "DELETE FROM recursive_operators WHERE rowid = 2")
    R[11] = (outcome(verify_inherited, pl / "egor.sqlite", s, EXT), outcome(v45_verify, pl / "egor.sqlite", w / "parent.sqlite", names(s)))

    w, s, p, pl, an, kw = fresh("p12")                                             # 12a rowid
    sql(pl / "egor.sqlite", "UPDATE v67_ledger SET rowid = rowid + 100")
    R[12] = (outcome(verify_inherited, pl / "egor.sqlite", s, EXT), outcome(v45_verify, pl / "egor.sqlite", w / "parent.sqlite", names(s)))
    w, s, p, pl, an, kw = fresh("p12k", keys=True)                                 # 12b WITHOUT ROWID
    assert typed_rows(sqlite3.connect(s), "v67_keys")[0] == "pk"
    clean68 = outcome(verify_inherited, pl / "egor.sqlite", s)
    clean45 = outcome(v45_verify, pl / "egor.sqlite", w / "parent.sqlite", names(s))
    sql(pl / "egor.sqlite", "UPDATE v67_keys SET v = 2.0 WHERE a = 1 AND b = 2")
    R["12k"] = (clean68, outcome(verify_inherited, pl / "egor.sqlite", s), clean45)

    w, s, p, pl, an, kw = fresh("p13")                                             # 13 EGOR's immutability triggers
    sql(pl / "egor.sqlite", "DROP TRIGGER seeds_no_update")
    R[13] = (outcome(verify_inherited, pl / "egor.sqlite", s, EXT), outcome(v45_verify, pl / "egor.sqlite", w / "parent.sqlite", names(s)))

assert R[4] == ("caught", "passed")
assert R[5] == ("caught", "passed")
assert R[6] == ("caught", "passed")
assert R[7] == ("caught", "caught")
assert R[8] == ("caught", "caught")
assert R[9] == ("caught", "passed")
assert R[10] == ("caught", "passed")
assert R[11] == ("caught", "passed")
assert R[12] == ("caught", "passed")
assert R["12k"] == ("passed", "caught", "error: OperationalError")
assert R[13] == ("caught", "passed")

ROOTF = pathlib.Path(__file__).resolve().parents[2]
for line in ("shutil.copyfile(PARENT,DB)", "SELECT * FROM parent.\"{n}\" EXCEPT SELECT * FROM main.\"{n}\"",
             "ORDER BY rowid'),c.execute(f'SELECT * FROM parent.\"{n}\" ORDER BY rowid')): assert a==b",
             "zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED)", "(OUT/'SHA256SUMS.txt').write_text"):
    assert line in (ROOTF / "records/pasted_egor_v4_5_farm_fibonacci_as_given_2026_12_13.py").read_text(), line
assert "All checks passed under python -O" in (ROOTF / "records/pasted_egor_v7_3_mirror_pair_rsl_as_given_2026_12_14.md").read_text()

print("through EGOR: parent 101/299/300/1 (WAL; main-file copy 0 seeds); snapshot 101 pinned; live runs on to 111; migrated 18 objects, 701 typed rows")
print("Lemma 18: 200 races of 2, 50 of 8, one winner each; Lemma 19: integer 1, real 1.0, text, blob, null all apart")
print("probes: V6.8 handles 13 of 13; V4.5 code catches 7 deleted row and 8 modified rule, misses 4 5 6 9 10 11 12 13, errors on WITHOUT ROWID")
print("all assertions passed")
