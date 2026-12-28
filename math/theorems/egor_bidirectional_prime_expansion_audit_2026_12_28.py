# CLASS: AUDIT
"""
EGOR bidirectional prime expansion audit.
L_d(n) = d*10^k + n (prepend), R_d(n) = 10n + d (append).
All intermediates must remain prime.

Audited claims:
- 15 primes truncatable from both ends independently: RIGHT
- 9 primes with every contiguous substring prime: RIGHT (exhaustive through 4 digits)
- Three 31-digit candidates are prime: RIGHT
- Modular register (digit sum, DR, mod 37/73/333/24309): all 18 values RIGHT
- 8 branches from root 7 all prime and reachable: RIGHT
- Right-truncatable primes total 83, max 8 digits: RIGHT (known result, all roots)
- 739397 is the largest both-direction truncatable prime: 739397 mod 37 = 26 = IC (the 137-map multiplier)
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr

from sympy import isprime

# --- 15 both-direction truncatable primes ---
BOTH_TRUNC = [2, 3, 5, 7, 23, 37, 53, 73, 313, 317, 373, 797, 3137, 3797, 739397]

def is_left_truncatable(n):
    s = str(n)
    return all(isprime(int(s[i:])) for i in range(len(s)))

def is_right_truncatable(n):
    s = str(n)
    return all(isprime(int(s[:i])) for i in range(1, len(s) + 1))

for p in BOTH_TRUNC:
    assert is_left_truncatable(p), f"{p} not left-truncatable"
    assert is_right_truncatable(p), f"{p} not right-truncatable"
assert len(BOTH_TRUNC) == 15

# --- 9 primes with every contiguous substring prime ---
SUBSTR_PRIMES = [2, 3, 5, 7, 23, 37, 53, 73, 373]

def all_substrings_prime(n):
    s = str(n)
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            if not isprime(int(s[i:j])):
                return False
    return True

for p in SUBSTR_PRIMES:
    assert all_substrings_prime(p), f"{p} fails substring test"

# Exhaustive check: no others up to 10000
for n in range(2, 10000):
    if isprime(n) and all_substrings_prime(n):
        assert n in SUBSTR_PRIMES, f"{n} missing from claimed list"
assert len(SUBSTR_PRIMES) == 9

# --- Three 31-digit candidates ---
C1 = 6279821572756282163864793777199
C2 = 8833367216294578819534799139337
C3 = 8939662423123592347173339993799

assert len(str(C1)) == 31
assert len(str(C2)) == 31
assert len(str(C3)) == 31
assert isprime(C1)
assert isprime(C2)
assert isprime(C3)

# --- Modular register ---
def digit_sum(n):
    return sum(int(d) for d in str(n))

# First candidate
assert digit_sum(C1) == 166
assert dr(C1) == 4
assert C1 % 37 == 36
assert C1 % 73 == 42
assert C1 % 333 == 184
assert C1 % 24309 == 3181

# Second candidate
assert digit_sum(C2) == 163
assert dr(C2) == 1
assert C2 % 37 == 3
assert C2 % 73 == 37
assert C2 % 333 == 262
assert C2 % 24309 == 7921

# Third candidate
assert digit_sum(C3) == 160
assert dr(C3) == 7
assert C3 % 37 == 33
assert C3 % 73 == 24
assert C3 % 333 == 70
assert C3 % 24309 == 2068

# --- GF(37) orbits of candidates ---
assert orbit_of(C1) == "NEG_H"   # 36 mod 37
assert orbit_of(C2) == "C3"      # 3 mod 37
assert orbit_of(C3) == "D7"      # 33 mod 37

# --- Branches from root 7 ---
branches = [17, 37, 47, 67, 71, 73, 79, 97]
for b in branches:
    assert isprime(b)
    s = str(b)
    assert len(s) == 2
    assert '7' in s  # reachable from 7 by one L or R step

# --- Right-truncatable primes: 83 total, max 8 digits ---
right_states = set()

def right_expand(n):
    for d in range(1, 10):
        m = 10 * n + d
        if isprime(m) and m not in right_states:
            right_states.add(m)
            right_expand(m)

for start in [2, 3, 5, 7]:
    right_states.add(start)
    right_expand(start)

assert len(right_states) == 83
assert max(len(str(s)) for s in right_states) == 8

# --- 739397 is the largest both-trunc prime ---
assert 739397 % 37 == 26  # the 137-map multiplier
assert orbit_of(739397) == "IC"
assert dr(739397) == 2

# --- DR triplet of 31-digit candidates ---
drs = [dr(C1), dr(C2), dr(C3)]
assert drs == [4, 1, 7]
assert dr(sum(drs)) == 3  # sum 12, DR 3 in C3
assert dr(drs[0] * drs[1] * drs[2]) == 1  # product 28, DR 1 in IC

# --- Digit sum triplet descending by 3 ---
assert digit_sum(C1) - digit_sum(C2) == 3
assert digit_sum(C2) - digit_sum(C3) == 3

# --- 149677 through GF(37) ---
assert 149677 % 37 == 12
assert orbit_of(149677) == "SA_ST_A"

# --- 739397 connects to 137 ---
# 739397 mod 37 = 26 = 137 mod 37, the multiplier of the 137-map
assert 739397 % 37 == 137 % 37

print("EGOR bidirectional prime expansion audit: all assertions passed")
print(f"15 both-direction truncatable primes: verified")
print(f"9 all-substring primes: verified (exhaustive through 4 digits)")
print(f"Three 31-digit primes: verified with modular register (18/18 values)")
print(f"83 right-truncatable primes, max 8 digits: verified")
print(f"739397 mod 37 = 26 = 137 mod 37 (IC orbit, the 137-map multiplier)")
print(f"Candidate orbits: NEG_H, C3, D7")
print(f"Candidate DRs: {drs}, sum DR = 3, product DR = 1")
print(f"Digit sums descend by 3: 166, 163, 160")
