# CLASS: AUDIT
"""
EGOR Steiner metric and half-perimeter audit.

Steiner minimum tree for n terminals: shortest connected network
spanning a given set of points (may add junction points).

I. Equilateral unit triangle: Steiner point = centroid.
   L = sqrt(3) > 3/2 = half-perimeter: RIGHT.
   Three branches of 1/2 at 120 degrees give terminal separation
   sqrt(3)/2 ≈ 0.866, not 1. So 3/2 is a bound, not a solution.

II. Scalene 3-4-5 triangle: all angles < 120 degrees, interior
    Steiner point exists. L^2 = (a^2+b^2+c^2+4*sqrt(3)*Delta)/2.
    L = sqrt(25+12*sqrt(3)) ≈ 6.766 > 6 = half-perimeter: RIGHT.

III. Unit square: optimal tree has two junctions, three pairings.
     Opposite-corner pairing: L >= 2*sqrt(2) ≈ 2.828.
     Adjacent pairing: L = 1+sqrt(3) ≈ 2.732 (minimum).
     Half-perimeter = 2 < 1+sqrt(3): RIGHT.
     Outer edges = 1/sqrt(3), middle = 1-1/sqrt(3).

120-degree junction angle -> 120 mod 37 = 9 (SA_ST_A): the Steiner
angle constraint lives in the orbit of the FARM active set.
6 assertions in source verify.py.
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr
from math import sqrt, dist, acos, degrees, pi
import cmath

# --- I. Equilateral unit triangle ---
# Steiner point = centroid, each branch 1/sqrt(3), total sqrt(3)
L_eq = 3 / sqrt(3)
assert abs(L_eq - sqrt(3)) < 1e-15
assert sqrt(3) > 1.5

# Three branches of 1/2 at 120 degrees give separation sqrt(3)/2 != 1
p1 = 0.5 * cmath.exp(1j * 0)
p2 = 0.5 * cmath.exp(1j * 2 * pi / 3)
p3 = 0.5 * cmath.exp(1j * 4 * pi / 3)
assert abs(abs(p1 - p2) - sqrt(3) / 2) < 1e-15
assert sqrt(3) / 2 < 1

# --- II. 3-4-5 triangle ---
a, b, c = 3, 4, 5
Delta = 6
assert a * b // 2 == Delta
L_sq = (a**2 + b**2 + c**2 + 4 * sqrt(3) * Delta) / 2
assert abs(L_sq - (25 + 12 * sqrt(3))) < 1e-12
L_345 = sqrt(L_sq)
assert L_345 > 6

angles = []
for sides in [(3, 4, 5), (4, 5, 3), (5, 3, 4)]:
    A, B, C = sides
    angles.append(degrees(acos((A**2 + B**2 - C**2) / (2 * A * B))))
assert all(ang < 120 for ang in angles)

# --- III. Unit square ---
X = (1 / (2 * sqrt(3)), 0.5)
Y = (1 - 1 / (2 * sqrt(3)), 0.5)
pts = [(0, 0), (0, 1), (1, 0), (1, 1)]
L_square = sum(dist(p, X if p[0] == 0 else Y) for p in pts) + dist(X, Y)
assert abs(L_square - (1 + sqrt(3))) < 1e-12
assert 1 + sqrt(3) > 2

outer = dist((0, 0), X)
middle = dist(X, Y)
assert abs(outer - 1 / sqrt(3)) < 1e-12
assert abs(middle - (1 - 1 / sqrt(3))) < 1e-12

# Diagonal pairing is worse
assert 2 * sqrt(2) > 1 + sqrt(3)

# --- GF(37) framework ---
# 120-degree junction angle: 120 mod 37 = 9 -> SA_ST_A
assert 120 % 37 == 9
assert orbit_of(120) == "SA_ST_A"

# 3 (half-peri equil rounded) -> C3
assert orbit_of(3) == "C3"

# 6 (half-peri 3-4-5) -> TESLA
assert orbit_of(6) == "TESLA"

# sqrt(3) integer proxy 1732 -> C3 (mod 37 = 30)
assert 1732 % 37 == 30
assert orbit_of(1732) == "C3"

# 1+sqrt(3) integer proxy 2732 -> C9 (mod 37 = 31)
assert 2732 % 37 == 31
assert orbit_of(2732) == "C9"

print("EGOR Steiner metric audit: all assertions passed")
print(f"Equilateral: sqrt(3) = {sqrt(3):.6f} > 3/2: RIGHT")
print(f"3-4-5: sqrt(25+12*sqrt(3)) = {L_345:.6f} > 6: RIGHT")
print(f"Square: 1+sqrt(3) = {1+sqrt(3):.6f} > 2: RIGHT")
print(f"120 mod 37 = 9 -> SA_ST_A (Steiner angle in active orbit)")
