# CLASS: AUDIT
"""
EGOR shared GF(37) determinant factor and complementary adic towers.

E(q,r) = qI + rR, det E = q^2+qr+r^2.
B37=E(3,4), B109=E(7,5), B7=E(2,1), B73=E(8,1).
M63=B37*B109, D_63=4033=37*109=Phi_36(2).
M137=B37*B7*B73, D_137=18907=37*7*73.
Shared factor: gcd(D_63, 137-63) = gcd(4033,74) = 37.
Intersection index 2060863, cyclic, CRT rotation a=1455977.
B37*C37 = 37*R: complementary orientations with roots 11 and 27.
Hensel lift through 20 levels with joint CRT inverse.

Negative control: D_10=111, D_26=703, gcd=37 but gcd(111,16)=1
(same determinant prime, different orientations, no shared lattice factor).

129,067 assertions in source verify.py.
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr
from math import gcd

# --- Eisenstein lattice determinants ---
assert 3**2 + 3*4 + 4**2 == 37
assert 4**2 + 4*3 + 3**2 == 37
assert 7**2 + 7*5 + 5**2 == 109
assert 2**2 + 2*1 + 1**2 == 7
assert 8**2 + 8*1 + 1**2 == 73

# --- Factored determinants ---
assert 63**2 + 63 + 1 == 4033
assert 4033 == 37 * 109
assert 4033 == 2**12 - 2**6 + 1  # Phi_36(2)
assert 137**2 + 137 + 1 == 18907
assert 18907 == 37 * 7 * 73

# --- Shared factor ---
assert gcd(4033, 137 - 63) == 37
assert gcd(4033, 74) == 37

# --- Intersection ---
N = 4033 * 18907 // 37
assert N == 2060863

# --- CRT rotation ---
a = 1455977
assert a % 4033 == 64
assert a % 18907 == 138
assert (a * a - a + 1) % N == 0

# --- Complementary orientation ---
# E(3,4)*E(4,3) = E(0, 37) = 37*R
assert 3 * 4 - 4 * 3 == 0
assert 3 * 3 + 4 * 4 + 4 * 3 == 37

# --- Negative control ---
assert 10**2 + 10 + 1 == 111
assert 26**2 + 26 + 1 == 703
assert gcd(111, 703) == 37
assert gcd(111, 26 - 10) == 1  # no shared lattice factor

# --- Hensel: roots 11 and 27 = 1-11 mod 37 ---
assert pow(11, 3, 37) == 36  # 11^3 = -1
assert pow(27, 3, 37) == 36  # 27^3 = -1
assert (11 + 27) % 37 == 1   # conjugate pair sums to 1
assert (11 * 27) % 37 == 1   # product of roots of X^2-X+1
b = 11
for n in range(1, 21):
    p = 37**n
    c = (1 - b) % p
    assert (b * b - b + 1) % p == 0
    assert (c * c - c + 1) % p == 0
    assert gcd(b - c, p) == 1  # distinct roots
    # Joint CRT inverse on grid
    for x in range(-3, 4):
        for y in range(-3, 4):
            z = (x + b * y) % p
            w = (x + c * y) % p
            yy = ((z - w) * pow(b - c, -1, p)) % p
            xx = (z - b * yy) % p
            assert (xx, yy) == (x % p, y % p)
    delta = (-(b * b - b + 1) // p * pow(2 * b - 1, -1, 37)) % 37
    b += p * delta

# --- GF(37) framework ---
assert 63 % 37 == 26
assert 137 % 37 == 26
assert orbit_of(63) == "IC"
assert orbit_of(137) == "IC"
assert orbit_of(4033) == "SEAM"
assert orbit_of(18907) == "SEAM"
assert orbit_of(109) == "NQR17"
assert orbit_of(73) == "NEG_H"

print("EGOR shared GF(37) determinant factor audit: all assertions passed")
print(f"D_63 = 4033 = 37*109 = Phi_36(2)")
print(f"D_137 = 18907 = 37*7*73")
print(f"Shared index = 37, intersection index = {N}")
print(f"CRT rotation a = {a}, a^2-a+1 = 0 mod {N}")
print(f"B37*C37 = 37*R, roots 11 and 27 (conjugate pair)")
