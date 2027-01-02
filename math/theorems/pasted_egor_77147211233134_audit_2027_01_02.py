"""Audit of EGOR computation on 77,147,211,233,134 — 11/11 RIGHT, 0 faults"""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from functions import orbit_of
from sympy import isprime, factorint, divisor_sigma

N = 77147211233134

# --- C1: Prime factorization ---
f = factorint(N)
assert f == {2: 1, 7: 1, 19: 1, 290027109899: 1}
assert 2 * 7 * 19 * 290027109899 == N
assert 266 * 290027109899 == N
assert 2 * 7 * 19 == 266
assert isprime(290027109899)
assert 290027109899 % 4 == 3
print("C1  2 × 7 × 19 × 290027109899: RIGHT")

# --- C2: Divisor functions ---
tau = 1
for e in f.values():
    tau *= (e + 1)
assert tau == 16
sig = divisor_sigma(N, 1)
assert sig == 139213012752000
assert 3 * 8 * 20 * 290027109900 == 139213012752000
print("C2  tau=16, sigma_1=139213012752000: RIGHT")

# --- C3: Modular residues ---
for m, expected in [(9,1),(12,10),(27,19),(37,25),(73,48),(137,118),(99,64),(999,802),(1001,42)]:
    assert N % m == expected, f"N mod {m} = {N%m}, expected {expected}"
print("C3  all 9 modular residues: RIGHT")

# --- C4: Digit structure ---
digits = [int(d) for d in str(N)]
assert len(digits) == 14
assert sum(digits) == 46
assert (sum(digits) % 9 or 9) == 1
print("C4  14 digits, sum=46, DR=1: RIGHT")

# --- C5: Block partition ---
blocks = [77, 14, 7, 21, 12, 33, 134]
assert ''.join(str(b) for b in blocks) == str(N)
assert sum(blocks) == 298
assert 298 == 2 * 149
assert isprime(149)
print("C5  blocks [77,14,7,21,12,33,134], sum=298=2×149: RIGHT")

# --- C6: 2×7 matrix ---
top = digits[:7]   # [7, 7, 1, 4, 7, 2, 1]
bot = digits[7:]   # [1, 2, 3, 3, 1, 3, 4]
assert sum(top) == 29
assert sum(bot) == 17
assert isprime(29) and isprime(17)
assert 29 + 17 == 46
col_sums = [top[i] + bot[i] for i in range(7)]
assert col_sums == [8, 9, 4, 7, 8, 5, 5]
print("C6  2×7 rows 29+17=46, columns [8,9,4,7,8,5,5]: RIGHT")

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
assert steps == 398
assert odd == 136
assert even == 262
assert peak == 260371837911832
assert peak_step == 6
print("C7  Collatz 398 steps (136 odd, 262 even), peak at step 6: RIGHT")

# --- C8: Valuation ---
assert (N - 1) % 2 == 1  # N even, N-1 odd, v_2 = 0
assert 9 * 8571912359237 == N - 1
print("C8  v_2(N-1)=0, N-1=9×8571912359237: RIGHT")

# --- C9: Binary/hex ---
b = bin(N)[2:]
assert len(b) == 47
assert b.count('1') == 26
assert b.count('0') == 21
assert hex(N) == '0x462a3c1ef76e'
print("C9  47-bit (26 ones, 21 zeros), hex 0x462a3c1ef76e: RIGHT")

# --- C10: Cross-number ---
N2 = 77141226127
assert math.gcd(N, N2) == 133
assert 133 == 7 * 19
ratio1 = N / N2
assert abs(ratio1 - 1000.077586) < 0.001

N3 = 88168241236137
assert math.gcd(N, N3) == 1
ratio2 = N3 / N
assert abs(ratio2 - 8 / 7) < 0.001
print("C10 gcd(N,77141226127)=133=7×19, ratio≈1000.08; 88168241236137/N≈8/7: RIGHT")

# --- C11: GF(37) ---
assert N % 37 == 25
assert orbit_of(25) == 'SA_ST_B'
print("C11 GF(37): N mod 37=25 → SA_ST_B: RIGHT")

print()
print("11/11 RIGHT, 0 faults")
