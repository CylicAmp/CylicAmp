# CLASS: AUDIT
"""
Audit of a pasted CSV (owner's message, 2026-12-11: "match this to my rule 30 work"; kept as given in records/pasted_triangle_corner_complex_as_given_2026_12_11.csv),
702 rows n = 1..36, d = 0..n, columns n, d, corner_width, vertices, edges, faces, missing_*, components, holes, euler. No code or definition came with it.

WHAT IT IS (rebuilt, every row matches): the triangle of side n cut into n^2 small triangles (vertices (a, b, c), a + b + c = n); keep the vertices, edges and faces
that lie inside one of the three corner triangles of side w = n - d (a >= n - w, or b >= n - w, or c >= n - w). components and holes are the Betti numbers b0, b1
of the kept complex (computed here by rank over GF(2)), euler = V - E + F = b0 - b1. All 702 rows reproduced exactly.
CLOSED FORMS (checked on every row): full (nothing missing) iff 3w >= 2n; one piece with one hole iff n/2 <= w <= (2n - 1)/3, and the hole is
  the inverted triangle of side k = 2n - 3w (missing faces k^2, missing edges 3k(k - 1)/2, missing vertices (k - 1)(k - 2)/2); three pieces iff 2w < n, with
  V = 3(w + 1)(w + 2)/2, E = 9w(w + 1)/2, F = 3w^2 and missing faces n^2 - 3w^2.

MATCH TO THE RULE 30 WORK (Rule 30: new[x] = old[x - 1] XOR (old[x] OR old[x + 1]), one live cell at row 0):
  * Row t of the triangle has 2t + 1 small triangles, row t of Rule 30's light cone 2t + 1 cells: face (row t, position i) <-> cell (t, x = i - t), a bijection of the
    n^2 faces with rows 0..n-1. A cell's three parents (t, x - 1..x + 1) are, for an upward face, the three faces around its top vertex, and for a downward face, the face
    across its top edge and that face's two neighbours.
  * The three corners are forward light cones: the top corner is the seed's cone for rows 0..w-1; the right and left corners are the cones of the right-edge and left-edge
    cells at row n - w. So the corners are T241 / T243's two boundary regions (theorem_241_rule30_right_boundary_2adic_gf37.py: the right edge is self-contained;
    theorem_243: the left boundary's absorber layers) and the seed region, and the missing middle is where the center column runs -- the column of Wolfram's three open
    problems (theorem_235, theorem_239, theorem_374; math/primes/rule30_scope.py: all three still open). For w <= n/2 every center-column cell of rows w..n-1 is missing.
  * In Rule 30 both edges are all 1s and the right depth-1 diagonal alternates (1 at odd t) -- T241's right-boundary facts -- and these sit in the corner cones.
  * n = 36, d = 18 (w = 18) cuts the cone into four regions of 324 cells (the first level of the Sierpinski cut): live cells apex 187, left 185, right 171, missing 169.
    A finite count; nothing about the open problems follows from it.
  * The n = 2 complex's 6 vertices are the 6 cells of the 64-state triangle of 2026-12-10 (i + j + k = 2); its d = 1 row (one hole) removes the central face whose
    vertices are the three edge midpoints there.
FORCED (n = 36 = 37 - 1): V = 703 = 19 x 37, E = 1998 = 54 x 37, F = 1296 = 36^2; V at n = 35 is 666; the CSV has 702 = 666 + 36 rows.

FALSIFICATION: any assertion failing.
"""
import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
ROWS = [list(map(int, r)) for r in list(csv.reader(open(ROOT / "records" / "pasted_triangle_corner_complex_as_given_2026_12_11.csv")))[1:]]
assert len(ROWS) == 702 == 666 + 36


def complex_counts(n, w):
    V = [(a, b, n - a - b) for a in range(n + 1) for b in range(n + 1 - a)]
    corner = lambda v, k: v[k] >= n - w
    inV = {v for v in V if any(corner(v, k) for k in range(3))}
    E = [((a, b, c), (x, y, z)) for (a, b, c) in V for (x, y, z) in ((a + 1, b - 1, c), (a + 1, b, c - 1), (a, b + 1, c - 1)) if min(x, y, z) >= 0]
    inE = [e for e in E if any(corner(e[0], k) and corner(e[1], k) for k in range(3))]
    F = [((a + 1, b, n - 1 - a - b), (a, b + 1, n - 1 - a - b), (a, b, n - a - b)) for a in range(n) for b in range(n - a)]
    F += [((a + 1, b + 1, n - 2 - a - b), (a + 1, b, n - 1 - a - b), (a, b + 1, n - 1 - a - b)) for a in range(n - 1) for b in range(n - 1 - a)]
    inF = [f for f in F if any(all(corner(v, k) for v in f) for k in range(3))]
    vi = {v: i for i, v in enumerate(sorted(inV))}
    ei = {frozenset(e): i for i, e in enumerate(inE)}

    def rank(rows):
        basis, r = {}, 0
        for x in rows:
            while x:
                h = x.bit_length() - 1
                if h in basis:
                    x ^= basis[h]
                else:
                    basis[h] = x
                    r += 1
                    break
        return r
    r1 = rank([(1 << vi[a]) | (1 << vi[b]) for a, b in inE])
    r2 = rank([sum(1 << ei[frozenset((f[i], f[j]))] for i, j in ((0, 1), (0, 2), (1, 2))) for f in inF])
    assert r2 == len(inF)
    return [len(inV), len(inE), len(inF), len(V) - len(inV), len(E) - len(inE), len(F) - len(inF), len(inV) - r1, len(inE) - r1 - r2, len(inV) - len(inE) + len(inF)]


for r in ROWS:
    n, d, w = r[0], r[1], r[2]
    assert w == n - d and r[3:] == complex_counts(n, w)
    V, E, F, mV, mE, mF, comp, holes, eu = r[3:]
    assert (mF == 0) == (3 * w >= 2 * n)
    if 2 * w >= n and 3 * w <= 2 * n - 1:
        k = 2 * n - 3 * w
        assert (comp, holes, eu) == (1, 1, 0) and (mF, mE, mV) == (k * k, 3 * k * (k - 1) // 2, (k - 1) * (k - 2) // 2)
    if 2 * w < n:
        assert (comp, holes, eu) == (3, 0, 3) and (V, E, F, mF) == (3 * (w + 1) * (w + 2) // 2, 9 * w * (w + 1) // 2, 3 * w * w, n * n - 3 * w * w)
    if 3 * w >= 2 * n:
        assert (comp, holes, eu) == (1, 0, 1)

# Rule 30 on the triangle
def rule30(n):
    rows = [{0: 1}]
    for t in range(1, n):
        p = rows[-1]
        g = lambda x: p.get(x, 0)
        rows.append({x: g(x - 1) ^ (g(x) | g(x + 1)) for x in range(-t, t + 1)})
    return rows


def faces(n):
    out = {}
    for a in range(n):
        for b in range(n - a):
            out[(n - 1 - a, 2 * b - (n - 1 - a))] = ("up", (a + 1, b, n - 1 - a - b), (a, b + 1, n - 1 - a - b), (a, b, n - a - b))
    for a in range(n - 1):
        for b in range(n - 1 - a):
            out[(n - 1 - a, 2 * b + 1 - (n - 1 - a))] = ("down", (a + 1, b + 1, n - 2 - a - b), (a + 1, b, n - 1 - a - b), (a, b + 1, n - 1 - a - b))
    return out


n = 36
FC = faces(n)
assert sorted(FC) == sorted((t, x) for t in range(n) for x in range(-t, t + 1))
for (t, x), f in FC.items():
    if t == 0:
        continue
    kind, verts = f[0], set(f[1:])
    top = {v for v in verts if v[0] == n - t}                          # the vertices on the row above
    parents = {(t - 1, x + e) for e in (-1, 0, 1)} & set(FC)
    if kind == "up":
        assert parents == {p for p in FC if p[0] == t - 1 and top & set(FC[p][1:])} and len(top) == 1
    else:
        across = [p for p in FC if p[0] == t - 1 and len(top & set(FC[p][1:])) == 2]
        assert len(across) == 1 and parents == {across[0], (t - 1, across[0][1] - 1), (t - 1, across[0][1] + 1)} & set(FC)
for w in range(n + 1):
    for (t, x), f in FC.items():
        a = n - 1 - t                                                                    # the face's own (a, b, c) index
        b = (x + t) // 2 if f[0] == "up" else (x + t - 1) // 2
        c = (n - 1 - a - b) if f[0] == "up" else (n - 2 - a - b)
        assert (a >= n - w) == (t <= w - 1)
        assert (b >= n - w) == (t >= n - w and x >= (n - w) - (t - (n - w)))            # right corner = forward cone of the right-edge cell at row n - w
        assert (c >= n - w) == (t >= n - w and x <= -(n - w) + (t - (n - w)))           # left corner = forward cone of the left-edge cell at row n - w
G = rule30(n)
assert all(G[t][t] == 1 and G[t][-t] == 1 for t in range(n)) and all(G[t][t - 1] == t % 2 for t in range(1, n))


def region(t, x, w):
    s = set()
    if t <= w - 1:
        s.add("apex")
    if t >= n - w and x >= (n - w) - (t - (n - w)):
        s.add("right")
    if t >= n - w and x <= -(n - w) + (t - (n - w)):
        s.add("left")
    return s


for w in range(n // 2 + 1):
    assert all(not region(t, 0, w) for t in range(w, n))                                 # the center column below row w is in the missing middle
cnt = {}
for (t, x) in FC:
    s = region(t, x, 18)
    k = "missing" if not s else s.pop()
    c = cnt.setdefault(k, [0, 0])
    c[0] += 1
    c[1] += G[t][x]
assert cnt == {"apex": [324, 187], "left": [324, 185], "right": [324, 171], "missing": [324, 169]}

# the 64-state triangle (2026-12-10) is the n = 2 vertex set
assert sorted((a, b, 2 - a - b) for a in range(3) for b in range(3 - a)) == sorted([(0, 0, 2), (0, 1, 1), (0, 2, 0), (1, 0, 1), (1, 1, 0), (2, 0, 0)])
assert ROWS[3] == [2, 1, 1, 6, 9, 3, 0, 0, 1, 1, 1, 0]
# forced at n = 36
last = [r for r in ROWS if r[0] == 36 and r[1] == 0][0]
assert (last[3], last[4], last[5]) == (703, 1998, 1296) and 703 == 19 * 37 and 1998 == 54 * 37 and 1296 == 36 ** 2
assert [r for r in ROWS if r[0] == 35 and r[1] == 0][0][3] == 666
print("702 rows rebuilt exactly; closed forms on every row; the triangle is Rule 30's light cone, the corners its seed and boundary cones, the hole holds the center column")
print("all assertions passed")
