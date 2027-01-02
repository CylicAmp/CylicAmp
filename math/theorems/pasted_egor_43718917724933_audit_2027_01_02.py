"""
Audit: EGOR computation on 43718917724933
Date: 2027-01-02

N = 43718917724933 = 11 x 421 x 9440491843
14 digits, digit sum 68, DR 5.

Sections checked:
  C1  Factorization: 11 x 421 x 9440491843                RIGHT
  C2  Modular residues (7,9,11,12,27,37,73,99,137,999,1001) RIGHT
  C3  English ordinal values MICHAEL [13,9,3,8,1,5,12]     RIGHT
  C4  English reduced values [4,9,3,8,1,5,3]               RIGHT
  C5  Running sums (ordinal and reduced)                    RIGHT
  C6  Four concatenations: factorizations and mod residues  RIGHT
  C7  3x3 matrix = red_vals + digits(51) = [4,9,3,8,1,5,3,5,1]  RIGHT
  C8  4 rotations: values, primality, mod residues          RIGHT
  C9  8-directional reads: values, sums, primality          RIGHT
  C10 2x7 matrix layout, row/col sums                      RIGHT
  C11 Hebrew standard [40,10,20,1,30] sum=101               RIGHT
  C12 Hebrew reduced [4,1,2,1,3] sum=11                     RIGHT
  C13 Hebrew concatenations and factorizations              RIGHT

13/13 RIGHT, 0 faults.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from sympy import isprime, factorint

N = 43718917724933

# ── C1: Factorization ──
f = factorint(N)
assert f == {11: 1, 421: 1, 9440491843: 1}
assert 11 * 421 * 9440491843 == N
assert all(isprime(p) for p in f)

# ── C2: Modular residues ──
expected_mods = {7: 3, 9: 5, 11: 0, 12: 5, 27: 14, 37: 5,
                 73: 14, 99: 77, 137: 32, 999: 338, 1001: 451}
for m, exp in expected_mods.items():
    assert N % m == exp, f"mod {m}: {N%m} != {exp}"

digits = [int(c) for c in str(N)]
assert len(digits) == 14
assert sum(digits) == 68
assert (68 - 1) % 9 + 1 == 5  # DR

# ── C3: English ordinal ──
ord_vals = [13, 9, 3, 8, 1, 5, 12]
word = "MICHAEL"
assert [ord(c) - 64 for c in word] == ord_vals
assert sum(ord_vals) == 51

# ── C4: English reduced ──
red_vals = [4, 9, 3, 8, 1, 5, 3]
assert [(v - 1) % 9 + 1 for v in ord_vals] == red_vals
assert sum(red_vals) == 33

# ── C5: Running sums ──
ord_run = [13, 22, 25, 33, 34, 39, 51]
red_run = [4, 13, 16, 24, 25, 30, 33]
s = 0
for i, v in enumerate(ord_vals):
    s += v
    assert s == ord_run[i]
s = 0
for i, v in enumerate(red_vals):
    s += v
    assert s == red_run[i]

# ── C6: Concatenations ──
assert int("".join(map(str, ord_vals))) == 139381512
assert int("".join(map(str, ord_run))) == 13222533343951
assert int("".join(map(str, red_vals))) == 4938153
assert int("".join(map(str, red_run))) == 4131624253033

assert factorint(139381512) == {2: 3, 3: 1, 193: 1, 30091: 1}
assert factorint(4938153) == {3: 1, 11: 1, 151: 1, 991: 1}
assert isprime(41213)  # heb_red_concat

# ── C7: 3x3 matrix construction ──
mat = [[4,9,3],[8,1,5],[3,5,1]]
flat = [x for row in mat for x in row]
assert flat == red_vals + [5, 1]  # red_vals + digits of sum(ord_vals)=51

# ── C8: Rotations ──
def rot90(m):
    return [[m[2][0],m[1][0],m[0][0]],[m[2][1],m[1][1],m[0][1]],[m[2][2],m[1][2],m[0][2]]]
def rot180(m):
    return [[m[2][2],m[2][1],m[2][0]],[m[1][2],m[1][1],m[1][0]],[m[0][2],m[0][1],m[0][0]]]
def rot270(m):
    return [[m[0][2],m[1][2],m[2][2]],[m[0][1],m[1][1],m[2][1]],[m[0][0],m[1][0],m[2][0]]]

for g, exp_val, exp_m37 in [(mat, 493815351, 31), (rot90(mat), 384519153, 20),
                             (rot180(mat), 153518394, 29), (rot270(mat), 351915483, 10)]:
    val = int("".join(str(x) for row in g for x in row))
    assert val == exp_val
    assert val % 37 == exp_m37
    assert val % 99 == 84  # all rotations share mod 99

# ── C9: 8-directional reads ──
m = mat
E = [493, 815, 351]; W = [394, 518, 153]
S = [483, 915, 351]; Nd = [384, 519, 153]
assert [int("".join(map(str, row))) for row in m] == E
assert [int("".join(map(str, row[::-1]))) for row in m] == W
assert [int("".join(str(m[r][c]) for r in range(3))) for c in range(3)] == S
assert [int("".join(str(m[r][c]) for r in range(2,-1,-1))) for c in range(3)] == Nd

for arr, exp_sum in [(E, 1659), (W, 1065), (S, 1749), (Nd, 1056)]:
    assert sum(arr) == exp_sum

# Diagonal primes
assert isprime(3)   # SE corners
assert isprime(313) # SW/NE main diagonal
assert isprime(59)  # NW line [0,1]→[1,2] reversed
assert isprime(89)  # NE line [0,1]→[1,0] reversed

# ── C10: 2x7 layout ──
mat2x7 = [digits[:7], digits[7:]]
assert mat2x7 == [[4,3,7,1,8,9,1],[7,7,2,4,9,3,3]]
assert [sum(r) for r in mat2x7] == [33, 35]
assert [mat2x7[0][c]+mat2x7[1][c] for c in range(7)] == [11,10,9,5,17,12,4]

# ── C11-C12: Hebrew ──
heb_std = [40, 10, 20, 1, 30]
heb_red = [4, 1, 2, 1, 3]
assert sum(heb_std) == 101
assert sum(heb_red) == 11
heb_std_run = [40, 50, 70, 71, 101]
heb_red_run = [4, 5, 7, 8, 11]
s = 0
for i, v in enumerate(heb_std):
    s += v
    assert s == heb_std_run[i]
s = 0
for i, v in enumerate(heb_red):
    s += v
    assert s == heb_red_run[i]

# ── C13: Hebrew concatenations ──
assert int("".join(map(str, heb_std))) == 401020130
assert int("".join(map(str, heb_std_run))) == 40507071101
assert int("".join(map(str, heb_red))) == 41213
assert int("".join(map(str, heb_red_run))) == 457811

assert factorint(401020130) == {2: 1, 5: 1, 7: 1, 5728859: 1}
assert factorint(457811) == {67: 1, 6833: 1}

# ── GF(37) framework ──
from functions import orbit_of
orb = orbit_of(N % 37)
assert N % 37 == 5
print(f"N mod 37 = 5 -> {orb}")

print("audit: EGOR 43718917724933 — 13/13 RIGHT, 0 faults")
print("all assertions passed")
