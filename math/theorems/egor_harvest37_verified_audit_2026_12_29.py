#!/usr/bin/env python3
"""Audit: EGOR.Harvest37.Verified — spectral operator over F37.

Source: owner paste, 2026-12-29.

Operator T = [[35,22],[22,35]] over GF(37).
det(T) = 35^2 - 22^2 = 1 mod 37.
Eigenvalues: 35+22=20, 35-22=13, with 20*13=1 (reciprocal).
Both have exact order 36 (primitive roots of F37*).
Diagonalization via diag(x,y) = (x+y, x-y), inverse uses 2^{-1}=19.
T^36 = I (full period), T^18 = -I (half return).
Q(x,y) = x^2 - y^2 invariant under T.
Cubic subgroup {1,10,26}: 20^12=26, 13^12=10.
Quartic subgroup {1,6,31,36}: 20^9=31, 13^9=6.
"""
import sys
sys.path.insert(0, ".")
from functions import orbit_of

p = 37

# --- Determinant ---
assert (35 * 35 - 22 * 22) % p == 1

# --- Eigenvalues ---
assert (35 + 22) % p == 20
assert (35 - 22) % p == 13
assert (20 * 13) % p == 1  # reciprocal pair

# --- Exact order 36 ---
for lam in [20, 13]:
    assert pow(lam, 36, p) == 1
    for d in [1, 2, 3, 4, 6, 9, 12, 18]:
        assert pow(lam, d, p) != 1, f"{lam}^{d} = 1"

# --- Inverse of 2 ---
assert (2 * 19) % p == 1

# --- Half return: 20^18 = 13^18 = -1 ---
assert pow(20, 18, p) == p - 1
assert pow(13, 18, p) == p - 1

# --- Cubic subgroup ---
assert pow(20, 12, p) == 26
assert pow(13, 12, p) == 10
assert pow(26, 3, p) == 1
assert pow(10, 3, p) == 1
cubic = sorted([pow(26, k, p) for k in range(3)])
assert cubic == [1, 10, 26]

# --- Quartic subgroup ---
assert pow(20, 9, p) == 31
assert pow(13, 9, p) == 6
assert pow(31, 2, p) == p - 1  # = -1
assert pow(6, 2, p) == p - 1
quartic = sorted([pow(31, k, p) for k in range(4)])
assert quartic == [1, 6, 31, 36]

# --- Order-6 subgroup ---
g6 = pow(20, 6, p)
order6 = sorted(set(pow(g6, k, p) for k in range(6)))
assert order6 == [1, 10, 11, 26, 27, 36]

# --- Repunit ---
assert 3 * 37 == 111
assert 2 * 111 == 3 * 74
assert 74 == 2 * 37

# --- Sector partition algebra: p^2 = (2p-1) + (p-1)^2 ---
for n in range(100):
    assert n ** 2 == (2 * n - 1) + (n - 1) ** 2 or n == 0

# --- Quadratic form invariance (numerical check) ---
def actT(x, y):
    return (35 * x + 22 * y) % p, (22 * x + 35 * y) % p

def Q37(x, y):
    return (x * x - y * y) % p

for x in range(p):
    for y in range(p):
        tx, ty = actT(x, y)
        assert Q37(tx, ty) == Q37(x, y), f"Q not invariant at ({x},{y})"

# --- Full-period closure T^36 = I (numerical check on all 37^2 vectors) ---
for x in range(p):
    for y in range(p):
        vx, vy = x, y
        for _ in range(36):
            vx, vy = actT(vx, vy)
        assert (vx, vy) == (x, y), f"T^36 != I at ({x},{y})"

# --- Half-return T^18 = -I (numerical check on all 37^2 vectors) ---
for x in range(p):
    for y in range(p):
        vx, vy = x, y
        for _ in range(18):
            vx, vy = actT(vx, vy)
        assert (vx, vy) == ((-x) % p, (-y) % p), f"T^18 != -I at ({x},{y})"

# --- Exact order: T^d != I for all proper divisors of 36 ---
for d in [1, 2, 3, 4, 6, 9, 12, 18]:
    found_ne = False
    for x in range(p):
        for y in range(p):
            vx, vy = x, y
            for _ in range(d):
                vx, vy = actT(vx, vy)
            if (vx, vy) != (x, y):
                found_ne = True
                break
        if found_ne:
            break
    assert found_ne, f"T^{d} = I on all vectors"

# --- GF(37) framework ---
assert orbit_of(26) == "IC"       # 20^12, also 137 mod 37
assert orbit_of(10) == "IC"       # 13^12
assert orbit_of(20) == "DARK_A"   # eigenvalue 1
assert orbit_of(13) == "CAS_EXT"  # eigenvalue 2
assert orbit_of(35) == "NQR17"    # matrix entry
assert orbit_of(22) == "NQR17"    # matrix entry
assert orbit_of(19) == "CAS_EXT"  # 2^{-1}
assert orbit_of(31) == "C9"       # quartic generator
assert orbit_of(6) == "TESLA"     # quartic generator

# --- Certification register ---
# All items marked PROVEN in the paste: verified numerically
# Lean kernel acceptance: OPEN (pending build)
# Repository integration: this file

print("All Harvest37 verified assertions passed.")
