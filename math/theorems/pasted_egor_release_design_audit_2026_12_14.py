# CLASS: AUDIT
"""
Another tool's re-run of the EGOR release design (V6.7 -> V6.8 migration), pasted by the owner 2026-12-14; claims kept in
records/pasted_egor_release_design_as_given_2026_12_14.md. Each behaviour re-run here, in a fresh temporary directory.

RIGHT, all five (the paste says "the four claims" and then lists five rows; all five are right):
  1. A WAL commit leaves the main database file byte for byte the same (SHA-256 before = after), and a second connection reads the
     new row.
  2. So a copy of the main file alone misses committed data: 0 rows in the copy, 1 in the live database. After a checkpoint the main
     file changes and a plain copy holds the row.
  3. The backup API takes a frozen snapshot that includes what is in the WAL (1 row) and leaves out later commits (live 2, snapshot 1).
  4. Publication by hard link (os.link onto a name that must not exist) has exactly one winner: 300 races of 2 publishers and 100 of 8,
     one winner each time, the file holds the winner's bytes. os.replace in its place lets every publisher "succeed" and the last write
     silently wins.
  5. python -O removes assert: a gate written as assert prints "published anyway" (exit 0); the same gate written as require(), an
     explicit raise, stops it under -O as well.

Reported in the paste and not re-run here: "12/12 passed" -- its harness is not in the paste or the repo. The migration itself
(V6.7 database, V6.8 script) is in neither.

IN THE REPO, AND WHAT THIS CHANGED:
  - Every audit file of this repository checks by assert, so under -O each one passes without checking (shown below on the CI
    harness's own failing file, "assert 1 + 1 == 3": exit 0 under -O). tests/test_session_audit_files.py now raises at import
    under -O and runs each file with PYTHONOPTIMIZE removed from its environment (both checked below).
  - EGOR V7.3 (the owner's, same day): "All checks passed under python -O", "Package publication uses no-overwrite hard link",
    "V7.2 archive pinned to its observed digest" -- the same design. Its numbers were re-run here without -O and are right
    (pasted_egor_v7_3_mirror_pair_rsl_audit_2026_12_14.py), so the -O question does not touch them.
  - egor_engine.py (the repo's EGOR rebuild) keeps SQLite's default rollback journal: after a commit the main file holds the rows,
    and a plain copy of it is complete (checked below). kernel/sovereign_kernel_v3.py runs in WAL mode: a plain copy of its database
    file can miss committed rows (behaviour 2); nothing in the repo copies it.

FALSIFICATION: any assertion failing.
"""
import hashlib
import os
import pathlib
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import threading

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))


def holds(rel, text):
    p = ROOT / rel
    assert p.exists(), rel
    assert text in p.read_text(), (rel, text)


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def rows(path):
    c = sqlite3.connect(path)
    try:
        return c.execute("SELECT count(*) FROM t").fetchone()[0]
    finally:
        c.close()


with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    live = td / "live.db"
    con = sqlite3.connect(live)
    assert con.execute("PRAGMA journal_mode=WAL").fetchone()[0] == "wal"
    con.execute("PRAGMA wal_autocheckpoint=0")
    con.execute("CREATE TABLE t(x)")
    con.commit()
    con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    h0 = sha(live)

    # 1. a WAL commit leaves the main file unchanged, and readers see the row
    con.execute("INSERT INTO t VALUES (1)")
    con.commit()
    assert sha(live) == h0
    assert rows(live) == 1

    # 2. a copy of the main file alone misses it
    shutil.copyfile(live, td / "copy.db")
    assert rows(td / "copy.db") == 0

    # 3. the backup API snapshot has it, and not what comes after
    snap = sqlite3.connect(td / "snap.db")
    con.backup(snap)
    snap.close()
    con.execute("INSERT INTO t VALUES (2)")
    con.commit()
    assert rows(td / "snap.db") == 1 and rows(live) == 2

    # after a checkpoint the main file changes and a plain copy is complete
    con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    assert sha(live) != h0
    shutil.copyfile(live, td / "copy2.db")
    assert rows(td / "copy2.db") == 2
    con.close()

    # 4. hard-link publication: exactly one winner
    def race(n, trial, op):
        final = td / ("pub_%s_%d_%d.bin" % (op, n, trial))
        bar = threading.Barrier(n)
        won = []

        def publisher(i):
            tmp = td / ("tmp_%s_%d_%d_%d" % (op, n, trial, i))
            tmp.write_bytes(b"publisher %d" % i)
            bar.wait()
            try:
                if op == "link":
                    os.link(tmp, final)
                else:
                    os.replace(tmp, final)
                won.append(i)
            except FileExistsError:
                pass

        ts = [threading.Thread(target=publisher, args=(i,)) for i in range(n)]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
        return won, final.read_bytes()

    for n, trials in ((2, 300), (8, 100)):
        for trial in range(trials):
            won, data = race(n, trial, "link")
            assert len(won) == 1 and data == b"publisher %d" % won[0]
    won, _ = race(8, 0, "replace")
    assert len(won) == 8                                   # with overwrite every publisher "wins"

    # 5. assert under -O, and require() in its place
    gate = "ok = False\nassert ok, 'gate'\nprint('published anyway')\n"
    r = subprocess.run([sys.executable, "-O", "-c", gate], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout.strip() == "published anyway"
    r = subprocess.run([sys.executable, "-c", gate], capture_output=True, text=True)
    assert r.returncode != 0 and "AssertionError" in r.stderr
    req = ("def require(c, m):\n    if not c:\n        raise SystemExit('BLOCKED: ' + m)\n"
           "ok = False\nrequire(ok, 'gate')\nprint('published anyway')\n")
    r = subprocess.run([sys.executable, "-O", "-c", req], capture_output=True, text=True)
    assert r.returncode != 0 and "published anyway" not in r.stdout and "BLOCKED: gate" in r.stderr

    # the repo's own audit files under -O, and the CI harness guard
    bad = td / "bad.py"
    bad.write_text("assert 1 + 1 == 3\n")
    r = subprocess.run([sys.executable, "-O", str(bad)], capture_output=True, text=True)
    assert r.returncode == 0                               # the failing file passes under -O
    r = subprocess.run([sys.executable, "-O", "-c", "import sys; sys.path.insert(0, 'tests'); import test_session_audit_files"],
                       capture_output=True, text=True, cwd=ROOT)
    assert r.returncode != 0 and "under python -O" in r.stderr
    import importlib.util
    spec = importlib.util.spec_from_file_location("harness", ROOT / "tests" / "test_session_audit_files.py")
    harness = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(harness)
    old = os.environ.get("PYTHONOPTIMIZE")
    os.environ["PYTHONOPTIMIZE"] = "1"
    try:
        rc, last = harness.run_file(bad)
    finally:
        if old is None:
            del os.environ["PYTHONOPTIMIZE"]
        else:
            os.environ["PYTHONOPTIMIZE"] = old
    assert rc != 0 and "AssertionError" in last           # the harness strips PYTHONOPTIMIZE: the file is checked

    # egor_engine: default journal, a plain copy after commit is complete
    from egor_engine import Engine
    e = Engine(td / "egor.db")
    assert e.db.execute("PRAGMA journal_mode").fetchone()[0] == "delete"
    e.plant(1)
    e.run(10)
    n_seeds = e.db.execute("SELECT count(*) FROM seeds").fetchone()[0]
    shutil.copyfile(td / "egor.db", td / "egor_copy.db")
    c = sqlite3.connect(td / "egor_copy.db")
    assert c.execute("SELECT count(*) FROM seeds").fetchone()[0] == n_seeds == 11
    c.close()
    e.close()

holds("kernel/sovereign_kernel_v3.py", 'conn.execute("PRAGMA journal_mode=WAL;")')
holds("records/pasted_egor_v7_3_mirror_pair_rsl_as_given_2026_12_14.md", "All checks passed under python -O")
holds("records/pasted_egor_v7_3_mirror_pair_rsl_as_given_2026_12_14.md", "Package publication uses no-overwrite hard link")
holds("records/pasted_egor_v7_3_mirror_pair_rsl_as_given_2026_12_14.md", "V7.2 archive pinned to its observed digest")
holds("tests/test_session_audit_files.py", "if sys.flags.optimize:")
holds("records/pasted_egor_release_design_as_given_2026_12_14.md", "12/12 passed")

print("1 WAL commit: main file hash unchanged, reader sees 1 row; 2 main-file copy 0 rows; 3 backup snapshot 1, live 2")
print("4 hard link: 300 races of 2 and 100 of 8, one winner each (os.replace: 8 of 8 'win'); 5 assert gone under -O, require() stops it")
print("repo: audit files pass vacuously under -O -> CI harness now refuses -O and strips PYTHONOPTIMIZE; egor_engine copy complete")
print("all assertions passed")
