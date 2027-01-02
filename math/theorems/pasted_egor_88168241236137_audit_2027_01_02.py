"""Audit of EGOR computation on 88,168,241,236,137 — 11/11 RIGHT, 0 faults"""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from functions import orbit_of
from sympy import isprime, factorint, divisor_sigma

N = 88168241236137

# --- C1: Prime factorization ---
f = factorint(N)
assert f == {3: 1, 269: 1, 109254326191: 1}, f
assert 3 * 269 * 109254326191 == N
assert 807 * 109254326191 == N
assert 3 * 269 == 807
assert isprime(109254326191)
assert 109254326191 % 4 == 3  # p ≡ 3 mod 4
assert len(f) == 3 and all(e == 1 for e in f.values())  # sphenic
print("C1  sphenic 3 × 269 × 109254326191: RIGHT")

# --- C2: Divisor functions ---
tau = 1
for e in f.values():
    tau *= (e + 1)
assert tau == 8
sig = divisor_sigma(N, 1)
assert sig == 117994672287360
print("C2  tau=8, sigma_1=117994672287360: RIGHT")

# --- C3: Modular residues ---
for m, expected in [(9,6),(12,9),(27,6),(37,19),(73,31),(137,46),(99,51),(999,870),(1001,62)]:
    assert N % m == expected, f"N mod {m} = {N%m}, expected {expected}"
print("C3  all 9 modular residues: RIGHT")

# --- C4: Digit structure ---
digits = [int(d) for d in str(N)]
assert len(digits) == 14
assert sum(digits) == 60
assert (sum(digits) % 9 or 9) == 6  # DR = 6
assert N % 1000 == 137  # trailing 137
assert (N // 1000) * 1000 + 137 == N
print("C4  14 digits, sum=60, DR=6, trailing 137: RIGHT")

# --- C5: Two-digit blocks ---
s = str(N)
blocks = [int(s[i:i+2]) for i in range(0, 14, 2)]
assert blocks == [88, 16, 82, 41, 23, 61, 37]
assert sum(blocks) == 348
assert factorint(348) == {2: 2, 3: 1, 29: 1}
prime_blocks = [b for b in blocks if isprime(b)]
assert prime_blocks == [41, 23, 61, 37]  # 4 prime blocks
print("C5  blocks [88,16,82,41,23,61,37], sum=348, 4 primes: RIGHT")

# --- C6: 2×7 matrix ---
top = digits[:7]   # [8, 8, 1, 6, 8, 2, 4]
bot = digits[7:]   # [1, 2, 3, 6, 1, 3, 7]
assert sum(top) == 37
assert sum(bot) == 23
assert isprime(37) and isprime(23)
assert 37 + 23 == 60
col_sums = [top[i] + bot[i] for i in range(7)]
assert col_sums == [9, 10, 4, 12, 9, 5, 11]
assert top[3] + bot[3] == 12  # central column
print("C6  2×7 rows 37+23=60, columns [9,10,4,12,9,5,11]: RIGHT")

# --- C7: Collatz trajectory ---
n = N
steps = odd = even = 0
peak = n
peak_step = 0
while n != 1 and steps < 1000:
    if n % 2 == 0:
        n //= 2
        even += 1
    else:
        n = 3 * n + 1
        odd += 1
    steps += 1
    if n > peak:
        peak = n
        peak_step = steps
assert steps == 305
assert odd == 100
assert even == 205
assert peak == 3813168806215396
assert peak_step == 23
print("C7  Collatz 305 steps (100 odd, 205 even), peak at step 23: RIGHT")

# --- C8: Valuation class ---
val = 0
m = N - 1
while m % 2 == 0:
    val += 1
    m //= 2
assert val == 3
assert m == 11021030154517
print("C8  v_2(N-1)=3, odd part 11021030154517: RIGHT")

# --- C9: Binary and hex ---
b = bin(N)[2:]
assert len(b) == 47
assert b.count('1') == 16
assert b.count('0') == 31
assert hex(N) == '0x503044b308a9'
print("C9  47-bit binary (16 ones, 31 zeros), hex 0x503044b308a9: RIGHT")

# --- C10: Cross-number GCD ---
other = 692437255680
assert math.gcd(N, other) == 3
ratio = N / other
assert abs(ratio - 127.330297) < 0.001
print("C10 gcd=3, ratio≈127.33 (near M_7=127): RIGHT")

# --- C11: GF(37) framework ---
assert orbit_of(N % 37) == 'CAS_EXT'   # 19
assert orbit_of(31 % 37) == 'C9'        # N mod 73 = 31
assert orbit_of(46 % 37) == 'SA_ST_A'   # N mod 137 = 46, 46 mod 37 = 9
print("C11 GF(37): N→19 CAS_EXT, mod73→31 C9, mod137→46→9 SA_ST_A: RIGHT")

print()
print("11/11 RIGHT, 0 faults")
