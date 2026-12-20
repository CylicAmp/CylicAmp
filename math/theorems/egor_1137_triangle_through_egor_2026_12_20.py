# CLASS: COMPUTATION
"""
The owner, 2026-12-20: "run the 1137 triangle through EGOR" -- the triangle of the pasted document checked in
pasted_1137_triangle_rows_16_24_audit_2026_12_20.py (source as given: records/pasted_1137_triangle_rows_16_24_as_given_2026_12_20.md).

THE TRIANGLE. The stream 1137 1137 ... written into rows of 1, 2, 3, ... digits, each row continuing where the last stopped (cell
(r, c) sits at stream position T_(r-1) + c - 1, phase = position mod 4, digit = 1 1 3 7 by phase). The shifted triangle is the same
through row 14 and one position later from row 15 on. Shell of a cell in an N-row triangle: 1 + min((r - 1) // 2, N - r, c - 1, r - c)
(shell 1 = the perimeter; peeling a shell leaves the triangle three rows smaller).

1. THROUGH EGOR. The engine walk 1 .. 9^4 is frozen, pinned by SHA-256 and migrated into release EGOR_1137_TRIANGLE (18 objects and
   45,921 rows inherited), then manifest, package, publish once (a second publish is refused), with five tables:
     tri_cells(tri, row, col, pos, phase, digit, shell15, shell20, shell24)   600 cells: 'pure' and 'shifted', rows 1 .. 24
     tri_rows(tri, row, digits, phase, digit_sum, dr, m37, m73, m137, m333, m30003, m303060303)   48 rows
     tri_locks(item, lhs, rhs)          the differences of rows 15 and 23, R_4, R_6, 303,060,303, the row-24 frames, the sums, S(10)
     tri_dr(row, dr)                    row digital roots of the pure stream, rows 1 .. 96
     tri_diamond(name, rows, cells, digit_sum)   the 29-row and 30-row diamonds of the 15-row triangle
2. READ BACK BY SQL from the published release, every one right:
   every cell's digit is the stream digit of its phase; shifted = pure through row 14, phase + 1 from row 15 on; every row string
   (group_concat of its cells) = tri_rows.digits and every row digit sum = the sum of its cells; totals 300 cells, 900 in both;
   the paste's table: all 20 strings, digital roots and residues of rows 15 .. 24;
   shells from the cells: 15 rows 42 / 126, interior 78 / 234, core 1 / 13 / 711; 20 rows 57 / 169, shell 2 48 / 144, interior 153 / 457,
   core 1 / 13; 24 rows 69 / 207, 60 / 184, 51 / 149, 42 / 130, 33 / 97, 24 / 72, 15 / 43, core 6 / 18 (1 / 71 / 711); shifted 69 / 203,
   interior 231 / 697, core 1 / 11 / 113;
   row 15: shifted - pure = 234 R_4; row 23: shifted - pure = 234 R_6, both 212,142,212 mod 303,060,303; row 24 = 379 x and 457 x the
   frame 303,060,303 * 9901 * 99990001, both 666 mod 999; sums 134,951,968,016,186,346,828,522 and 176,148,568,484,233,151,508,990;
   dr(row r + 24) = dr(row r) for rows 1 .. 72, and no shorter period; diamonds 225 cells / 673 and 240 / 720 from the cells.
3. NEW FROM THE TABLES. Of the eight shells of the pure 24-row triangle, shells 1, 6 and 8 have mean exactly 3 (207/69, 72/24, 18/6);
   shells 2, 3, 4, 5, 7 do not (184/60, 149/51, 130/42, 97/33, 43/15). Any 4 consecutive stream digits sum to 12, so a row's digit sum
   is 12 per whole block plus the digits of its last r mod 4 cells; the 24 rows hold 300 = 75 x 4 cells, so the total is 75 x 12 = 900.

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
SEED = "1137"
AUDIT = ROOT / "math" / "theorems" / "pasted_1137_triangle_rows_16_24_audit_2026_12_20.py"
PASTE = (ROOT / "records" / "pasted_1137_triangle_rows_16_24_as_given_2026_12_20.md").read_text(encoding="utf-8")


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


def dr(n):
    return 1 + (n - 1) % 9


def shell(N, r, c):
    return 1 + min((r - 1) // 2, N - r, c - 1, r - c) if r <= N else None


# ---- the cells -------------------------------------------------------------------------------------------------------------
CELLS, ROWS = [], []
for tri in ("pure", "shifted"):
    for r in range(1, 25):
        start = (r - 1) * r // 2 + (1 if tri == "shifted" and r >= 15 else 0)
        for c in range(1, r + 1):
            pos = start + c - 1
            CELLS.append((tri, r, c, pos, pos % 4, int(SEED[pos % 4]), shell(15, r, c), shell(20, r, c), shell(24, r, c)))
assert len(CELLS) == 600
DIG = {(t, r, c): d for t, r, c, _, _, d, _, _, _ in CELLS}
QS = (37, 73, 137, 333, 30003, 303060303)
for tri in ("pure", "shifted"):
    for r in range(1, 25):
        s = "".join(str(DIG[(tri, r, c)]) for c in range(1, r + 1))
        v = int(s)
        ROWS.append((tri, r, s, [x for x in CELLS if x[:3] == (tri, r, 1)][0][4], sum(map(int, s)), dr(v)) + tuple(v % m for m in QS))
R4 = sum(10 ** (4 * j) for j in range(4))
R6 = sum(10 ** (4 * j) for j in range(6))
F = 303060303
PR = {r: int(s) for t, r, s, *_ in ROWS if t == "pure"}
SH = {r: int(s) for t, r, s, *_ in ROWS if t == "shifted"}
LOCKS = [("R_4", str(R4), "1 + 10^4 + 10^8 + 10^12"), ("R_6", str(R6), str(3 * 7 * 13 * 37 * 73 * 137 * 9901 * 99990001)),
         ("303060303", str(F), str(3 * 3 * 7 * 13 * 37 * 73 * 137)),
         ("row 15 shifted - pure", str(SH[15] - PR[15]), str(234 * R4)), ("row 23 shifted - pure", str(SH[23] - PR[23]), str(234 * R6)),
         ("row 24 pure", str(PR[24]), str(379 * F * 9901 * 99990001)), ("row 24 shifted", str(SH[24]), str(457 * F * 9901 * 99990001)),
         ("sum pure", str(sum(PR.values())), "134951968016186346828522"),
         ("sum shifted", str(sum(SH.values())), "176148568484233151508990"),
         ("S(10), Brick 4", str(11 * (10 * 12 + 2 * 3) // 2), "693")]
DRR = []
for r in range(1, 97):
    start = (r - 1) * r // 2
    DRR.append((r, dr(int("".join(SEED[(start + c) % 4] for c in range(r))))))
D15 = sum(d for (t, r, c), d in DIG.items() if t == "pure" and r <= 15)
DIAM = [("29-row shared apex", 29, 2 * 120 - 15, 2 * D15 - sum(map(int, str(PR[15])))),
        ("30-row double seam", 30, 2 * 120, 2 * D15)]

with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)
    live = td / "egor.sqlite"
    e = Engine(live)
    e.plant(1)
    assert e.run(N4 - 1) == N4 - 1
    e.db.commit()
    e.close()
    TB = [("tri_cells", [("tri", "TEXT"), ("row", "INTEGER"), ("col", "INTEGER"), ("pos", "INTEGER"), ("phase", "INTEGER"),
                         ("digit", "INTEGER"), ("shell15", "INTEGER"), ("shell20", "INTEGER"), ("shell24", "INTEGER")], CELLS),
          ("tri_rows", [("tri", "TEXT"), ("row", "INTEGER"), ("digits", "TEXT"), ("phase", "INTEGER"), ("digit_sum", "INTEGER"),
                        ("dr", "INTEGER"), ("m37", "INTEGER"), ("m73", "INTEGER"), ("m137", "INTEGER"), ("m333", "INTEGER"),
                        ("m30003", "INTEGER"), ("m303060303", "INTEGER")], ROWS),
          ("tri_locks", [("item", "TEXT PRIMARY KEY"), ("lhs", "TEXT"), ("rhs", "TEXT")], LOCKS),
          ("tri_dr", [("row", "INTEGER PRIMARY KEY"), ("dr", "INTEGER")], DRR),
          ("tri_diamond", [("name", "TEXT PRIMARY KEY"), ("rows", "INTEGER"), ("cells", "INTEGER"), ("digit_sum", "INTEGER")], DIAM)]
    db, checked, files = release(live, td, TB, "EGOR_1137_TRIANGLE")
    assert checked == (18, 4, 45921), checked
    assert files == ["egor.sqlite"] + sorted(t + ".csv" for t, _, _ in TB), files
    w = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db)).backup(w)
    try:
        w.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w.close()
    assert stopped                                                                  # EGOR's triggers came through the release

    # ---- cells and rows ----
    assert q(db, "SELECT count(*) FROM tri_cells WHERE digit != CASE phase WHEN 0 THEN 1 WHEN 1 THEN 1 WHEN 2 THEN 3 ELSE 7 END") == [(0,)]
    assert q(db, "SELECT count(*) FROM tri_cells a JOIN tri_cells b ON a.row = b.row AND a.col = b.col WHERE a.tri = 'pure' AND "
                 "b.tri = 'shifted' AND ((a.row <= 14 AND b.pos != a.pos) OR (a.row >= 15 AND b.pos != a.pos + 1))") == [(0,)]
    got = q(db, "SELECT tri, row, group_concat(digit, '') FROM (SELECT * FROM tri_cells ORDER BY tri, row, col) GROUP BY tri, row")
    assert len(got) == 48
    for tri, r, s in got:
        assert s == "".join(str(DIG[(tri, r, c)]) for c in range(1, r + 1))
    assert q(db, "SELECT count(*) FROM tri_rows a JOIN (SELECT tri, row, sum(digit) s FROM tri_cells GROUP BY tri, row) b "
                 "ON a.tri = b.tri AND a.row = b.row WHERE a.digit_sum != b.s") == [(0,)]
    assert q(db, "SELECT tri, count(*), sum(digit) FROM tri_cells GROUP BY tri ORDER BY tri") == [("pure", 300, 900), ("shifted", 300, 900)]
    for tri, r, s, ph, ds, d, *res in [tuple(x) for x in q(db, "SELECT * FROM tri_rows ORDER BY tri, row")]:
        assert d == dr(int(s)) and list(res) == [int(s) % m for m in QS]
        if r >= 15:
            assert ("| %s | %d / " % (s, d)) in PASTE, (tri, r)
    TABLE = {(r, "pure"): x for r, x in ((15, (51, 41)), (17, (1, 1)), (18, (13, 13)), (19, (54, 26)), (20, (61, 12)), (22, (59, 67)))}
    for (r, t), (a, b) in TABLE.items():
        assert q(db, "SELECT m73, m137 FROM tri_rows WHERE tri = ? AND row = ?", (t, r)) == [(a, b)]
    assert q(db, "SELECT m73, m137 FROM tri_rows WHERE tri = 'shifted' AND row IN (17, 18, 20) ORDER BY row") == [(1, 1), (37, 37), (32, 126)]
    assert q(db, "SELECT row, m37 FROM tri_rows WHERE tri = 'shifted' AND row IN (15, 21, 22, 23) ORDER BY row") == [
        (15, 1), (21, 35), (22, 0), (23, 11)]
    assert q(db, "SELECT m137 FROM tri_rows WHERE tri = 'shifted' AND row IN (19, 22) ORDER BY row") == [(113,), (1,)]
    assert q(db, "SELECT tri, m37, m333 FROM tri_rows WHERE row = 23 ORDER BY tri") == [("pure", 11, 233), ("shifted", 11, 233)]
    assert q(db, "SELECT m37, m73 FROM tri_rows WHERE tri = 'pure' AND row = 21") == [(29, 29)]
    assert q(db, "SELECT count(*) FROM tri_rows WHERE row = 16 AND m30003 = 0") == [(2,)]
    assert q(db, "SELECT count(*) FROM tri_rows WHERE row = 24 AND m303060303 = 0 AND m37 = 0 AND m73 = 0 AND m137 = 0 AND m333 = 0") == [(2,)]
    assert q(db, "SELECT a.m303060303 FROM tri_rows a JOIN tri_rows b ON a.row = b.row AND a.tri = 'pure' AND b.tri = 'shifted' "
                 "WHERE a.row = 23 AND a.m303060303 = b.m303060303") == [(212142212,)]

    # ---- shells ----
    def shells(col, tri, nrows):
        return q(db, "SELECT %s, count(*), sum(digit) FROM tri_cells WHERE tri = ? AND row <= ? GROUP BY %s ORDER BY %s"
                 % (col, col, col), (tri, nrows))
    S15, S20, S24, S24s = shells("shell15", "pure", 15), shells("shell20", "pure", 20), shells("shell24", "pure", 24), \
        shells("shell24", "shifted", 24)
    assert S15 == [(1, 42, 126), (2, 33, 101), (3, 24, 72), (4, 15, 47), (5, 6, 14)]
    assert S20 == [(1, 57, 169), (2, 48, 144), (3, 39, 115), (4, 30, 90), (5, 21, 63), (6, 12, 40), (7, 3, 5)]
    assert S24 == [(1, 69, 207), (2, 60, 184), (3, 51, 149), (4, 42, 130), (5, 33, 97), (6, 24, 72), (7, 15, 43), (8, 6, 18)]
    assert S24s[0] == (1, 69, 203) and S24s[-1] == (8, 6, 8)
    assert [sum(x[2] for x in S[1:]) for S in (S15, S20, S24, S24s)] == [234, 457, 693, 697]
    MEAN3 = [k for k, c, s in S24 if s == 3 * c]
    assert MEAN3 == [1, 6, 8]

    def core(col, tri, nrows, k):
        rows = q(db, "SELECT row, group_concat(digit, '') FROM (SELECT * FROM tri_cells WHERE tri = ? AND row <= ? AND %s = ? "
                     "ORDER BY row, col) GROUP BY row ORDER BY row" % col, (tri, nrows, k))
        return [s for _, s in rows], [r for r, _ in rows]
    assert core("shell15", "pure", 15, 5) == (["1", "13", "711"], [9, 10, 11])
    assert core("shell20", "pure", 20, 7) == (["1", "13"], [13, 14])
    assert core("shell24", "pure", 24, 8)[0] == ["1", "71", "711"] and core("shell24", "shifted", 24, 8)[0] == ["1", "11", "113"]

    # ---- locks, dr cycle, diamonds ----
    L = dict((i, (a, b)) for i, a, b in q(db, "SELECT item, lhs, rhs FROM tri_locks"))
    for item, (a, b) in L.items():
        if item != "R_4":
            assert a == b, item
    assert int(L["R_4"][0]) == 1 + 10 ** 4 + 10 ** 8 + 10 ** 12 and int(L["R_6"][0]) == (10 ** 24 - 1) // (10 ** 4 - 1)
    assert int(L["row 24 pure"][0]) % 999 == int(L["row 24 shifted"][0]) % 999 == 666
    DRS = dict(q(db, "SELECT row, dr FROM tri_dr"))
    assert all(DRS[r] == DRS[r + 24] for r in range(1, 73))
    assert all(any(DRS[r] != DRS[r + L_] for r in range(1, 97 - L_)) for L_ in range(1, 24))
    assert [DRS[r] for r in range(15, 25)] == [2, 3, 4, 7, 3, 6, 9, 5, 8, 9]
    assert q(db, "SELECT 2 * sum(digit) - (SELECT sum(digit) FROM tri_cells WHERE tri = 'pure' AND row = 15), 2 * count(*) - 15 "
                 "FROM tri_cells WHERE tri = 'pure' AND row <= 15") == [(673, 225)]
    assert q(db, "SELECT name, cells, digit_sum FROM tri_diamond ORDER BY rows") == [("29-row shared apex", 225, 673),
                                                                                     ("30-row double seam", 240, 720)]
    # the row digit sums: 3 x length + the leftover partial block
    RS = q(db, "SELECT row, phase, digit_sum FROM tri_rows WHERE tri = 'pure' ORDER BY row")
    for r, ph, s in RS:
        full, left = divmod(r, 4)
        assert s == 12 * full + sum(int(SEED[(ph + 4 * full + j) % 4]) for j in range(left))
    assert sum(s for _, _, s in RS) == 900 == 75 * 12

AUD = AUDIT.read_text(encoding="utf-8")
assert "assert SH_[\"24\"][5][1:3] == (24, 72) and SH_[\"24\"][-1][1:3] == (6, 18)" in AUD

print("EGOR_1137_TRIANGLE released (checked %s): 600 cells, 48 rows, read back by SQL -- every digit on its phase, every row string and "
      "sum from its cells, the paste's table rows 15 .. 24, shells 126/234, 169/144/457, 207/693, 203/697, cores 1/13/711, 1/13, "
      "1/71/711, 1/11/113, row 23 = 234 R_6 apart, row 24 = 379 / 457 x the frame, dr period 24, diamonds 225/673 and 240/720; "
      "mean-3 shells of the 24-row triangle: %s" % (checked, MEAN3))
