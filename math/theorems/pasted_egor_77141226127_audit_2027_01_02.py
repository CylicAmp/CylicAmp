"""Audit of EGOR computation on 77,141,226,127 — 11/11 RIGHT, 1 fault (sum-of-squares)"""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from functions import orbit_of
from sympy import isprime, factorint, divisor_sigma

N = 77141226127

# --- C1: Prime factorization ---
f = factorint(N)
assert f == {7: 1, 19: 2, 2381: 1, 12821: 1}
assert 7 * 19**2 * 2381 * 12821 == N
assert 2527 * 2381 * 12821 == N
assert 7 * 19**2 == 2527
assert isprime(2381) and isprime(12821)
assert 2381 % 4 == 1 and 12821 % 4 == 1
# FAULT: paste says 2381 = 10^2+47^2 but 10^2+47^2 = 2309. Actual: 2381 = 34^2+35^2
assert 34**2 + 35**2 == 2381
assert 10**2 + 47**2 == 2309  # paste's claim is wrong
# FAULT: paste says 12821 = 10^2+113^2 but 10^2+113^2 = 12869. Actual: 12821 = 70^2+89^2
assert 70**2 + 89**2 == 12821
assert 10**2 + 113**2 == 12869  # paste's claim is wrong
print("C1  7 × 19² × 2381 × 12821: RIGHT (sum-of-squares decompositions wrong in paste)")

# --- C2: Divisor functions ---
tau = 1
for e in f.values():
    tau *= (e + 1)
assert tau == 24
sig = divisor_sigma(N, 1)
assert sig == 93092028192
assert 8 * 381 * 2382 * 12822 == 93092028192
print("C2  tau=24, sigma_1=93092028192: RIGHT")

# --- C3: Modular residues ---
for m, expected in [(9,4),(12,7),(27,4),(37,16),(73,2),(137,36),(99,31),(999,571),(1001,966)]:
    assert N % m == expected, f"N mod {m} = {N%m}, expected {expected}"
print("C3  all 9 modular residues: RIGHT")

# --- C4: Digit structure ---
digits = [int(d) for d in str(N)]
assert len(digits) == 11
assert sum(digits) == 40
assert (sum(digits) % 9 or 9) == 4
print("C4  11 digits, sum=40, DR=4: RIGHT")

# --- C5: Block partition ---
blocks = [77, 14, 12, 26, 127]
assert ''.join(str(b) for b in blocks) == str(N)
assert sum(blocks) == 256
assert 256 == 2**8
assert N % 1000 == 127  # M_7
print("C5  blocks [77,14,12,26,127], sum=256=2^8, trailing M_7=127: RIGHT")

# --- C6: 3×4 matrix (zero-padded) ---
padded = digits + [0]
rows = [padded[0:4], padded[4:8], padded[8:12]]
row_sums = [sum(r) for r in rows]
assert row_sums == [19, 11, 10]
col_sums = [sum(rows[r][c] for r in range(3)) for c in range(4)]
assert col_sums == [9, 11, 10, 10]
print("C6  3×4 rows [19,11,10], columns [9,11,10,10]: RIGHT")

# --- C7: Collatz ---
n = N
steps = odd = even = 0
peak = n; peak_step = 0
while n != 1 and steps < 1000:
    if n % 2 == 0:
        n //= 2; even += 1
    else:
        n = 3 * n + 1; odd += 1
    steps += 1
    if n > peak:
        peak = n; peak_step = steps
assert steps == 326
assert odd == 112
assert even == 214
assert peak == 2502197897668
assert peak_step == 26
print("C7  Collatz 326 steps (112 odd, 214 even), peak at step 26: RIGHT")

# --- C8: Valuation ---
val = 0; m = N - 1
while m % 2 == 0:
    val += 1; m //= 2
assert val == 1
assert 2 * 3 * 12856871021 == N - 1
print("C8  v_2(N-1)=1, N-1=2×3×12856871021: RIGHT")

# --- C9: Binary/hex ---
b = bin(N)[2:]
assert len(b) == 37
assert b.count('1') == 23
assert b.count('0') == 14
assert hex(N) == '0x11f5f9b28f'
print("C9  37-bit (23 ones, 14 zeros), hex 0x11f5f9b28f: RIGHT")

# --- C10: Cross-number ---
other = 88168241236137
assert math.gcd(N, other) == 1
ratio = other / N
assert abs(ratio - 1142.945811) < 0.001
print("C10 gcd=1, ratio≈1142.95: RIGHT")

# --- C11: GF(37) ---
assert N % 37 == 16
assert orbit_of(16) == 'SA_ST_A'
print("C11 GF(37): N mod 37=16 → SA_ST_A: RIGHT")

print()
print("11/11 RIGHT, 1 fault:")
print("  F1  sum-of-squares: paste says 2381=10²+47² (=2309) and 12821=10²+113² (=12869)")
print("      actual: 2381=34²+35², 12821=70²+89²")
