# CLASS: COMPUTATION
"""
The owner, 2026-12-11: "run the rule 30 center column through the missing region" -- the missing middle of the triangle corner complex
(records/pasted_triangle_corner_complex_as_given_2026_12_11.csv; pasted_triangle_corner_complex_rule30_audit_2026_12_11.py), laid over Rule 30's light cone
(one live cell, new[x] = old[x - 1] XOR (old[x] OR old[x + 1])).

THE CENTER COLUMN, rows 0..35: 110111001100010110010011101011100111 (OEIS A051023's first 36 terms).
WHERE IT CROSSES THE MISSING REGION (every one of the 702 rows; ledger records/rule30_center_column_missing_region_2026_12_11.csv):
  * nothing missing (3w >= 2n): no center cell is missing.
  * one hole (n/2 <= w <= (2n - 1)/3): the center cells of rows w .. 2(n - w) - 1 are in the hole -- exactly k = 2n - 3w of them, the hole's own side.
  * three pieces (2w < n): the center cells of rows w .. n - 1, the last d rows of the column.
  For n = 36: d = 13..18 (w = 23..18) are the holes, of side 3, 6, 9, 12, 15, 18, carrying that many center cells (bits in the ledger);
  at d = 18 the 18 center cells of rows 18..35 are 010011101011100111 (11 ones, 7 zeros); at d = 36 all 36 (21 ones, 15 zeros).
  Whole missing region of n = 36: live cells for each d in the ledger (d = 18: 169 of 324).
THE RELAYED BOUNDARY RESULTS (records/pasted_rule30_boundary_message_as_given_2026_12_11.md), right:
  * the 37 cells next to the right edge (depths 0..36) repeat with period 16,384 = 2^14 from step 0 (no transient);
  * the 37 cells next to the left edge enter an 8-step cycle after 46 steps.
  Both strips run on their own (a cell at depth j from either edge depends only on depths j - 2, j - 1, j one step earlier), which is why the 37-cell strips can be
  iterated exactly: right new[j] = old[j] XOR (old[j-1] OR old[j-2]), left new[j] = old[j-2] XOR (old[j-1] OR old[j]); checked against the full Rule 30 for 80 steps.
  Right periods by width 1, 2, 4, 5, 8, 16, 17: 1, 2, 4, 8, 32, 128, 256 (T241, T243: the right boundary's periods are powers of 2). Left: width 16 enters a
  4-cycle after 13 steps, width 30 an 8-cycle after 31, width 37 an 8-cycle after 46 (T243: the left boundary's absorber layers).

FALSIFICATION: any assertion failing.
"""
import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
ROWS = [list(map(int, r)) for r in list(csv.reader(open(ROOT / "records" / "pasted_triangle_corner_complex_as_given_2026_12_11.csv")))[1:]]


def rule30(n):
    rows = [{0: 1}]
    for t in range(1, n):
        p = rows[-1]
        g = lambda x: p.get(x, 0)
        rows.append({x: g(x - 1) ^ (g(x) | g(x + 1)) for x in range(-t, t + 1)})
    return rows


G = rule30(36)
CENTER = [G[t][0] for t in range(36)]
assert "".join(map(str, CENTER)) == "110111001100010110010011101011100111"


def kept(n, w, t, x):
    return t <= w - 1 or (t >= n - w and x >= (n - w) - (t - (n - w))) or (t >= n - w and x <= -(n - w) + (t - (n - w)))


LEDGER = []
for r in ROWS:
    n, d = r[0], r[1]
    w = n - d
    miss = [(t, x) for t in range(n) for x in range(-t, t + 1) if not kept(n, w, t, x)]
    assert len(miss) == r[8]
    cc = [t for t in range(n) if not kept(n, w, t, 0)]
    if 3 * w >= 2 * n:
        assert cc == []
    elif 2 * w >= n:
        assert cc == list(range(w, 2 * (n - w))) and len(cc) == 2 * n - 3 * w
    else:
        assert cc == list(range(w, n)) and len(cc) == d
    LEDGER.append([n, d, w, len(miss), sum(G[t][x] for t, x in miss), len(cc), sum(CENTER[t] for t in cc), "".join(str(CENTER[t]) for t in cc)])
L36 = {row[1]: row for row in LEDGER if row[0] == 36}
assert L36[18][3:] == [324, 169, 18, 11, "010011101011100111"] and L36[36][5:7] == [36, 21] and L36[12][3:6] == [0, 0, 0]
OUT = ROOT / "records" / "rule30_center_column_missing_region_2026_12_11.csv"
text = "n,d,corner_width,missing_cells,missing_live,center_cells_missing,center_ones_missing,center_bits_missing\n" + "".join(",".join(map(str, row)) + "\n" for row in LEDGER)
if OUT.exists():
    assert OUT.read_text() == text
else:
    OUT.write_text(text)

# the boundary strips
def step_right(s):
    return [s[j] ^ ((s[j - 1] if j >= 1 else 0) | (s[j - 2] if j >= 2 else 0)) for j in range(len(s))]


def step_left(s):
    return [(s[j - 2] if j >= 2 else 0) ^ ((s[j - 1] if j >= 1 else 0) | s[j]) for j in range(len(s))]


row, R, L = {0: 1}, [1] + [0] * 36, [1] + [0] * 36
for t in range(80):
    assert R == [row.get(t - j, 0) for j in range(37)] and L == [row.get(-t + j, 0) for j in range(37)]
    g = lambda x: row.get(x, 0)
    row = {x: 1 for x in range(-t - 1, t + 2) if g(x - 1) ^ (g(x) | g(x + 1))}
    R, L = step_right(R), step_left(L)


def cycle(step, W):
    s, seen, t = [1] + [0] * (W - 1), {}, 0
    while True:
        k = tuple(s)
        if k in seen:
            return seen[k], t - seen[k]
        seen[k] = t
        s, t = step(s), t + 1


assert cycle(step_right, 37) == (0, 16384) and 16384 == 2 ** 14
assert cycle(step_left, 37) == (46, 8)
assert [cycle(step_right, W)[1] for W in (1, 2, 4, 5, 8, 16, 17)] == [1, 2, 4, 8, 32, 128, 256]
assert [cycle(step_left, W) for W in (16, 30)] == [(13, 4), (31, 8)]
print("center column through the missing region: 702 rows (ledger saved); hole of side k holds exactly k center cells; boundary strips: right period 16384, left 46 + 8")
print("all assertions passed")
