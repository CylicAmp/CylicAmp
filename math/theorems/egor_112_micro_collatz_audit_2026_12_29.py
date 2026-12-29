#!/usr/bin/env python3
"""Audit: 112 counting arrangement and micro Collatz cycle.

Source: owner paste, 2026-12-29.

Triangular row construction:
  Row 1: '1'    -> digit sum 1
  Row 2: '21'   -> digit sum 3
  Row 3: '112'  -> digit sum 4

Two exact relationships from row sums (1, 3, 4):
  Additive: 1 + 3 = 4
  Micro Collatz: 1 -> 3(1)+1=4 -> 4/2=2 -> 2/2=1

The 112 arrangement is distinct from continuing raw alternation (which
would give 212, sum=5).  The choice of 112 is what makes 1+3=4 exact
and produces the Collatz cycle.
"""
import sys
sys.path.insert(0, ".")
from functions import orbit_of

# --- Row construction ---
# Positions in a triangular layout:
#   Row 1: position 1       -> digit 1
#   Row 2: positions 2,3    -> digits 2,1
#   Row 3: positions 4,5,6  -> digits 1,1,2
row1_digits = [1]
row2_digits = [2, 1]
row3_digits = [1, 1, 2]

row_sums = [sum(row1_digits), sum(row2_digits), sum(row3_digits)]
assert row_sums == [1, 3, 4]

# --- Additive relationship ---
assert row_sums[0] + row_sums[1] == row_sums[2]  # 1 + 3 = 4

# --- Micro Collatz cycle ---
# Starting from 1 (odd): 3*1+1 = 4
assert 3 * 1 + 1 == 4
# 4 (even): 4/2 = 2
assert 4 // 2 == 2
# 2 (even): 2/2 = 1
assert 2 // 2 == 1
# Full cycle: 1 -> 4 -> 2 -> 1

# --- Distinction from alternating continuation ---
# Raw alternation 1,2,1,2,1,2 would give row 3 = [2,1,2], sum = 5
alt_row3 = [2, 1, 2]
assert sum(alt_row3) == 5
# Owner's 112 gives sum 4, which is what makes the additive and Collatz work
assert sum(row3_digits) == 4
assert 4 != 5

# --- Position analysis ---
# First set: positions 1 and 2
# Second set: positions 3 and 4
# Position 4 opens row 3 (the triangular row boundary: row k has k entries,
# so row 3 starts at position 1+2+1 = 4)
assert 1 + 2 == 3  # positions in rows 1+2
# Row 3 starts at position 4

# --- Numbers as integers ---
# Row 1 as number: 1
# Row 2 as number: 21
# Row 3 as number: 112
assert 1 + 21 + 112 == 134

# Digital roots equal the row sums (single-digit or small sums)
def dr(n):
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

assert dr(1) == 1
assert dr(21) == 3
assert dr(112) == 4

# --- GF(37) framework ---
# Numbers as integers
assert 1 % 37 == 1
assert orbit_of(1) == "IC"

assert 21 % 37 == 21
assert orbit_of(21) == "SA_ST_B"

assert 112 % 37 == 1  # 112 = 3*37 + 1
assert orbit_of(1) == "IC"
# 1 and 112 land on the same residue mod 37

# Row sums
assert orbit_of(1) == "IC"
assert orbit_of(3) == "C3"
assert orbit_of(4) == "C3"
# Row sums 3 and 4 share orbit C3

# Collatz orbit values
assert orbit_of(1) == "IC"    # start/end
assert orbit_of(4) == "C3"    # 3x+1 step
assert orbit_of(2) == "DARK_A"  # first halving

# --- 137 connection ---
assert 137 - 112 == 25
assert orbit_of(25) == "SA_ST_B"  # 25 is a sovereign anchor
assert 112 % 137 == 112

# 134 (sum of row-numbers) and 137
assert 137 - 134 == 3
assert orbit_of(134 % 37) == orbit_of(23)
assert 134 % 37 == 23
assert orbit_of(23) == "TESLA"

print("All 112 micro Collatz assertions passed.")
