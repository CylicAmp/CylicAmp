# CLASS: COMPUTATION
"""
The owner, 2026-12-15: "run Layer 4 through EGOR". Layer 4 (the Collatz tail-graph audit) is audited in
pasted_layer4_collatz_tail_graph_audit_2026_12_15.py; FARM 109, which arrived with this message, in pasted_farm109_ghost_sieve_audit_2026_12_15.py.

1. THROUGH EGOR. The engine walk 1 .. 9^4 (plant 1, run 6,560; population 6,561, seed order = 1, 2, ..., 6561) is frozen by the backup API, pinned
   by SHA-256 and migrated into a V6.8 release with three tables (inheriting the walk's 18 objects and 45,921 typed rows), then manifest, package, publish once (a second publish is refused):
     layer4_orbit(n, sigma, a, b, cutoff, odd_run)   for every seed n: the stopping time sigma (first j >= 1 with T^j(n) < n; NULL for n = 1),
                                                    the odd steps a and additive term B of T^sigma(n) = (3^a n + B)/2^sigma, the cutoff
                                                    floor(B/(2^sigma - 3^a)), and the run of consecutive odd steps from n
     layer4_control(l, start, a, b, m, all_contract) the two-state alternating control, L = 1..16, both starting states
     layer4_residue(k, nodes, edges, o_selfloop)    the residue graph mod 2^k built from the ledger's own steps n -> T(n), k = 1..11
   This is its own branch of EGOR's ledger, released from the walk; the RH chain (FARM 091 -> 099 -> 106-S) is a separate lineage.
2. LAYER 4 FROM THE LEDGER (read back by SQL from the published release):
   every n = 2 .. 6561 descends, and T^sigma(n) = (3^a n + B)/2^sigma < n with n > cutoff -- Layer 4's affine map and cutoff on 6,560 integers;
   the longest stopping time in the walk is sigma = 81 at n = 703 (T steps; 27 has 59);
   odd_run(2^L - 1) = L for L = 1..12 (Layer 4's T^j(2^L - 1) = 3^j 2^(L-j) - 1), and odd_run(n) = nu_2(n + 1) for every n (FARM 109's k);
   the residue graph mod 2^k has an O-labelled self-loop at 2^k - 1 for every k = 1..11 (from n = 2^(k+1) - 1 in the ledger), so its maximum cycle
   mean is 1: Layer 4's obstruction, seen in EGOR's own data;
   the alternating control gives M = 2 at L = 8 (and at every even L), the ledger's only non-descending seed is n = 1, and n = 2 has sigma = 1:
   the cutoff lands on the 1 -> 2 cycle;
   FARM 109's census in the ledger: the integers n <= 2^L that do not descend within L steps number 4, 20, 227 for L = 4, 8, 12 = the unbounded
   classes 3, 19, 226 (OEIS A076227) plus n = 1, the one bounded survivor -- right.

FALSIFICATION: any assertion failing.
"""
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
    return (m & -m).bit_length() - 1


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


def control(L, start):
    lab = [1, 0]                                    # state 0 = O, state 1 = E, alternating
    v, a, B = start, 0, 0
    for j in range(L):
        s = lab[v]
        B = 3 ** s * B + s * 2 ** j
        a += s
        v = 1 - v
    return a, B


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
            a, B = control(L, start)
            ok = 3 ** a < 2 ** L
            CTL.append((L, "O" if start == 0 else "E", a, str(B), str(B // (2 ** L - 3 ** a)) if ok else None, int(ok)))
    RES = []
    for k in range(1, 12):
        edges = {(n % 2 ** k, T(n) % 2 ** k, n & 1) for n in order}
        RES.append((k, len({u for u, _, _ in edges} | {v for _, v, _ in edges}), len(edges), int((2 ** k - 1, 2 ** k - 1, 1) in edges)))

    TB = [("layer4_orbit", [("n", "INTEGER PRIMARY KEY"), ("sigma", "INTEGER"), ("a", "INTEGER"), ("b", "TEXT"), ("cutoff", "TEXT"),
                            ("odd_run", "INTEGER NOT NULL")], ORB),
          ("layer4_control", [("l", "INTEGER"), ("start", "TEXT"), ("a", "INTEGER"), ("b", "TEXT"), ("m", "TEXT"), ("all_contract", "INTEGER")], CTL),
          ("layer4_residue", [("k", "INTEGER PRIMARY KEY"), ("nodes", "INTEGER"), ("edges", "INTEGER"), ("o_selfloop", "INTEGER")], RES)]
    db, checked, files = release(live, td, TB, "EGOR_LAYER4")
    CHECKED = checked
    assert checked == (18, 4, 45921), checked                                                 # the walk's 18 objects and 45,921 typed rows inherited
    assert files == ["egor.sqlite", "layer4_control.csv", "layer4_orbit.csv", "layer4_residue.csv"], files
    w = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db)).backup(w)
    try:
        w.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w.close()
    assert stopped                                                                             # EGOR's triggers came through the release

    # ---- Layer 4 read back from the published release ----------------------------------------------------------------------------
    rows = q(db, "SELECT n, sigma, a, b, cutoff, odd_run FROM layer4_orbit ORDER BY n")
    assert len(rows) == N4
    for n, sg, a, b, cut, orun in rows:
        assert orun == nu2(n + 1)                                                             # FARM 109: k = nu_2(x + 1)
        if n == 1:
            assert sg is None and T(1) == 2 and T(2) == 1
            continue
        B, cutoff = int(b), int(cut)
        assert 3 ** a < 2 ** sg and (3 ** a * n + B) % 2 ** sg == 0
        y = (3 ** a * n + B) // 2 ** sg
        x = n
        for _ in range(sg):
            x = T(x)
        assert x == y < n and n > cutoff == B // (2 ** sg - 3 ** a)                          # the affine map and the cutoff
    assert q(db, "SELECT count(*) FROM layer4_orbit WHERE sigma IS NULL")[0][0] == 1
    SIGMA_MAX, SIGMA_ARG = q(db, "SELECT sigma, n FROM layer4_orbit ORDER BY sigma DESC, n LIMIT 1")[0]
    assert (SIGMA_MAX, SIGMA_ARG) == (81, 703) and q(db, "SELECT sigma FROM layer4_orbit WHERE n = 27")[0][0] == 59
    for L in range(1, 13):
        assert q(db, "SELECT odd_run FROM layer4_orbit WHERE n = ?", (2 ** L - 1,))[0][0] == L
    assert q(db, "SELECT count(*) FROM layer4_residue WHERE o_selfloop = 1")[0][0] == 11
    assert q(db, "SELECT nodes FROM layer4_residue WHERE k = 11")[0][0] == 2048
    ctl = {(L, s): (a, b, m, ok) for L, s, a, b, m, ok in q(db, "SELECT l, start, a, b, m, all_contract FROM layer4_control")}
    assert ctl[(8, "O")] == (4, "175", "1", 1) and ctl[(8, "E")] == (4, "350", "2", 1)
    for L in range(2, 17, 2):
        assert max(int(ctl[(L, s)][2]) for s in "OE") == 2                                     # M = 2 at every even L
    assert ctl[(1, "O")][3] == 0 and ctl[(3, "O")][3] == 0                                     # 3 > 2, 9 > 8: no certificate at L = 1, 3
    CENSUS = {}
    for L in (4, 8, 12):
        CENSUS[L] = q(db, "SELECT count(*) FROM layer4_orbit WHERE n <= ? AND (sigma IS NULL OR sigma > ?)", (2 ** L, L))[0][0]
    assert CENSUS == {4: 4, 8: 20, 12: 227}, CENSUS                                           # A076227(L) + 1: 3 + 1, 19 + 1, 226 + 1

print("EGOR: walk 1 .. 9^4 -> release EGOR_LAYER4 (layer4_orbit, layer4_control, layer4_residue); checked", CHECKED)
print("every n = 2 .. 6561 descends through its affine map and cutoff; longest stopping time %d at n = %d" % (SIGMA_MAX, SIGMA_ARG))
print("odd runs: 2^L - 1 -> L (L <= 12), nu_2(n + 1) for all n; O self-loop at 2^k - 1 for k = 1..11; control M = 2 at L = 8 = the 1 -> 2 cycle")
print("census in the ledger: n <= 2^L not descending within L steps:", CENSUS, "= A076227 + n = 1")
print("all assertions passed")
