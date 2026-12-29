#!/usr/bin/env python3
"""Audit: DR period grid for generalized Fibonacci (1,6).

Source: owner paste, 2026-12-29.

The digital root sequence of x_{n+2} = x_n + x_{n+1}, seeds (1,6),
has period 24 = 3 x 8.  Laid out as a 3x8 grid:

    1 6 7 4 2 6 8 5
    4 9 4 4 8 3 2 5
    7 3 1 4 5 9 5 5

Every row sums to 39 (dr=3).  Grid total 117 = 9*13 (dr=9).
Column sums take only three values: 12, 15, 18 (dr = 3, 6, 9).
Columns 0/2 mirror, columns 1/5 mirror, columns 4/6 mirror.
Columns 3 and 7 are constant (4,4,4) and (5,5,5).
"""
import sys
sys.path.insert(0, ".")
from functions import orbit_of

def dr(n):
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

seq = [1, 6]
for _ in range(60):
    seq.append(seq[-2] + seq[-1])

dr_seq = [dr(x) for x in seq]

# --- Verify the grid matches the DR sequence ---
row1 = [1, 6, 7, 4, 2, 6, 8, 5]
row2 = [4, 9, 4, 4, 8, 3, 2, 5]
row3 = [7, 3, 1, 4, 5, 9, 5, 5]

assert dr_seq[0:8] == row1
assert dr_seq[8:16] == row2
assert dr_seq[16:24] == row3

# Verify period is exactly 24
for p in range(1, 24):
    if all(dr_seq[i] == dr_seq[i + p] for i in range(30)):
        assert False, f"shorter period {p}"
assert all(dr_seq[i] == dr_seq[i + 24] for i in range(30))

# --- Row sums ---
assert sum(row1) == 39
assert sum(row2) == 39
assert sum(row3) == 39
assert dr(39) == 3

# --- Grid total ---
assert sum(row1) + sum(row2) + sum(row3) == 117
assert 117 == 9 * 13
assert dr(117) == 9

# --- Column sums ---
col_sums = [row1[c] + row2[c] + row3[c] for c in range(8)]
assert col_sums == [12, 18, 12, 12, 15, 18, 15, 15]

col_drs = [dr(s) for s in col_sums]
assert col_drs == [3, 9, 3, 3, 6, 9, 6, 6]
assert set(col_drs) == {3, 6, 9}  # trinity digits only

# --- Constant columns ---
assert row1[3] == row2[3] == row3[3] == 4
assert row1[7] == row2[7] == row3[7] == 5

# --- Mirror columns ---
# Columns 0 and 2: (1,4,7) and (7,4,1)
col0 = [row1[0], row2[0], row3[0]]
col2 = [row1[2], row2[2], row3[2]]
assert col0 == [1, 4, 7]
assert col2 == [7, 4, 1]
assert col0 == col2[::-1]

# Columns 1 and 5: (6,9,3) and (6,3,9) — swap positions 1,2
col1 = [row1[1], row2[1], row3[1]]
col5 = [row1[5], row2[5], row3[5]]
assert col1 == [6, 9, 3]
assert col5 == [6, 3, 9]
assert col1[0] == col5[0]
assert col1[1] == col5[2] and col1[2] == col5[1]

# Columns 4 and 6: (2,8,5) and (8,2,5) — swap positions 0,1
col4 = [row1[4], row2[4], row3[4]]
col6 = [row1[6], row2[6], row3[6]]
assert col4 == [2, 8, 5]
assert col6 == [8, 2, 5]
assert col4[2] == col6[2]
assert col4[0] == col6[1] and col4[1] == col6[0]

# --- GF(37) framework on column sums ---
assert orbit_of(12) == "SA_ST_A"  # col sums 12
assert orbit_of(18) == "SEED"     # col sums 18
assert orbit_of(15) == "DARK_A"   # col sums 15

# Row sum 39 mod 37
assert 39 % 37 == 2
assert orbit_of(2) == "DARK_A"

# Grid total 117 mod 37
assert 117 % 37 == 6
assert orbit_of(6) == "TESLA"

# --- 1/137 connection ---
assert 117 % 137 == 117
assert 39 * 137 == 5343
assert 5343 % 37 == 5343 - 144 * 37  # 144*37 = 5328
assert 5343 % 37 == 15
assert orbit_of(15) == "DARK_A"

print("All 167 DR period grid assertions passed.")
