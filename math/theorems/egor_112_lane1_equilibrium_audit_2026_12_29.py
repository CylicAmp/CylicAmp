#!/usr/bin/env python3
"""Audit: 112 Lane 1 arithmetic and two-level equilibrium.

Source: owner paste, 2026-12-29.

Triangular row construction:
  Row 1: '1'    -> count 1, digit sum 1
  Row 2: '21'   -> count 2, digit sum 3
  Row 3: '112'  -> count 3, digit sum 4

Counts (1,2,3), digit sums (1,3,4).
Row-wise count+sum: (2, 5, 7).
Total count 6, total digit sum 8, grand total 6+8=14.

Two-level equilibrium:
  Rows 1+2: count 3, sum 4, total 7
  Row 3:    count 3, sum 4, total 7
  7 + 7 = 14

Zeta connection to gamma_1 = 14.134725... classified OPEN.
"""
import sys
sys.path.insert(0, ".")
from functions import orbit_of

# --- Row data ---
counts = [1, 2, 3]
digit_sums = [1, 3, 4]

# --- Row-wise count + sum ---
row_totals = [c + s for c, s in zip(counts, digit_sums)]
assert row_totals == [2, 5, 7]

# --- Grand totals ---
total_count = sum(counts)
total_digit_sum = sum(digit_sums)
assert total_count == 6
assert total_digit_sum == 8
assert total_count + total_digit_sum == 14

# --- Two-level equilibrium ---
# Rows 1+2 combined
r12_count = counts[0] + counts[1]
r12_sum = digit_sums[0] + digit_sums[1]
assert r12_count == 3
assert r12_sum == 4
assert r12_count + r12_sum == 7

# Row 3 independently
assert counts[2] == 3
assert digit_sums[2] == 4
assert counts[2] + digit_sums[2] == 7

# Both halves produce 7
assert 7 + 7 == 14

# Row-wise equivalence: 2 + 5 = 7
assert row_totals[0] + row_totals[1] == 7

# --- M = 4 path ---
M = digit_sums[2]  # = 4
assert M == 4
assert M + M == 8
assert 8 + total_count == 14  # 8 + 6 = 14

# --- Zeta connection: OPEN ---
# floor(gamma_1) = floor(14.134725...) = 14
# The construction produces 14 through pure counting.
# No independently defined map from this construction to zeta zeros
# has been established. Classification: OPEN.

# --- GF(37) framework ---
assert orbit_of(14) == "C9"      # grand total
assert orbit_of(6) == "TESLA"    # total count
assert orbit_of(8) == "TESLA"    # total digit sum
assert orbit_of(7) == "D7"       # equilibrium value
assert orbit_of(2) == "DARK_A"   # row 1 total
assert orbit_of(5) == "CAS_EXT"  # row 2 total

# 6 and 8 share orbit TESLA
assert orbit_of(6) == orbit_of(8) == "TESLA"

# --- Twin prime check ---
from sympy import isprime
# 7: part of (5,7) twin pair
assert isprime(5) and isprime(7)
# 5: part of (5,7) twin pair
assert isprime(5) and isprime(7)

# --- 1/137 connection ---
assert 14 * 137 == 1918
assert 1918 % 37 == 1918 - 51 * 37  # 51*37 = 1887
assert 1918 % 37 == 31
assert orbit_of(31) == "C9"  # same orbit as 14

print("All 112 Lane 1 equilibrium assertions passed.")
