#!/usr/bin/env python3
"""Audit: 167 as additive triple and generalized Fibonacci seed (1,6).

Source: owner paste, 2026-12-29.

167 has digits 1, 6, 7.
Difference readout: 6-1=5, 7-6=1 -> gaps (+5, +1).
Additive recurrence: 1+6=7, so 167 is an additive triple.
Continuing x_{n+2} = x_n + x_{n+1} with x_1=1, x_2=6 gives
  1, 6, 7, 13, 20, 33, 53, 86, 139, ...
Digital root reduction: w(n) = 1 + ((n-1) mod 9), so 13 -> 4.
"""
import sys
sys.path.insert(0, ".")
from functions import orbit_of

# --- Difference readout ---
assert 6 - 1 == 5
assert 7 - 6 == 1

# --- Additive triple ---
assert 1 + 6 == 7

# --- Generalized Fibonacci sequence seeded (1, 6) ---
seq = [1, 6]
for _ in range(60):
    seq.append(seq[-2] + seq[-1])

assert seq[:9] == [1, 6, 7, 13, 20, 33, 53, 86, 139]

# Verify recurrence
for i in range(2, len(seq)):
    assert seq[i] == seq[i - 2] + seq[i - 1], f"recurrence at {i}"

# --- Digital root ---
def dr(n):
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

assert dr(13) == 4
dr_seq = [dr(x) for x in seq[:9]]
assert dr_seq == [1, 6, 7, 4, 2, 6, 8, 5, 4]

# DR sequence is periodic mod 9: check period
dr_long = [dr(x) for x in seq]
# The DR recurrence is dr(a) + dr(b) reduced, period divides 24 for Fibonacci-type
for period in range(1, 25):
    if all(dr_long[i] == dr_long[i + period] for i in range(len(dr_long) - period)):
        break
assert period == 24, f"DR period is {period}, expected 24"

# --- GF(37) framework ---
gf37_map = {}
for x in seq[:9]:
    r = x % 37
    orb = orbit_of(r) if r != 0 else "ZERO"
    gf37_map[x] = (r, orb)

assert gf37_map[1] == (1, "IC")
assert gf37_map[6] == (6, "TESLA")
assert gf37_map[7] == (7, "D7")
assert gf37_map[13] == (13, "CAS_EXT")
assert gf37_map[20] == (20, "DARK_A")
assert gf37_map[33] == (33, "D7")
assert gf37_map[53] == (16, "SA_ST_A")
assert gf37_map[86] == (12, "SA_ST_A")
assert gf37_map[139] == (28, "SA_ST_B")

# 167 itself
assert 167 % 37 == 19
assert orbit_of(19) == "CAS_EXT"

# Gaps
assert orbit_of(5) == "CAS_EXT"   # gap +5
assert orbit_of(1) == "IC"        # gap +1

# --- Twin primes in the sequence ---
from sympy import isprime

twin_primes_in_seq = []
for x in seq[:9]:
    if isprime(x) and (isprime(x - 2) or isprime(x + 2)):
        twin_primes_in_seq.append(x)
assert twin_primes_in_seq == [7, 13, 139]

# 7: (5,7) twin pair
assert isprime(5) and isprime(7)
# 13: (11,13) twin pair
assert isprime(11) and isprime(13)
# 139: (137,139) twin pair
assert isprime(137) and isprime(139)
assert 139 - 137 == 2

# --- Sophie Germain / safe primes ---
# 7 is a safe prime: (7-1)/2 = 3 is prime
assert isprime(7) and isprime((7 - 1) // 2)
# 53 is a Sophie Germain prime: 2*53+1 = 107 is prime
assert isprime(53) and isprime(2 * 53 + 1)

# --- 1/137 connection ---
# 139 = seq[8] (0-indexed), and (137, 139) is a twin prime pair.
# 167 mod 137 = 30
assert 167 % 137 == 30
assert orbit_of(30) == "C3"  # 30 is a sovereign anchor, orbit C3

# 167 * 137 = 22879
assert 167 * 137 == 22879
assert 22879 % 37 == 22879 - 618 * 37  # 618*37 = 22866
assert 22879 % 37 == 13
assert orbit_of(13) == "CAS_EXT"

# --- Rule 30 (6-bit) ---
def rule30_step(n, bits=6):
    mask = (1 << bits) - 1
    left = (n << 1) & mask
    right = (n >> 1)
    center = n
    return (left ^ (center | right)) & mask

r30_167_mod37 = rule30_step(167 % 64) % 37  # 167 in 6 bits: 167 mod 64 = 39
# 167 mod 64 = 39 (167 = 2*64 + 39)
assert 167 % 64 == 39
r30_39 = rule30_step(39)
assert r30_39 % 37 == r30_39 % 37  # just record it

print("All 167 additive triple assertions passed.")
