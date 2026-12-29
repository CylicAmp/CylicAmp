#!/usr/bin/env python3
"""Audit: EGOR — Exact Nonzero Orbit Period for T=[[35,22],[22,35]] over F37.

Source: owner paste, 2026-12-29.

Main result: every nonzero vector in F37^2 has exact minimal period 36 under T.
  T^k w = w iff 36 | k, for all w != 0.

Corollaries:
  - Fixed-point spectrum: |Fix(T^k)| = 1369 if 36|k, else 1.
  - Burnside orbit count: |F37^2 / <T>| = (1369 + 35) / 36 = 39.
  - Cycle type of T: 1^1 * 36^38.
  - Subgroup orbit formula: N_orbits(T^d) = 1 + 38 * gcd(36, d).
  - Cycle-index polynomial: 9 terms, coefficients sum to 36.
"""
import sys
sys.path.insert(0, ".")
from functions import orbit_of
from math import gcd

p = 37

def actT(x, y):
    return (35 * x + 22 * y) % p, (22 * x + 35 * y) % p

# --- RRE-011: nonzero eigenbasis ---
# v != 0 implies (v.1+v.2 != 0) or (v.1-v.2 != 0)
for x in range(p):
    for y in range(p):
        if (x, y) != (0, 0):
            u = (x + y) % p
            v = (x - y) % p
            assert u != 0 or v != 0

# --- RRE-012: scalar return divisibility ---
# 20^r = 1 mod 37 iff r = 0 (for r in 0..35), same for 13
for r in range(36):
    assert (pow(20, r, p) == 1) == (r == 0)
    assert (pow(13, r, p) == 1) == (r == 0)

# General: 20^k = 1 iff 36|k
for k in range(200):
    assert (pow(20, k, p) == 1) == (k % 36 == 0)
    assert (pow(13, k, p) == 1) == (k % 36 == 0)

# --- RRE-013: exact period of every nonzero vector ---
# Exhaustive: every nonzero vector first returns at k=36, not before
for x in range(p):
    for y in range(p):
        if (x, y) == (0, 0):
            continue
        vx, vy = x, y
        for k in range(1, 37):
            vx, vy = actT(vx, vy)
            if k < 36:
                assert (vx, vy) != (x, y), f"v=({x},{y}) early return at k={k}"
            else:
                assert (vx, vy) == (x, y), f"v=({x},{y}) no return at k=36"

# --- RRE-014: fixed-point spectrum ---
for k in range(37):
    fix_count = 0
    for x in range(p):
        for y in range(p):
            vx, vy = x, y
            for _ in range(k):
                vx, vy = actT(vx, vy)
            if (vx, vy) == (x, y):
                fix_count += 1
    if k == 0 or k == 36:
        assert fix_count == 1369
    else:
        assert fix_count == 1

# --- RRE-015: subgroup orbit multiplication ---
divisors_36 = [1, 2, 3, 4, 6, 9, 12, 18, 36]
paste_counts = {1: 39, 2: 77, 3: 115, 4: 153, 6: 229, 9: 343, 12: 457, 18: 685, 36: 1369}

for d in divisors_36:
    nonzero_period = 36 // gcd(36, d)
    nonzero_cycles = 1368 // nonzero_period
    total_orbits = nonzero_cycles + 1
    assert total_orbits == paste_counts[d]

# General formula: N_orbits(T^d) = 1 + 38 * gcd(36, d)
for d in range(1, 37):
    g = gcd(36, d)
    assert 1 + 38 * g == 1 + 1368 // (36 // g)

# --- RRE-016: Burnside orbit count ---
burnside_sum = 1369 + 35 * 1  # T^0 fixes all, T^1..T^35 fix only origin
assert burnside_sum == 1404
assert 1404 // 36 == 39
assert 1404 % 36 == 0

# Cross-check
assert (1369 - 1) // 36 + 1 == 39

# --- RRE-017: cycle-index polynomial ---
# Cycle type of T: 1^1 * 36^38
assert 1 + 36 * 38 == 1369

# For T^d with g = gcd(36, d): cycle type 1^1 * (36/g)^(38g)
for d in divisors_36:
    g = gcd(36, d)
    cycle_len = 36 // g
    num_cycles = 38 * g
    assert 1 + cycle_len * num_cycles == 1369

# Euler totient coefficients
def euler_phi(n):
    result = n
    temp = n
    pp = 2
    while pp * pp <= temp:
        if temp % pp == 0:
            while temp % pp == 0:
                temp //= pp
            result -= result // pp
        pp += 1
    if temp > 1:
        result -= result // temp
    return result

phi_coeffs = [euler_phi(m) for m in divisors_36]
assert phi_coeffs == [1, 1, 2, 2, 2, 6, 4, 6, 12]
assert sum(phi_coeffs) == 36

# Each term: phi(m) * a_1 * a_m^(1368/m)
for m in divisors_36:
    assert 1368 % m == 0

# --- GF(37) framework on key numbers ---
assert orbit_of(39 % 37) == "DARK_A"  # 39 mod 37 = 2
assert orbit_of(38 % 37) == "IC"      # 38 mod 37 = 1
assert orbit_of(1404 % 37) == "NQR17"  # 1404 mod 37 = 35
assert 1404 % 37 == 35
assert orbit_of(35) == "NQR17"

# Correction: let me recompute
assert 1404 % 37 == 1404 - 37 * (1404 // 37)
val = 1404 % 37
assert val == 35  # 37*37=1369, 1404-1369=35

print("All exact-nonzero-orbit-period assertions passed.")
