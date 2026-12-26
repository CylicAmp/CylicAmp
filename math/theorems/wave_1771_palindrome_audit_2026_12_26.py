# CLASS: COMPUTATION
"""
Audit: owner's paste — wave structure 1-[1771]-[1771]-[1771]-[1771].
Source: pasted 2026-12-26.

THE MATHEMATICS:
  Block 1771 = 7 × 11 × 23, palindrome, dr = 7.  RIGHT.
  N = 11771177117711771 (17 digits, 9 ones, 8 sevens).  RIGHT.
  Digit sum 65, dr(N) = 2.  RIGHT.
  N ≡ 5 (mod 37), and ord_37(5) = 36 (primitive root).  RIGHT.
  Semiprime: N = 79845211 × 147424961.  RIGHT.

  ONE FAULT (does not change the orbit or the order result):
    The paste says 5 = 2^{-1} mod 37.  Wrong: 2^{-1} mod 37 = 19.
    5 = 2^23 mod 37.  The conclusion ord_37(5) = 36 is still right
    (5 is a primitive root), just the intermediate identity is off.

GF(37):
  1771 mod 37 = 32 ∈ D7 (dr 7 block lands in the D7 orbit)
  N mod 37 = 5 ∈ SA_ST_B (primitive root)
  Factor p = 79845211 mod 37 = 25 ∈ SEED (sovereign anchor)
  Factor q = 147424961 mod 37 = 15 ∈ DARK_A
  p × q mod 37 = 25 × 15 mod 37 = 375 mod 37 = 5 ✓
  p + q = 227270172 mod 37 = 3 ∈ C3 (sovereign target), dr = 3

FALSIFICATION: any assertion failing.
"""
import sys
from sympy import isprime, factorint


def dr(n):
    return 0 if n == 0 else 1 + ((n - 1) % 9)


# ── Block 1771 ───────────────────────────────────────────────
assert 1771 == 7 * 11 * 23
assert all(isprime(p) for p in [7, 11, 23])
assert str(1771) == str(1771)[::-1]  # palindrome
assert dr(1771) == 7
print("Block 1771 = 7×11×23, palindrome, dr=7: RIGHT")

# ── Full 17-digit number ─────────────────────────────────────
N_str = "1" + "1771" * 4
N = int(N_str)
assert len(N_str) == 17
assert isprime(17)
assert N_str.count("1") == 9
assert N_str.count("7") == 8

dsum = 9 * 1 + 8 * 7
assert dsum == 65
assert dr(N) == 2
print("N: 17 digits, 9 ones, 8 sevens, digit sum 65, dr=2: RIGHT")

# ── Mod 37 ───────────────────────────────────────────────────
assert N % 37 == 5

# 5 is a primitive root mod 37
assert pow(5, 36, 37) == 1
for d in [1, 2, 3, 4, 6, 9, 12, 18]:
    assert pow(5, d, 37) != 1
print("N mod 37 = 5, ord_37(5) = 36 (primitive root): RIGHT")

# The paste's claim 5 = 2^{-1} mod 37 is wrong
assert pow(2, -1, 37) == 19  # not 5
assert pow(2, 23, 37) == 5  # 5 = 2^23 mod 37
print("FAULT: paste says 5=2^{-1} mod 37; actually 2^{-1}=19, 5=2^23")

# ── Semiprime factorization ──────────────────────────────────
p, q = 79845211, 147424961
assert isprime(p) and isprime(q)
assert p * q == N
factors = factorint(N)
assert len(factors) == 2
print(f"N = {p} × {q} (semiprime): RIGHT")

# ── GF(37) framework ────────────────────────────────────────
assert 1771 % 37 == 32  # D7
assert N % 37 == 5  # SA_ST_B
assert p % 37 == 25  # SEED (sovereign anchor)
assert q % 37 == 15  # DARK_A
assert (p * q) % 37 == 5
assert (p + q) % 37 == 3  # C3 (sovereign target)
assert dr(p + q) == 3
print("GF(37): 1771→32∈D7, N→5∈SA_ST_B, p→25∈SEED, q→15∈DARK_A: RIGHT")
print("p+q mod 37 = 3∈C3, dr(p+q) = 3: RIGHT")

# ── Structural checks ───────────────────────────────────────
# 10^4 mod 37 = 10, so 4-digit blocks cycle with period 3 under mod 37
assert pow(10, 4, 37) == 10
# N = 1*10^16 + 1771*(10^12 + 10^8 + 10^4 + 1)
shift_sum = (pow(10, 12, 37) + pow(10, 8, 37) + pow(10, 4, 37) + 1) % 37
assert shift_sum == 1  # the four positions sum to 1 mod 37
assert (pow(10, 16, 37) + 1771 * shift_sum) % 37 == 5
print("Position arithmetic: 10^4≡10, shift sum≡1, N≡10+32=42≡5: RIGHT")

# ── Null control ─────────────────────────────────────────────
wrong_N = int("7117" * 4 + "1")  # wrong grouping
assert wrong_N % 37 != 5
print("Null control PASSED")

print("\nALL CHECKS PASSED")
