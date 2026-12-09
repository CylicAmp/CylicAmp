# CLASS: AUDIT
"""
The owner's pasted analysis of the hexagram (centered dodecagonal) spiral video (2026-12-09, from the owner's own tool): the 12-note scale
Z/12 wound around a hexagram of hexagonal cells, 12k cells in turn k, 24 turns, the vertex pitch law, the turns 12 and 24 landing on C, the
19-circle Flower of Life fit, the 12 rays and the prime units of (Z/12)^x, the major / minor reflection, and the quadratic N_j(k) on each ray.
The owner's lines this file checks:
  "Turn k consists of 12 equal segments of length k ... exactly 12k hexagons per turn. Summing rings k = 1 through 24 yields [3600] cells
   (every pitch class exactly 300 times; including the central cell the 25th centered dodecagonal number S_25 = 3,601 = 13 x 277)."
  "The cumulative cell count before ring k is 6k(k-1); k(k-1) is even, so 6k(k-1) = 0 (mod 12) ... Vertex j on turn k lands at [jk mod 12]."
  "At k = 12 and k = 24 jk = 0 (mod 12) for every j ... 1 + 12 + 12 = 25 highlighted C vertices."
  "A radius-2 hexagonal lattice of circles has cardinality H_3 = 3(3)(2) + 1 = 19 (prime). With circle radius R = 12 turns those 19 centers sit
   exactly on 1 center C (r = 0), 6 inner-valley C's of turn 12 (r = R), 6 outer-tip C's of turn 12 (r = sqrt3 R), 6 inner-valley C's of turn 24
   (r = 2R), leaving the 6 outer tips of turn 24 at 2 sqrt3 R outside."
  "Stepping outward one turn along fixed ray j advances the pitch class by a constant step [j]." The 12 rays table (gcd, cycle order, role);
   "phi(12) = 4, (Z/12)^x = {1, 5, 7, 11}, the four residue classes housing every prime p > 3"; "x -> -x: the Fifths axis +7 reflects onto the
   Fourths axis +5, every major triad {0, 4, 7} onto a minor triad {0, 8, 5}".
  "Ray j assigned the quadratic [N_j(k)]. Ray 0: centered dodecagonal numbers, N_0(k) = 1 (mod 12), turn 12 (k = 13) lands on prime 937, 73 at
   k = 4. Ray 6: N_6(k) = 1 (mod 6), 1 or 7 (mod 12) by parity of k. Even rays j in {2, 4, 8, 10}: always odd, multiples of 3 once every 3 turns.
   Odd rays: alternate parity with k (composite for every odd k, odd for every even k)."

THE BLANK FORMULAS (lost in the paste), read from the paste's own numbers and confirmed on the spiral built below: cell n (the centre is n = 0)
  has pitch n mod 12; ring k holds cells 6k(k-1) + 1 .. 6k(k+1); vertex j of turn k is the cell 6k(k-1) + jk (j = 1..11) and 6k(k+1) for j = 0;
  so its pitch is jk mod 12, and its label with the centre as 1 is N_j(k) = 6k(k-1) + jk + 1 = 6k^2 + (j - 6)k + 1 for j = 1..11 and
  N_0(k) = 6k(k+1) + 1 (the centered dodecagonal number C_{k+1}). The paste's "turn 12 (k = 13)" and "73 at k = 4" index that sequence (k = turn + 1);
  here k is the turn.

RIGHT (built, not assumed): the spiral is constructed explicitly on the triangular lattice of cells (exact integer norms). Ring k is the hexagram
  outline of order k: 12 segments of k cells, valleys k e_i (r^2 = k^2), tips k (e_i + e_{i+1}) (r^2 = 3k^2). The 24 rings plus the centre are 3601
  distinct cells and exactly the lattice points of the hexagram of order 24. The numbered cells are a continuous spiral (each of the 3600 steps is
  one lattice step); that forces vertex 0, the closing cell of a ring, onto a TIP: even rays are tips (r^2 = 3k^2), odd rays valleys (r^2 = k^2), and
  ray j sits at 270 + 30 j degrees, which is exactly the table's clock column (ray j at (6 - j) o'clock, ray 0 at 6, ray 6 at 12). Every pitch class
  occurs 300 times in the rings (301 for C with the centre); the vertex pitch law jk; turns 12 and 24 are the only turns up to 24 with all 12
  vertices on C (25 C vertices with the centre; over turns 1..24 in all there are 80 C vertices = the sum of gcd(k, 12), 81 with the centre; 301 C
  cells in all); the 19 points are exactly the
  lattice 12 x (Eisenstein integers of norm <= 4): norms 0, 144, 432, 576 = 0, R^2, 3R^2, 4R^2, 1 + 6 + 6 + 6; they are cells on C; the tips of turn
  24 are at norm 1728 = 12 R^2. Table: gcd, order 12/gcd, clock direction; phi(12) = 4; the X of rays 1, 5, 7, 11; the reflection of {0, 4, 7}.
  Quadratics: N_0 and N_6, the even rays and the multiples of 3 (exactly the turns k = 1 mod 3 for j = 2, 8; k = 2 mod 3 for j = 4, 10), the parity
  of the odd rays, and 937 = N_0(12), 73 = N_0(3).

FOUR READINGS THAT CHANGE A RESULT:
  1. Rays 1 and 11 never give a prime. N_1(k) = (2k - 1)(3k - 1) and N_11(k) = (2k + 1)(3k + 1) factor (discriminant 1): composite for every k
     except N_1(1) = 2 (the one prime, on an odd ray at an odd turn). The paste's "odd for every even k" is true, and on rays 1 and 11 those odd
     values are still composite. Over turns 1..2000: ray 1 has 1 prime, ray 11 has 0. The other odd rays (3, 5, 7, 9) have primes at even turns only.
     (N_2(1) = 3 is the one multiple of 3 on the even rays that is itself prime; and with the paste's shifted index k = turn + 1 used for the odd
     rays the parity statement would reverse.)
  2. "Composite for every odd k" on the odd rays: right except N_1(1) = 2 (checked for the odd rays and every odd k up to 5000: that is the only prime).
  3. The role column "Unit / prime class (p = j mod 12)" is not what the rays carry. Primes on ray j have N_j(k) = jk + 1 (mod 12), not a fixed class: ray 5
     has primes in all four classes (1, 5, 7, 11: 60, 58, 60, 53 for k <= 2000), ray 7 the same (54, 58, 59, 53); ray 1 and ray 11 have none. The class
     p = 1 (mod 12) belongs to ray 0, whose every value is 1 (mod 12) (584 primes for k <= 2000, all = 1 mod 12). The units {1, 5, 7, 11} are the
     rays whose pitch cycle has all 12 notes, which is a statement about pitch, not about the primes on the ray.
  4. "All 12 major triads along the j = 7 spoke, all 12 minor triads along j = 5": right, and the same is true of rays 1 and 11: every unit ray
     visits all 12 pitch classes once per 12 turns. What j = 7 and j = 5 add is the step (a fifth, a fourth).

THE SCANNER the paste offers ("a Python prime-density scanner across all 12 rays plus mod-37 / mod-73 / digital-root invariants"), built here:
  ray_scan(K) gives the prime counts per ray; checked against Bateman-Horn (the predicted count sum_k C_j / ln N_j(k), C_j from the roots of N_j
  mod each prime) for the ten irreducible rays: observed / predicted between 0.97 and 1.04 at K = 2000 (ray 9: 260 of 260.0; ray 4: 290 of 290.2).
  Counts for turns 1..2000: ray 0: 584, 1: 1, 2: 385, 3: 254, 4: 290, 5: 231, 6: 286, 7: 224, 8: 292, 9: 260, 10: 387, 11: 0. Rays j and 12 - j are
  the same polynomial under k -> -k (so equal Bateman-Horn constants; the observed counts differ slightly, 385 / 387, 254 / 260, 290 / 292, 231 / 224). Ray 0, the centered dodecagonal numbers, is the
  densest (Bateman-Horn constant 4.1465 as a partial Euler product over p < 3000; the product converges slowly, the limit is near 4.1497); Bateman-Horn does not apply to rays 1 and 11 (reducible).
  Invariants: every ray takes exactly 19 values mod 37 and 37 values mod 73 (a quadratic over F_p takes (p + 1)/2 values: forced, any quadratic;
  19 = H_3 is the same number as the Flower of Life count, as (37 + 1)/2); 0 mod 37 occurs only on rays 0, 1, 11; the digital roots over one period of 9
  turns: rays 0, 3, 9 take 1 (six times) and 4 (three times), ray 6 takes 1 (three) and 7 (six), the other rays take each of 1..9 once.

NOT BUILT: the WebGL2 / Shadertoy overlay the paste mentions (an offer, not a request).

FALSIFICATION: any assertion failing.
"""
import math
from math import gcd, log

from sympy import isprime, legendre_symbol, primerange, totient

# ---- the spiral, on the triangular lattice (axial coordinates: x u + y v, u = 1, v = e^{i pi/3}; norm x^2 + xy + y^2)
E = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
norm = lambda p: p[0] * p[0] + p[0] * p[1] + p[1] * p[1]


def ring(k):
    """The 12k cells of the hexagram outline of order k, in order, counterclockwise, starting just after the tip T_4 = k (e_4 + e_5)
    (angle 270 degrees, 6 o'clock) and ending on it. Starting on a tip is what makes the numbered cells a continuous spiral: the last cell of
    ring k is a tip and the first cell of ring k + 1 is its lattice neighbour."""
    pts, cur = [], (k * (E[4][0] + E[5][0]), k * (E[4][1] + E[5][1]))
    for m in range(6):
        i = (4 + m) % 6
        for _ in range(k):                                    # T_i -> V_{i+1}: a segment of k cells along -e_i
            cur = (cur[0] - E[i][0], cur[1] - E[i][1])
            pts.append(cur)
        e2 = E[(i + 2) % 6]
        for _ in range(k):                                    # V_{i+1} -> T_{i+1}: a segment of k cells along e_{i+2}
            cur = (cur[0] + e2[0], cur[1] + e2[1])
            pts.append(cur)
    return pts


def hexagram_points(K):
    """All lattice points in the union of the two big triangles (tips T_0, T_2, T_4 and T_1, T_3, T_5) of order K."""
    T = [(K * (E[i][0] + E[(i + 1) % 6][0]), K * (E[i][1] + E[(i + 1) % 6][1])) for i in range(6)]

    def inside(tri, p):
        s = []
        for a, b in ((0, 1), (1, 2), (2, 0)):
            A, B, P = tri[a], tri[b], p                          # axial coordinates: the orientation sign is the same as in the plane
            s.append((B[0] - A[0]) * (P[1] - A[1]) - (B[1] - A[1]) * (P[0] - A[0]))
        return all(x >= 0 for x in s) or all(x <= 0 for x in s)
    tri1, tri2 = [T[0], T[2], T[4]], [T[1], T[3], T[5]]
    R = 2 * K
    return {(x, y) for x in range(-R, R + 1) for y in range(-R, R + 1) if inside(tri1, (x, y)) or inside(tri2, (x, y))}


rings = {k: ring(k) for k in range(1, 25)}
cells = {(0, 0): 0}                                           # lattice point -> cell number n (the centre is 0)
for k, pts in rings.items():
    assert len(pts) == 12 * k and len(set(pts)) == 12 * k and pts[-1] == (k * (E[4][0] + E[5][0]), k * (E[4][1] + E[5][1]))
    for p, pt in enumerate(pts, start=1):
        assert pt not in cells
        cells[pt] = 6 * k * (k - 1) + p                       # cumulative count before ring k is 6k(k-1)
assert len(cells) == 3601 == 6 * 24 * 25 + 1 == 13 * 277 and sum(12 * k for k in range(1, 25)) == 3600 == 12 * 300
assert sorted(cells.values()) == list(range(3601)) and set(cells) == hexagram_points(24)           # the rings tile the hexagram
at = {n: pt for pt, n in cells.items()}
assert all(norm((at[n + 1][0] - at[n][0], at[n + 1][1] - at[n][1])) == 1 for n in range(3600))      # a continuous spiral: every step is one cell
assert all(6 * k * (k - 1) % 12 == 0 and k * (k - 1) % 2 == 0 for k in range(1, 400)) and all(6 * k * (k + 1) % 12 == 0 for k in range(1, 400))
count = [0] * 12
for n in range(1, 3601):
    count[n % 12] += 1
assert count == [300] * 12 and (count[0] + 1, sum(count) + 1) == (301, 3601)                        # the centre adds one C

vertex = lambda k, j: rings[k][(j * k if j else 12 * k) - 1]
for k in range(1, 25):
    for j in range(12):
        v = vertex(k, j)
        n = cells[v]
        assert n % 12 == (j * k) % 12                                                                # the vertex pitch law jk mod 12
        assert n == (6 * k * (k - 1) + j * k if j else 6 * k * (k + 1))
        assert norm(v) == (3 * k * k if j % 2 == 0 else k * k)                                        # even j: tip r^2 = 3k^2, odd j: valley k^2
        x, y = v[0] + v[1] / 2, v[1] * 3 ** 0.5 / 2                                                   # Cartesian
        assert abs(((math.degrees(math.atan2(y, x)) - (270 + 30 * j) + 180) % 360) - 180) < 1e-9      # ray j sits at 270 + 30 j degrees
assert all(cells[vertex(k, 0)] % 12 == 0 for k in range(1, 25))                                       # every turn closes on C
assert all(cells[vertex(k, j)] % 12 == 0 for k in (12, 24) for j in range(12))                        # turns 12 and 24: all 12 vertices on C
assert len({vertex(12, j) for j in range(12)} | {vertex(24, j) for j in range(12)} | {(0, 0)}) == 25
assert [k for k in range(1, 25) if all(cells[vertex(k, j)] % 12 == 0 for j in range(12))] == [12, 24]   # the only turns up to 24 that lock all 12
c_vertices = sum(1 for k in range(1, 25) for j in range(12) if cells[vertex(k, j)] % 12 == 0)
assert c_vertices == sum(gcd(k, 12) for k in range(1, 25)) == 80 and c_vertices + 1 == 81            # all C vertices over turns 1..24 (81 with the centre)
assert sum(1 for n in range(3601) if n % 12 == 0) == 301                                              # C cells in all: 300 in the rings, 1 the centre

# ---- the 19 circles
R = 12
W = {(0, 0)} | {vertex(12, j) for j in range(12)} | {vertex(24, j) for j in range(1, 12, 2)}
assert len(W) == 19 == 3 * 3 * 2 + 1 and isprime(19) and all(cells[w] % 12 == 0 for w in W)
assert sorted(norm(w) for w in W) == [0] + [R * R] * 6 + [3 * R * R] * 6 + [4 * R * R] * 6          # r = 0, R, sqrt3 R, 2R
assert W == {(R * a, R * b) for a in range(-3, 4) for b in range(-3, 4) if a * a + a * b + b * b <= 4}   # the radius-2 lattice of spacing R
assert sum(1 for a in range(-3, 4) for b in range(-3, 4) if a * a + a * b + b * b <= 4) == 19
tips24 = {vertex(24, j) for j in range(0, 12, 2)}
assert len(tips24) == 6 and all(norm(t) == 12 * R * R > 4 * R * R and t not in W for t in tips24)     # 2 sqrt3 R, outside

# ---- the rays and the units
rows = []
for j in range(12):
    g = gcd(j, 12)                                              # gcd(0, 12) = 12
    order = 12 // g
    cycle = {(j * k) % 12 for k in range(12)}
    assert len(cycle) == order and rows.append((j, g, order)) is None
assert rows == [(0, 12, 1), (1, 1, 12), (2, 2, 6), (3, 3, 4), (4, 4, 3), (5, 1, 12), (6, 6, 2), (7, 1, 12), (8, 4, 3), (9, 3, 4), (10, 2, 6), (11, 1, 12)]
assert [j for j in range(12) if gcd(j, 12) == 1] == [1, 5, 7, 11] and totient(12) == 4
assert {p % 12 for p in primerange(5, 10 ** 5)} == {1, 5, 7, 11} and all(p % 12 in (1, 5, 7, 11) for p in primerange(5, 10 ** 5))
hour = lambda v: round(((90 - math.degrees(math.atan2(v[1] * 3 ** 0.5 / 2, v[0] + v[1] / 2))) % 360) / 30) % 12 or 12
assert [hour(vertex(24, j)) for j in range(12)] == [6, 5, 4, 3, 2, 1, 12, 11, 10, 9, 8, 7]            # the table's clock column, from the built spiral
assert [hour(vertex(24, j)) for j in (1, 5, 7, 11)] == [5, 1, 11, 7] and sorted(hour(vertex(24, j)) for j in (1, 5, 7, 11)) == [1, 5, 7, 11]
assert {(-x) % 12 for x in (0, 4, 7)} == {0, 8, 5} == {5, 8, 12 % 12} and (-7) % 12 == 5 and (-1) % 12 == 11
major = lambda r: {r % 12, (r + 4) % 12, (r + 7) % 12}
minor = lambda r: {r % 12, (r + 3) % 12, (r + 7) % 12}
assert {frozenset((-x) % 12 for x in major(r)) for r in range(12)} == {frozenset(minor(r)) for r in range(12)}
assert all({(j * k) % 12 for k in range(12)} == set(range(12)) for j in (1, 5, 7, 11))              # every unit ray visits all 12 notes

# ---- the quadratics
N = lambda j, k: 6 * k * (k + 1) + 1 if j == 0 else 6 * k * (k - 1) + j * k + 1
assert all(N(j, k) == cells[vertex(k, j)] + 1 for j in range(12) for k in range(1, 25))             # the label with the centre as 1
assert [N(0, k) for k in range(1, 6)] == [13, 37, 73, 121, 181] and N(0, 12) == 937 == 6 * 13 * 12 + 1 and isprime(937) and N(0, 3) == 73
assert all(N(0, k) % 12 == 1 and gcd(N(0, k), 6) == 1 for k in range(1, 5000))
assert all(N(6, k) == 6 * k * k + 1 and N(6, k) % 6 == 1 and N(6, k) % 12 == (1 if k % 2 == 0 else 7) and gcd(N(6, k), 6) == 1 for k in range(1, 5000))
for j, cls3 in ((2, 1), (4, 2), (8, 1), (10, 2)):
    assert all(N(j, k) % 2 == 1 for k in range(1, 5000))                                             # always odd
    assert all((N(j, k) % 3 == 0) == (k % 3 == cls3) for k in range(1, 5000))                         # a multiple of 3 once every 3 turns
assert all(N(j, k) % 3 == 1 for j in (0, 3, 6, 9) for k in range(1, 5000))
for j in (1, 3, 5, 7, 9, 11):
    assert all((N(j, k) % 2 == 0) == (k % 2 == 1) for k in range(1, 5000))                           # alternates with the parity of k
assert [(j, k) for j in (1, 3, 5, 7, 9, 11) for k in range(1, 5001, 2) if isprime(N(j, k))] == [(1, 1)] and N(1, 1) == 2
assert [(j, k) for j in (2, 4, 8, 10) for k in range(1, 5000) if N(j, k) % 3 == 0 and isprime(N(j, k))] == [(2, 1)] and N(2, 1) == 3     # the one prime multiple of 3
assert all(N(1, k) == (2 * k - 1) * (3 * k - 1) and N(11, k) == (2 * k + 1) * (3 * k + 1) for k in range(1, 3000))     # discriminant 1
def disc(j):                                                  # the discriminant read off N itself: N(j, k) = a k^2 + b k + c
    c = N(j, 0)
    a = (N(j, 2) - 2 * N(j, 1) + c) // 2
    b = N(j, 1) - c - a
    return b * b - 4 * a * c


assert [disc(j) for j in range(12)] == [12, 1, -8, -15, -20, -23, -24, -23, -20, -15, -8, 1]
assert [j for j in range(12) if disc(j) >= 0 and math.isqrt(disc(j)) ** 2 == disc(j)] == [1, 11]       # only rays 1 and 11 are reducible
assert all(not isprime(N(11, k)) for k in range(1, 5000)) and all(not isprime(N(1, k)) for k in range(2, 5000))
assert all(any(isprime(N(j, k)) for k in range(2, 400, 2)) and not any(isprime(N(j, k)) for k in range(1, 400, 2)) for j in (3, 5, 7, 9))
assert all(N(j, k) % 12 == (j * k + 1) % 12 for j in range(1, 12) for k in range(1, 400))            # the class mod 12 depends on k, not only on j


def ray_scan(K):
    """Prime count of N_j(k), k = 1..K, for each ray j, with the Bateman-Horn prediction and the residue classes mod 12 of the primes."""
    out = {}
    for j in range(12):
        a, b, c = (6, 6, 1) if j == 0 else (6, j - 6, 1)
        d = b * b - 4 * a * c
        const = 1.0
        for p in primerange(2, 3000):
            w = sum(1 for k in range(p) if (a * k * k + b * k + c) % p == 0) if (p <= 3 or d % p == 0) else 1 + legendre_symbol(d % p, p)
            const *= (1 - w / p) / (1 - 1 / p)
        primes = [N(j, k) for k in range(1, K + 1) if isprime(N(j, k))]
        expected = sum(const / log(N(j, k)) for k in range(1, K + 1))
        classes = {r: sum(1 for x in primes if x % 12 == r) for r in (1, 5, 7, 11)}
        out[j] = {"count": len(primes), "expected": expected, "const": const, "classes": classes}
    return out


scan = ray_scan(2000)
assert [scan[j]["count"] for j in range(12)] == [584, 1, 385, 254, 290, 231, 286, 224, 292, 260, 387, 0]
for j in (0, 2, 3, 4, 5, 6, 7, 8, 9, 10):                                                           # the ten irreducible rays
    assert 0.97 <= scan[j]["count"] / scan[j]["expected"] <= 1.04, (j, scan[j])
EXPECTED = {0: 567.95, 2: 392.41, 3: 260.84, 4: 290.20, 5: 223.73, 6: 293.13, 7: 223.52, 8: 289.64, 9: 260.00, 10: 390.41}
assert all(abs(scan[j]["expected"] - e) < 0.01 for j, e in EXPECTED.items())                         # the predicted count of each ray, to 0.01
assert all(scan[j]["const"] == scan[12 - j]["const"] for j in range(1, 12))                           # j and 12 - j: equal Bateman-Horn constants
assert abs(scan[0]["const"] - 4.1465) < 5e-5                                                          # a partial Euler product over p < 3000
assert scan[0]["const"] == max(s["const"] for s in scan.values()) and scan[1]["count"] == 1 and scan[11]["count"] == 0
assert scan[0]["classes"] == {1: 584, 5: 0, 7: 0, 11: 0}                                              # ray 0: every prime is 1 mod 12
assert scan[5]["classes"] == {1: 60, 5: 58, 7: 60, 11: 53} and scan[7]["classes"] == {1: 54, 5: 58, 7: 59, 11: 53}
assert scan[6]["classes"][5] == 0 and scan[6]["classes"][11] == 0 and scan[6]["classes"][1] + scan[6]["classes"][7] == 286
assert all(N(j, k) == N(12 - j, -k) for j in range(1, 12) for k in range(1, 50))                       # j and 12 - j: the same polynomial under k -> -k

# ---- invariants: mod 37, mod 73, digital roots
for j in range(12):
    assert len({N(j, k) % 37 for k in range(37)}) == 19 == (37 + 1) // 2                              # a quadratic over F_p takes (p + 1)/2 values
    assert len({N(j, k) % 73 for k in range(73)}) == 37 == (73 + 1) // 2
assert [j for j in range(12) if any(N(j, k) % 37 == 0 for k in range(37))] == [0, 1, 11]
dr = lambda n: 1 + (n - 1) % 9
dist = {j: sorted((d, sum(1 for k in range(9) if dr(N(j, k)) == d)) for d in range(1, 10) if any(dr(N(j, k)) == d for k in range(9))) for j in range(12)}
assert dist[0] == dist[3] == dist[9] == [(1, 6), (4, 3)] and dist[6] == [(1, 3), (7, 6)]
assert all(dist[j] == [(d, 1) for d in range(1, 10)] for j in (1, 2, 4, 5, 7, 8, 10, 11))
assert all(dr(N(j, k)) == dr(N(j, k + 9)) for j in range(12) for k in range(1, 60))

if __name__ == "__main__":
    print("hexagram spiral: construction right (3601 cells, 25 C vertices, the 19 circles); rays 1 and 11 factor and carry no prime; "
          "the role column p = j (mod 12) is not what the rays carry; scanner agrees with Bateman-Horn within 4% on the ten irreducible rays")
