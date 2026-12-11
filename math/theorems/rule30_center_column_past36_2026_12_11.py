# CLASS: COMPUTATION
"""
The owner, 2026-12-11: "run the center column past 36 rows" -- continuing rule30_center_column_missing_region_2026_12_11.py (n <= 36).

THE CENTER COLUMN TO 100,000 ROWS (Rule 30, one live cell): saved bit for bit in records/rule30_center_column_100000_2026_12_11.txt; identical to the repo's
  own math/primes/rule30_scope.py center_column (two implementations). Ones: 21 of 36, 52 of 100, 481 of 1,000, 5,032 of 10,000, 50,098 of 100,000.
THE CORNER TABLE PAST n = 36: every row for n = 37..72 rebuilt (records/triangle_corner_complex_n37_72_2026_12_11.csv, 1,998 rows) -- the same three regimes and closed
  forms hold on every row; rebuilt here again from scratch for n = 37 and n = 72 (all d).
THE CENTER COLUMN THROUGH THE MISSING REGION PAST 36: ledger for n = 37..100, every d (records/rule30_center_column_missing_region_n37_100_2026_12_11.csv, 4,448 rows:
  missing cells, live cells there, center cells there and their ones). The rule found at n <= 36 continues: a hole of side k = 2n - 3w holds exactly k center cells;
  three pieces hold the last d. At the halfway cut d = n/2 (even n) the hole is the largest, side n/2, and holds the second half of the column, rows n/2 .. n - 1:
  n = 100: 25 ones of 50; n = 1,000: 226 of 500; n = 10,000: 2,561 of 5,000; n = 100,000: 25,003 of 50,000.
BUILT IN: the table for n = 37..72 has sum (n + 1) = 38 + ... + 73 = 1,998 rows; at n = 72 the full triangle has 73 x 74 / 2 = 2,701 = 37 x 73 vertices.

FALSIFICATION: any assertion failing.
"""
import csv
import importlib.util
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def center_column(N):
    row, out = 1 << N, []
    for _ in range(N):
        out.append((row >> N) & 1)
        row = (row << 1) ^ (row | (row >> 1))           # cell x at bit N + x: new[x] = old[x - 1] XOR (old[x] OR old[x + 1])
    return out


C = center_column(100000)
S = "".join(map(str, C))
assert S[:36] == "110111001100010110010011101011100111"
spec = importlib.util.spec_from_file_location("rule30_scope_mod", ROOT / "math" / "primes" / "rule30_scope.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert list(mod.center_column(100000)) == C
assert [S[:N].count("1") for N in (36, 100, 1000, 10000, 100000)] == [21, 52, 481, 5032, 50098]
COL = ROOT / "records" / "rule30_center_column_100000_2026_12_11.txt"
if COL.exists():
    assert COL.read_text().strip() == S
else:
    COL.write_text(S + "\n")

# the corner table past n = 36
src = (ROOT / "math" / "theorems" / "pasted_triangle_corner_complex_rule30_audit_2026_12_11.py").read_text()
exec(src[src.index("def complex_counts"):src.index("for r in ROWS:")])
EXT = [list(map(int, r)) for r in list(csv.reader(open(ROOT / "records" / "triangle_corner_complex_n37_72_2026_12_11.csv")))[1:]]
assert len(EXT) == 1998 == sum(range(38, 74)) and [r[:2] for r in EXT] == [[n, d] for n in range(37, 73) for d in range(n + 1)]
for r in EXT:
    n, d, w = r[0], r[1], r[2]
    V, E, F, mV, mE, mF, comp, holes, eu = r[3:]
    assert w == n - d and (mF == 0) == (3 * w >= 2 * n) and eu == V - E + F == comp - holes
    if 2 * w >= n and 3 * w <= 2 * n - 1:
        k = 2 * n - 3 * w
        assert (comp, holes) == (1, 1) and (mF, mE, mV) == (k * k, 3 * k * (k - 1) // 2, (k - 1) * (k - 2) // 2)
    elif 2 * w < n:
        assert (comp, holes) == (3, 0) and (V, E, F, mF) == (3 * (w + 1) * (w + 2) // 2, 9 * w * (w + 1) // 2, 3 * w * w, n * n - 3 * w * w)
    else:
        assert (comp, holes, mF) == (1, 0, 0)
for r in EXT:
    if r[0] in (37, 72):
        assert r[3:] == complex_counts(r[0], r[2])
full72 = [r for r in EXT if r[0] == 72 and r[1] == 0][0]
assert full72[3:6] == [2701, 7884, 5184] and 2701 == 37 * 73 == 73 * 74 // 2

# the center column through the missing region, n = 37..100
rows2d = [{0: 1}]
for t in range(1, 100):
    p = rows2d[-1]
    g = lambda x: p.get(x, 0)
    rows2d.append({x: g(x - 1) ^ (g(x) | g(x + 1)) for x in range(-t, t + 1)})
assert [rows2d[t][0] for t in range(100)] == C[:100]


def kept(n, w, t, x):
    return t <= w - 1 or (t >= n - w and x >= (n - w) - (t - (n - w))) or (t >= n - w and x <= -(n - w) + (t - (n - w)))


LEDGER = []
for n in range(37, 101):
    for d in range(n + 1):
        w = n - d
        miss = [(t, x) for t in range(n) for x in range(-t, t + 1) if not kept(n, w, t, x)]
        cc = [t for t in range(n) if not kept(n, w, t, 0)]
        if 3 * w >= 2 * n:
            assert cc == [] and miss == []
        elif 2 * w >= n:
            assert cc == list(range(w, 2 * (n - w))) and len(miss) == (2 * n - 3 * w) ** 2
        else:
            assert cc == list(range(w, n)) and len(miss) == n * n - 3 * w * w
        LEDGER.append([n, d, w, len(miss), sum(rows2d[t][x] for t, x in miss), len(cc), sum(C[t] for t in cc)])
assert len(LEDGER) == 4448
OUT = ROOT / "records" / "rule30_center_column_missing_region_n37_100_2026_12_11.csv"
text = "n,d,corner_width,missing_cells,missing_live,center_cells_missing,center_ones_missing\n" + "".join(",".join(map(str, r)) + "\n" for r in LEDGER)
if OUT.exists():
    assert OUT.read_text() == text
else:
    OUT.write_text(text)
for n, ones in ((100, 25), (1000, 226), (10000, 2561), (100000, 25003)):
    w = n // 2
    assert 2 * w >= n and 3 * w <= 2 * n - 1 and 2 * n - 3 * w == n // 2                     # the halfway cut is a hole of side n/2
    assert sum(C[w:n]) == ones and len(C[w:n]) == n // 2
print("center column to 100,000 rows (matches rule30_scope.py); corner table n = 37..72 and its closed forms; missing-region ledger n = 37..100; halfway-cut windows to 100,000")
print("all assertions passed")
