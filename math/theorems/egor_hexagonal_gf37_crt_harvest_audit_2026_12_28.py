# CLASS: AUDIT
"""
EGOR Hexagonal GF(37) / CRT Harvest audit.

Hexagonal disk D = {(q,r) : max(|q|,|r|,|q+r|) <= 3} has 37 cells.
phi(q,r) = q + 11r mod 37 is a bijection from D to GF(37).
Rotation R(q,r) = (-r, q+r) maps to multiplication by 11 mod 37.

K = <11> = {1, 10, 11, 26, 27, 36} = H union (-H), |K| = 6.
H = IC = {1, 10, 26} (the 137-map orbit).
11^2 = 10, 11^3 = -1, 11^6 = 1 mod 37.

Cayley graph: 111 = 3*37 edges, 90 internal + 21 wrap.
Shell populations 1+6+12+18 = 37.
Graph distance = hexagonal norm (proven via injectivity).

CRT lift T(x) = 307x + 222 mod 333:
  307 mod 9 = 1, mod 37 = 11 (rotation).
  222 mod 9 = 6, mod 37 = 0 (translation).
  54 six-cycles + 3 three-cycles = 333 states.
  Cycles by shell: 3 + 9 + 18 + 27 = 57.

Discrete Maxwell: commuting directional differences verified for all
37 basis functions and all pairs in K (1332 checks).

5289 total assertions passed in source verify.py.
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr

P = 37

# --- Hexagonal disk ---
norm = lambda q, r: max(abs(q), abs(r), abs(q + r))
phi = lambda q, r: (q + 11 * r) % P
R_rot = lambda q, r: (-r, q + r)
Q = lambda q, r: q * q + q * r + r * r

D = {(q, r) for q in range(-3, 4) for r in range(-3, 4) if norm(q, r) <= 3}
assert len(D) == 37

# Bijection
loc = {phi(*v): v for v in D}
assert set(loc) == set(range(P))

# --- Rotation group ---
assert pow(11, 2, 37) == 10   # squares to IC member
assert pow(11, 3, 37) == 36   # = -1, central reflection
assert pow(11, 6, 37) == 1    # order 6

K = {pow(11, k, P) for k in range(6)}
H = {1, 10, 26}
assert K == H | {(-h) % P for h in H}
assert K == {1, 10, 11, 26, 27, 36}

# H is the IC orbit
for h in H:
    assert orbit_of(h) == "IC"

# --- Equivariance ---
for v in D:
    w = v
    for k in range(1, 7):
        w = R_rot(*w)
        assert phi(*w) == pow(11, k, P) * phi(*v) % P
        assert norm(*w) == norm(*v)
    assert w == v

# --- Shell populations ---
shells = {j: [x for x, v in loc.items() if norm(*v) == j] for j in range(4)}
assert [len(shells[j]) for j in range(4)] == [1, 6, 12, 18]
assert 1 + 6 + 12 + 18 == 37

# --- Cayley graph distance = norm ---
from collections import deque
dist = {0: 0}
queue = deque([0])
while queue:
    x = queue.popleft()
    for h in K:
        y = (x + h) % P
        if y not in dist:
            dist[y] = dist[x] + 1
            queue.append(y)

for x, v in loc.items():
    assert dist[x] == norm(*v)

# --- Edge counts ---
edges = {tuple(sorted((x, (x + h) % P))) for x in range(P) for h in K}
natural = {v for v in D if norm(*v) == 1}
internal = {tuple(sorted((phi(*v), phi(v[0] + a, v[1] + b))))
            for v in D for a, b in natural if (v[0] + a, v[1] + b) in D}
assert len(edges) == 111
assert len(internal) == 90
assert internal <= edges
assert len(edges - internal) == 21
assert 111 == 3 * 37

# --- CRT lift T(x) = 307x + 222 mod 333 ---
T = lambda z: (307 * z + 222) % 333

assert 307 % 9 == 1
assert 307 % 37 == 11
assert 222 % 9 == 6
assert 222 % 37 == 0

for x in range(333):
    y = T(x)
    assert y % 9 == (x + 6) % 9
    assert y % 37 == 11 * (x % 37) % 37

# CRT cycle census
from collections import Counter
cyc = Counter()
cycles_by_shell = Counter()
unseen = set(range(333))
while unseen:
    x = min(unseen)
    v = x
    seq = []
    while v not in seq:
        seq.append(v)
        v = T(v)
    assert v == x
    expected_len = 3 if x % 37 == 0 else 6
    assert len(seq) == expected_len
    assert len({dist[a % 37] for a in seq}) == 1
    cyc[len(seq)] += 1
    cycles_by_shell[dist[x % 37]] += 1
    unseen.difference_update(seq)

assert cyc == {3: 3, 6: 54}
assert cycles_by_shell == {0: 3, 1: 9, 2: 18, 3: 27}
assert 3 * 3 + 54 * 6 == 333

# --- GF(37) framework ---
assert orbit_of(37) == "SEAM"
assert orbit_of(6) == "TESLA"
assert orbit_of(3) == "C3"
assert orbit_of(111) == "SEAM"
assert orbit_of(333) == "SEAM"
assert orbit_of(222) == "SEAM"
assert orbit_of(307) == "NEG_H"
assert orbit_of(90) == "SA_ST_A"
assert orbit_of(21) == "SA_ST_B"

# --- Commuting directional differences ---
def delta(f, h):
    return [f[(x + h) % P] - f[x] for x in range(P)]

for j in range(P):
    f = [int(x == j) for x in range(P)]
    for a in K:
        for b in K:
            assert delta(delta(f, a), b) == delta(delta(f, b), a)

print("EGOR Hexagonal GF(37) / CRT Harvest audit: all assertions passed")
print(f"D = 37 cells, phi bijective, R equivariant (ord 6)")
print(f"Cayley graph: 111 edges (90 internal + 21 wrap)")
print(f"CRT: 54 six-cycles + 3 three-cycles = 333")
print(f"K = H union -H, H = IC = {{1, 10, 26}}")
print(f"Maxwell-compatible commuting differences: verified")
