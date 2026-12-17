# CLASS: AUDIT
"""
Audit of a pasted document, 2026-12-17: "Full mathematical object: 14-panel three-color grid" (source_image "1000280931.jpg").
Kept as given (the JSON after the word "document:") in records/pasted_14_panel_three_color_grid_as_given_2026_12_17.json.
Who produced the transcription is not stated in the message; the image itself was not supplied.

What the document states, quoted:
  "shape": [14, 100, 9]                    panels, rows, columns; index_base 1
  "alphabet": {"W": 0, "R": 1, "Y": 2}     white, red/pink, yellow/gold
  "adjacency": "same panel and Manhattan distance 1 in row,column; no seam across panels"
  "involution": "(p,r,c) -> (p,r,10-c)"
  "cell_stream_sha256": "dc20a324...b178927"
  "total_color_counts": {"Y": 1797, "R": 6554, "W": 4249}
  "center_column_counts": {"R": 1150, "Y": 137, "W": 113}
  and per panel: the 100 rows and the counts of each colour.

Every stated number recomputed from the rows below: all right.
  - 14 panels x 100 rows x 9 columns = 12600 cells; 1797 + 6554 + 4249 = 12600; all 14 panel counts match.
  - Centre column (c = 5): R 1150, Y 137, W 113 (1150 + 137 + 113 = 1400).
  - The SHA-256 is of the 12600 letters written in panel, row, column order with no separator (the document does not say which
    serialization; with newlines, digits, bytes or JSON the hash differs -- checked below).
  - The involution is a symmetry of the grid: all 1400 rows are palindromes, so (p,r,c) -> (p,r,10-c) maps every cell to a cell of
    the same colour; its fixed cells are the 1400 centre-column cells.

Measured here, beyond the document:
  - Two regimes in the centre column: rows 1..251 (panel 1, panel 2, panel 3 rows 1..51) hold all 137 Y and all 113 W plus one R
    (panel 1 row 1, "YYYYRYYYY"); rows 252..1400 (panel 3 row 52 to panel 14 row 100) are R in every one of the 1149 cells.
    137 + 113 + 1 = 251.
  - 103 distinct rows among 1400; RRRRRRRRR occurs 80 times, WRRRRRRRW 74, RWRRRRRWR 70; 22 rows occur once.
  - No rule of any kind makes a row from the row above: 74 of the 103 rows are followed by two or more different rows. Nor from
    the k rows above, for k = 1..11 (22 conflicting histories still at k = 11). In particular no radius-1 or radius-2 cellular
    automaton fits, with white, cyclic, reflecting or open edges, or with a separate rule per column.
  - Adjacency graph as defined: 14 x (100 x 8 + 99 x 9) = 23674 edges; colour pairs RW 8730, RR 7211, WW 2771, WY 1742, YY 1648,
    RY 1572. Connected one-colour regions: W 1478 (largest 16 cells), R 621 (largest 438), Y 576 (largest 38).
  - Factors: 12600 = 2^3 3^2 5^2 7; 1797 = 3 x 599; 6554 = 2 x 29 x 113; 4249 = 7 x 607; 1150 = 2 x 5^2 x 23; 137 prime, twin
    with 139; 113 prime, not a twin (111 = 3 x 37, 115 = 5 x 23).

Search of the repository (2026-12-17): no tracked file's path holds "1000280931"; no file before today mentions a 14-panel or
three-colour grid. Missing, for one check only: the image 1000280931.jpg, to check the transcription cell by cell against it.
"""
import hashlib
import json
import pathlib
import subprocess
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "records" / "pasted_14_panel_three_color_grid_as_given_2026_12_17.json"
D = json.loads(SRC.read_text())
P = [p["rows"] for p in D["panels"]]
FLAT = [r for p in P for r in p]

# ---- shape and alphabet ----
assert D["shape"] == [14, 100, 9] and D["index_base"] == 1
assert D["alphabet"] == {"W": 0, "R": 1, "Y": 2}
assert [p["panel"] for p in D["panels"]] == list(range(1, 15))
assert all(len(p) == 100 for p in P)
assert all(len(r) == 9 and set(r) <= set("WRY") for r in FLAT)
N_CELLS = 14 * 100 * 9
assert N_CELLS == 12600

# ---- colour counts ----
bad_panels = [p["panel"] for p in D["panels"] if dict(Counter("".join(p["rows"]))) != p["counts"]]
assert bad_panels == [], bad_panels
TOT = Counter("".join(FLAT))
assert dict(TOT) == D["total_color_counts"] == {"Y": 1797, "R": 6554, "W": 4249}
assert sum(TOT.values()) == N_CELLS

# ---- centre column ----
CENTRE = "".join(r[4] for r in FLAT)
assert dict(Counter(CENTRE)) == D["center_column_counts"] == {"R": 1150, "Y": 137, "W": 113}
assert len(CENTRE) == 1400
# two regimes: rows 1..251 hold every Y and W and one R; rows 252..1400 are all R
assert CENTRE[251:] == "R" * 1149
assert CENTRE[250] != "R"
head = Counter(CENTRE[:251])
assert head == Counter({"Y": 137, "W": 113, "R": 1}) and CENTRE[0] == "R" and FLAT[0] == "YYYYRYYYY"
assert 100 + 100 + 51 == 251  # panel 3 row 52 is global row 252

# ---- the hash: letters in panel, row, column order, no separator ----
target = D["cell_stream_sha256"]
assert hashlib.sha256("".join(FLAT).encode()).hexdigest() == target
alph = D["alphabet"]
others = {
    "newline between rows": "\n".join(FLAT).encode(),
    "digits 0/1/2": "".join(str(alph[ch]) for ch in "".join(FLAT)).encode(),
    "byte values": bytes(alph[ch] for ch in "".join(FLAT)),
    "JSON of the rows": json.dumps(P).encode(),
}
for label, b in others.items():
    assert hashlib.sha256(b).hexdigest() != target, label

# ---- the involution is a symmetry ----
assert D["involution"] == "(p,r,c) -> (p,r,10-c)"
assert all(r == r[::-1] for r in FLAT)
moved = sum(1 for r in FLAT for c in range(1, 10) if r[c - 1] != r[(10 - c) - 1])
assert moved == 0
fixed = sum(1 for r in FLAT for c in range(1, 10) if c == 10 - c)
assert fixed == 1400

# ---- repeated rows ----
ROWS = Counter(FLAT)
assert len(ROWS) == 103 and len(set(r[:5] for r in FLAT)) == 103  # a row is fixed by its first 5 cells
assert ROWS.most_common(3) == [("RRRRRRRRR", 80), ("WRRRRRRRW", 74), ("RWRRRRRWR", 70)]
assert sum(1 for v in ROWS.values() if v == 1) == 22


# ---- no rule from the rows above ----
def history_conflicts(k):
    nxt = defaultdict(set)
    for p in P:
        for i in range(k, 100):
            nxt[tuple(p[i - k:i])].add(p[i])
    return len(nxt), sum(1 for v in nxt.values() if len(v) > 1)


assert history_conflicts(1) == (103, 74)
assert all(history_conflicts(k)[1] > 0 for k in range(1, 12))
assert history_conflicts(11)[1] == 22


def ca_conflicts(rad, edge):
    tab = defaultdict(set)
    for p in P:
        for a, b in zip(p, p[1:]):
            for i in range(9):
                nb = []
                for k in range(i - rad, i + rad + 1):
                    if 0 <= k < 9:
                        nb.append(a[k])
                    elif edge == "W":
                        nb.append("W")
                    elif edge == "cyclic":
                        nb.append(a[k % 9])
                    elif edge == "reflect":
                        nb.append(a[-k if k < 0 else 16 - k])
                    else:
                        nb.append("#")
                key = ("".join(nb), i if edge == "per-column" else None)
                tab[key].add(b[i])
    return sum(1 for v in tab.values() if len(v) > 1)


for rad in (1, 2):
    for edge in ("W", "cyclic", "reflect", "open", "per-column"):
        assert ca_conflicts(rad, edge) > 0, (rad, edge)
assert ca_conflicts(1, "W") == 24

# ---- adjacency graph as the document defines it ----
E = Counter()
for p in P:
    for r in range(100):
        for c in range(9):
            if c < 8:
                E["".join(sorted(p[r][c] + p[r][c + 1]))] += 1
            if r < 99:
                E["".join(sorted(p[r][c] + p[r + 1][c]))] += 1
assert sum(E.values()) == 14 * (100 * 8 + 99 * 9) == 23674
assert dict(E) == {"RW": 8730, "RR": 7211, "WW": 2771, "WY": 1742, "YY": 1648, "RY": 1572}

regions = Counter()
largest = Counter()
for p in P:
    seen = set()
    for r in range(100):
        for c in range(9):
            if (r, c) in seen:
                continue
            ch = p[r][c]
            stack = [(r, c)]
            seen.add((r, c))
            size = 0
            while stack:
                a, b = stack.pop()
                size += 1
                for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                    if 0 <= x < 100 and 0 <= y < 9 and (x, y) not in seen and p[x][y] == ch:
                        seen.add((x, y))
                        stack.append((x, y))
            regions[ch] += 1
            largest[ch] = max(largest[ch], size)
assert dict(regions) == {"W": 1478, "R": 621, "Y": 576}
assert dict(largest) == {"W": 16, "R": 438, "Y": 38}


# ---- factors of the stated numbers ----
def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))


assert 12600 == 2 ** 3 * 3 ** 2 * 5 ** 2 * 7
assert 1797 == 3 * 599 and is_prime(599)
assert 6554 == 2 * 29 * 113
assert 4249 == 7 * 607 and is_prime(607)
assert 1150 == 2 * 5 ** 2 * 23
assert is_prime(137) and is_prime(139)
assert is_prime(113) and not is_prime(111) and not is_prime(115)

# ---- repository search: the image is not here ----
try:
    tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, timeout=60).stdout.split("\n")
except OSError:
    tracked = []
if tracked and tracked != [""]:
    assert not [f for f in tracked if "1000280931" in f]

print("14-panel grid: every stated number right -- 12600 cells, Y 1797 R 6554 W 4249, centre R 1150 Y 137 W 113, hash of the")
print("  letters in panel-row-column order; all 1400 rows palindromes; 103 distinct rows; no rule from the 1..11 rows above;")
print("  centre column all R from row 252; 23674 edges")
print("all assertions passed")
