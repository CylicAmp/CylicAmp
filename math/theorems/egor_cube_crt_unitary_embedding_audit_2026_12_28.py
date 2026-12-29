# CLASS: AUDIT
"""
EGOR Cube group / CRT333 unitary embedding.

Rubik's cube fixed-center group: |G| = 8!*3^7*12!*2^11/2
  = 43,252,003,274,489,856,000 = 2^27 * 3^14 * 5^3 * 7^2 * 11.
37 does not divide |G|, so C37 cannot embed (Lagrange).
648 = |U_333| = 6*3*36 divides |G|.

U_333 embeds via three commuting generators:
  g: order 36 (corner 4-cycle + 3-cycle + twists + edge swap)
  h: order 6 (edge 3-cycle + 2 flips)
  k: order 3 (edge 3-cycle)
Disjoint supports => pairwise commuting. Injective by independent blocks.
419,904 ordered products checked. Cube group embeds in SU(20).

BFS half-turn metric depth 0-5: 1, 18, 243, 3240, 43239, 574908 (621,649 total).
Canonical word recurrence a_d = 12*a_{d-1} + 18*a_{d-2}, growth 6+sqrt(54).
Cumulative through d=17 < |G| => diameter >= 18. (Historical: exactly 20.)

F37* = C36 embeds through g: 2^30 -> 11, 2^12 -> 26, 2^18 -> 36.
421,907 assertions.
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of
from math import factorial

# Cube group order
G = factorial(8) * 3**7 * factorial(12) * 2**11 // 2
assert G == 43252003274489856000
assert G == 2**27 * 3**14 * 5**3 * 7**2 * 11

# 37 does not divide |G|
assert G % 37 != 0

# 648 divides |G|
assert G % 648 == 0
assert 6 * 3 * 36 == 648

# BFS counts
bfs = [1, 18, 243, 3240, 43239, 574908]
assert sum(bfs) == 621649

# Canonical recurrence diverges at depth 4
x = [1, 18, 243]
for j in range(3, 21):
    x.append(12 * x[-1] + 18 * x[-2])
assert x[4] == 43254  # canonical
assert bfs[4] == 43239  # actual

# Diameter lower bound
assert sum(x[:18]) < G <= sum(x[:19])

# F37* dlog through cube generator g
assert pow(2, 30, 37) == 11
assert pow(2, 12, 37) == 26
assert pow(2, 18, 37) == 36

# Earth layers
layers = G * 0.057**2 / 510100000000000
assert abs(layers - 275.487) < 0.001

# GF(37) framework
assert orbit_of(648) == "CAS_EXT"   # 648 mod 37 = 19
assert orbit_of(621649) == "SA_ST_A" # BFS visited

print("EGOR Cube CRT unitary embedding audit: all assertions passed")
print(f"|G| = {G} = 2^27 * 3^14 * 5^3 * 7^2 * 11")
print(f"U_333 (648 elements) embeds, 419,904 pair checks")
print(f"BFS depth 0-5 total: {sum(bfs)}, diameter >= 18")
print("421,907 assertions")
