"""egor_release.py -- the EGOR V6.8 release design, built from the owner's two pastes of 2026-12-14.

The V6.8 migration script and the V6.7 database are not in the repository. What the pastes specify is built here:
  - authenticate the exact snapshot it migrates: freeze the parent through SQLite's backup API (committed WAL frames included,
    later commits excluded) and require its SHA-256 to equal the pinned digest, before and after the migration;
  - check every inherited schema object (tables, indexes, triggers) and every inherited row TYPED, with its _rowid_ (or its primary
    key for a WITHOUT ROWID table): tau(v) = (typeof(v), v), so integer 1 and real 1.0 differ (Lemma 19);
  - write a manifest of every payload file and return its digest as the anchor, kept OUTSIDE the payload;
  - publish by hard link onto a name that must not exist: one winner, the target left as it was (Lemma 18);
  - every gate is require(), an explicit raise, so `python -O` cannot remove it.
Run on an EGOR database in math/theorems/egor_v6_8_migration_through_egor_2026_12_14.py.
"""
import csv
import hashlib
import json
import os
import pathlib
import sqlite3
import zipfile


class ReleaseBlocked(Exception):
    pass


def require(ok, msg):
    if not ok:
        raise ReleaseBlocked(msg)


def sha256(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def freeze(src, dest):
    """Backup-API snapshot of src into dest (which must not exist); returns its SHA-256."""
    dest = pathlib.Path(dest)
    require(not dest.exists(), "snapshot target exists: %s" % dest)
    s = sqlite3.connect(str(src))
    d = sqlite3.connect(str(dest))
    try:
        s.backup(d)
        d.execute("PRAGMA journal_mode=DELETE")
    finally:
        d.close()
        s.close()
    return sha256(dest)


def tables(con):
    return [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]


def objects(con):
    rows = con.execute("SELECT type, name, tbl_name, sql FROM sqlite_master")
    return sorted(rows, key=lambda r: tuple("" if v is None else str(v) for v in r))


def typed_rows(con, table):
    """('rowid' | 'pk', rows): each row is (_rowid_, typeof(c1), c1, typeof(c2), c2, ...) or, WITHOUT ROWID, ordered by the key."""
    info = list(con.execute('PRAGMA table_info("%s")' % table))
    cols = [r[1] for r in info]
    sel = ", ".join('typeof("%s"), "%s"' % (c, c) for c in cols)
    try:
        return "rowid", list(con.execute('SELECT _rowid_, %s FROM "%s" ORDER BY _rowid_' % (sel, table)))
    except sqlite3.OperationalError:
        pk = [r[1] for r in sorted(info, key=lambda r: r[5]) if r[5] > 0]
        require(pk, "%s: no rowid and no primary key" % table)
        order = ", ".join('"%s"' % c for c in pk)
        return "pk", list(con.execute('SELECT %s FROM "%s" ORDER BY %s' % (sel, table, order)))


def verify_inherited(child, parent, extended=()):
    """Every parent schema object present unchanged; every parent row present with the same type, value and rowid (or key).
    A table in `extended` may gain rows after the inherited ones and nothing else. Returns (objects, tables, rows) checked."""
    c = sqlite3.connect(str(child))
    p = sqlite3.connect(str(parent))
    try:
        pobj = objects(p)
        cobj = set(objects(c))
        gone = [o[1] for o in pobj if o not in cobj]
        require(not gone, "inherited schema objects changed or removed: %s" % gone)
        n_rows = 0
        for t in tables(p):
            kp, rp = typed_rows(p, t)
            kc, rc = typed_rows(c, t)
            require(kp == kc, "%s: key kind changed" % t)
            if t in extended:
                require(rc[:len(rp)] == rp, "%s: inherited rows changed (value, type, rowid or count)" % t)
            else:
                require(rc == rp, "%s: inherited rows differ (value, type, rowid or count)" % t)
            n_rows += len(rp)
        require(c.execute("PRAGMA integrity_check").fetchone() == ("ok",), "integrity_check failed")
        return len(pobj), len(tables(p)), n_rows
    finally:
        c.close()
        p.close()


def write_manifest(payload, parent_digest):
    payload = pathlib.Path(payload)
    files = sorted(f for f in payload.iterdir() if f.is_file() and f.name != "MANIFEST.json")
    m = {"parent_snapshot_sha256": parent_digest, "files": {f.name: sha256(f) for f in files}}
    (payload / "MANIFEST.json").write_text(json.dumps(m, indent=1, sort_keys=True) + "\n")
    return sha256(payload / "MANIFEST.json")


def verify_manifest(payload, anchor):
    payload = pathlib.Path(payload)
    mf = payload / "MANIFEST.json"
    require(mf.exists() and sha256(mf) == anchor, "manifest does not match its anchor")
    m = json.loads(mf.read_text())
    present = {f.name for f in payload.iterdir() if f.is_file() and f.name != "MANIFEST.json"}
    require(present == set(m["files"]), "payload files differ from the manifest")
    for name, h in m["files"].items():
        require(sha256(payload / name) == h, "%s changed after the manifest" % name)
    return m


def migrate(snapshot, pinned, workdir, new_tables=(), appended=(), extended=()):
    """new_tables: (name, [(column, type)], rows); appended: (existing table, rows). Returns (payload dir, anchor, checked)."""
    require(sha256(snapshot) == pinned, "parent snapshot is not the pinned one")
    payload = pathlib.Path(workdir) / "payload"
    payload.mkdir(parents=True)
    child = payload / "egor.sqlite"
    s = sqlite3.connect(str(snapshot))
    d = sqlite3.connect(str(child))
    try:
        s.backup(d)
        d.execute("PRAGMA journal_mode=DELETE")
        for name, cols, rows in new_tables:
            require(name not in tables(d), "%s already exists in the parent" % name)
            d.execute('CREATE TABLE "%s" (%s)' % (name, ", ".join('"%s" %s' % ct for ct in cols)))
            d.executemany('INSERT INTO "%s" VALUES (%s)' % (name, ",".join("?" * len(cols))), rows)
            with open(payload / (name + ".csv"), "w", newline="") as f:
                w = csv.writer(f)
                w.writerow([c for c, _ in cols])
                w.writerows(rows)
        for name, rows in appended:
            require(name in extended, "%s is not declared as extended" % name)
            n = len(rows[0])
            d.executemany('INSERT INTO "%s" VALUES (%s)' % (name, ",".join("?" * n)), rows)
        d.commit()
    finally:
        d.close()
        s.close()
    checked = verify_inherited(child, snapshot, extended)
    require(sha256(snapshot) == pinned, "parent snapshot changed during the migration")
    return payload, write_manifest(payload, pinned), checked


def package(payload, zip_path):
    zip_path = pathlib.Path(zip_path)
    require(not zip_path.exists(), "package file exists: %s" % zip_path)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(pathlib.Path(payload).iterdir()):
            z.write(f, f.name)
    with zipfile.ZipFile(zip_path) as z:
        require(z.testzip() is None, "zip test failed")
    return sha256(zip_path)


def publish(src, final):
    """Hard link src to final. final must not exist: one publisher wins, and a target already there is left as it was."""
    try:
        os.link(src, final)
    except FileExistsError:
        raise ReleaseBlocked("target exists, left as it was: %s" % final)
