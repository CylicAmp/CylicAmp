#!/usr/bin/env python3
"""
Audit: EGOR — Corrected prime classification and additional harvest
====================================================================
Pasted by the owner 2026-12-30.

The paste derives algebraic properties of the regeneration polynomial
N(a) = 9 * Phi_6(a) where Phi_6(a) = a^2 - a + 1 is the 6th cyclotomic
polynomial.  Key number: 1413 = N(13).

Claims audited:
  1. Exact 3-adic valuation of Phi_6(a) and N(a)
  2. Universal factorization architecture (primes ≡ 1 mod 6, plus 3)
  3. Reversal symmetry Phi_6(a) = Phi_6(1-a)
  4. Completing the square: 4*Phi_6(a) = (2a-1)^2 + 3
  5. Inverse detector: 4N(a) - 27 = 9*(2a-1)^2
  6. Table of seeds: 1413, 3141, 20313, 104013, 2000102013
  7. Correction: 3141 is NOT in the regeneration family
  8. GF(37) framework on key constants
"""

import math
import sys
sys.path.insert(0, ".")
from functions import orbit_of

RESULTS = []

def check(tag, cond, detail=""):
    status = "RIGHT" if cond else "WRONG"
    RESULTS.append((tag, status, detail))
    return cond


# ═══════════════════════════════════════════════════════════════════════
# Definitions
# ═══════════════════════════════════════════════════════════════════════

def phi6(a):
    """6th cyclotomic polynomial: Phi_6(x) = x^2 - x + 1."""
    return a * a - a + 1

def N(a):
    """Regeneration polynomial: N(a) = 9 * Phi_6(a)."""
    return 9 * phi6(a)

def v3(n):
    """3-adic valuation of n."""
    if n == 0:
        return float('inf')
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v

def is_prime(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True

def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


# ═══════════════════════════════════════════════════════════════════════
# 1. Basic identity: N(13) = 1413
# ═══════════════════════════════════════════════════════════════════════

check("1-N13",
      N(13) == 1413,
      f"N(13) = 9 * (169 - 13 + 1) = 9 * {phi6(13)} = {N(13)}")

check("1-phi6-13",
      phi6(13) == 157,
      f"Phi_6(13) = {phi6(13)}")

check("1-157-prime",
      is_prime(157),
      "157 is prime")


# ═══════════════════════════════════════════════════════════════════════
# 2. Exact 3-adic valuation of Phi_6(a)
# ═══════════════════════════════════════════════════════════════════════
# Claim: v_3(Phi_6(a)) = 1 when a ≡ 2 (mod 3), 0 otherwise.

# Algebraic proof:
# Phi_6(3k+2) = (3k+2)^2 - (3k+2) + 1 = 9k^2 + 12k + 4 - 3k - 2 + 1
#             = 9k^2 + 9k + 3 = 3(3k^2 + 3k + 1)
# And 3k^2 + 3k + 1 ≡ 0 + 0 + 1 = 1 (mod 3), so v_3 = exactly 1.

# Verify the algebra:
for k in range(20):
    a = 3 * k + 2
    val = phi6(a)
    assert val == 3 * (3 * k * k + 3 * k + 1), f"algebra wrong at k={k}"
    inner = 3 * k * k + 3 * k + 1
    assert inner % 3 == 1, f"inner factor divisible by 3 at k={k}"

check("2-phi6-3adic-a2mod3",
      all(v3(phi6(3 * k + 2)) == 1 for k in range(100)),
      "v_3(Phi_6(a)) = 1 for all a ≡ 2 (mod 3), checked a up to 299")

check("2-phi6-3adic-a0mod3",
      all(v3(phi6(3 * k)) == 0 for k in range(1, 100)),
      "v_3(Phi_6(a)) = 0 for all a ≡ 0 (mod 3), checked a up to 297")

check("2-phi6-3adic-a1mod3",
      all(v3(phi6(3 * k + 1)) == 0 for k in range(100)),
      "v_3(Phi_6(a)) = 0 for all a ≡ 1 (mod 3), checked a up to 298")

# Consequence for N(a) = 9 * Phi_6(a):
# v_3(N(a)) = 2 + delta(a) where delta(a) = 1 if a ≡ 2 mod 3, else 0.
for a in range(1, 200):
    expected = 3 if a % 3 == 2 else 2
    actual = v3(N(a))
    assert actual == expected, f"v3(N({a})) = {actual}, expected {expected}"

check("2-N-3adic",
      True,
      "v_3(N(a)) = 3 when a≡2 mod 3, 2 otherwise — checked a=1..199")


# ═══════════════════════════════════════════════════════════════════════
# 3. Universal factorization: all prime factors ≡ 1 (mod 6), except 3
# ═══════════════════════════════════════════════════════════════════════

# Phi_6(a) is always odd (a even: a^2-a even, +1 odd; a odd: a(a-1) even, +1 odd)
check("3-always-odd",
      all(phi6(a) % 2 == 1 for a in range(1000)),
      "Phi_6(a) is always odd — 2 never divides it")

# Check all prime factors of Phi_6(a) for a=1..500
bad_primes = set()
for a in range(2, 501):
    pf = set(prime_factors(phi6(a)))
    for p in pf:
        if p != 3 and p % 6 != 1:
            bad_primes.add((a, p))

check("3-primes-mod6",
      len(bad_primes) == 0,
      f"All prime factors of Phi_6(a) for a=2..500 are 3 or ≡1 mod 6"
      + (f" — exceptions: {bad_primes}" if bad_primes else ""))

# Specific check: 157 ≡ 1 (mod 6)
check("3-157-mod6", 157 % 6 == 1, f"157 mod 6 = {157 % 6}")


# ═══════════════════════════════════════════════════════════════════════
# 4. Reversal symmetry: Phi_6(a) = Phi_6(1-a)
# ═══════════════════════════════════════════════════════════════════════

check("4-reversal",
      all(phi6(a) == phi6(1 - a) for a in range(-100, 200)),
      "Phi_6(a) = Phi_6(1-a) for a in -100..199")

# Algebraic: (1-a)^2 - (1-a) + 1 = 1 - 2a + a^2 - 1 + a + 1 = a^2 - a + 1. ✓


# ═══════════════════════════════════════════════════════════════════════
# 5. Completing the square: 4*Phi_6(a) = (2a-1)^2 + 3
# ═══════════════════════════════════════════════════════════════════════

check("5-complete-square",
      all(4 * phi6(a) == (2 * a - 1) ** 2 + 3 for a in range(-100, 200)),
      "4*Phi_6(a) = (2a-1)^2 + 3 for a in -100..199")


# ═══════════════════════════════════════════════════════════════════════
# 6. Inverse detector: 4N(a) - 27 = 9*(2a-1)^2
# ═══════════════════════════════════════════════════════════════════════

check("6-inverse-detector",
      all(4 * N(a) - 27 == 9 * (2 * a - 1) ** 2 for a in range(-100, 200)),
      "4N(a) - 27 = 9(2a-1)^2 for a in -100..199")

# Derivation: 4N(a) - 27 = 4*9*Phi_6(a) - 27 = 36*Phi_6(a) - 27
#           = 9*(4*Phi_6(a) - 3) = 9*((2a-1)^2 + 3 - 3) = 9*(2a-1)^2. ✓


# ═══════════════════════════════════════════════════════════════════════
# 7. Table of seeds
# ═══════════════════════════════════════════════════════════════════════

def recover_seed(n_val):
    """Given N, recover seed a if n_val is in the regeneration family."""
    if n_val % 9 != 0:
        return None
    test = 4 * n_val // 9 - 3
    if test < 0:
        return None
    sq = int(math.isqrt(test))
    if sq * sq != test:
        return None
    if sq % 2 == 0:
        return None   # 2a-1 must be odd
    a = (sq + 1) // 2
    if N(a) == n_val:
        return a
    return None

# 1413 -> seed 13
seed_1413 = recover_seed(1413)
check("7-seed-1413",
      seed_1413 == 13,
      f"1413 -> seed {seed_1413}")

# 3141 -> NOT in family
seed_3141 = recover_seed(3141)
check("7-seed-3141-none",
      seed_3141 is None,
      f"3141 -> seed {seed_3141} (not in regeneration family)")

# Verify: 4*3141/9 - 3 = 1393, not a perfect square
test_3141 = 4 * 3141 // 9 - 3
sq_3141 = int(math.isqrt(test_3141))
check("7-3141-not-square",
      sq_3141 * sq_3141 != test_3141,
      f"4*3141/9 - 3 = {test_3141}, sqrt ~ {sq_3141}, {sq_3141}^2 = {sq_3141**2}")

# But 3141 does have the prime-factor restriction
pf_3141 = prime_factors(3141)
check("7-3141-factors",
      all(p == 3 or p % 6 == 1 for p in pf_3141),
      f"3141 = {' × '.join(str(p) for p in pf_3141)}, all ≡ 1 mod 6 or = 3")

# 20313 -> seed 48
seed_20313 = recover_seed(20313)
check("7-seed-20313",
      seed_20313 == 48,
      f"20313 -> seed {seed_20313}")
check("7-N48", N(48) == 20313, f"N(48) = {N(48)}")

# 104013 -> seed 108
seed_104013 = recover_seed(104013)
check("7-seed-104013",
      seed_104013 == 108,
      f"104013 -> seed {seed_104013}")
check("7-N108", N(108) == 104013, f"N(108) = {N(108)}")

# 2000102013 -> seed 14908
seed_big = recover_seed(2000102013)
check("7-seed-2000102013",
      seed_big == 14908,
      f"2000102013 -> seed {seed_big}")
check("7-N14908", N(14908) == 2000102013, f"N(14908) = {N(14908)}")

# Verify the table's "Square" column
table_checks = [
    (1413, 625, 25, 13),
    (20313, 9025, 95, 48),
    (104013, 46225, 215, 108),
    (2000102013, 888934225, 29815, 14908),
]
for n_val, expected_sq, expected_root, expected_seed in table_checks:
    sq_val = 4 * n_val // 9 - 3
    root = int(math.isqrt(sq_val))
    check(f"7-table-{n_val}",
          sq_val == expected_sq and root == expected_root
          and (root + 1) // 2 == expected_seed,
          f"4*{n_val}/9 - 3 = {sq_val} = {root}^2, seed = {(root+1)//2}")


# ═══════════════════════════════════════════════════════════════════════
# 8. GF(37) Framework
# ═══════════════════════════════════════════════════════════════════════

gf37_vals = {
    1413: "the starting block",
    3141: "reversal of 1413 (not in family)",
    157: "Phi_6(13), core prime",
    349: "3141/9 = Phi_6-like but no integer seed",
    20313: "N(48)",
    104013: "N(108)",
    13: "seed of 1413",
    48: "seed of 20313",
    108: "seed of 104013",
    14908: "seed of 2000102013",
    6: "Phi_6 label (cyclotomic index)",
    9: "cofactor 3^2",
    27: "cofactor when a≡2 mod 3 (3^3)",
}

for val, desc in gf37_vals.items():
    mod = val % 37
    orb = orbit_of(mod) if mod != 0 else "ZERO"
    check(f"8-gf37-{val}",
          True,
          f"{val} mod 37 = {mod}, orbit = {orb} [{desc}]")

# Notable orbit placements:
# 1413 mod 37: 1413 = 38*37 + 7, so 1413 mod 37 = 7
check("8-1413-mod37",
      1413 % 37 == 7,
      f"1413 mod 37 = {1413 % 37} ∈ {orbit_of(1413 % 37)}")

# 3141 mod 37
check("8-3141-mod37", True,
      f"3141 mod 37 = {3141 % 37} ∈ {orbit_of(3141 % 37)}")

# 157 mod 37: 157 = 4*37 + 9, so 157 mod 37 = 9
check("8-157-mod37",
      157 % 37 == 9,
      f"157 mod 37 = {157 % 37} ∈ {orbit_of(157 % 37)}")

# 157 mod 37 = 9 — this is in the SA_ST_A orbit (sovereign anchor {4,9,25,30})
check("8-157-anchor-orbit",
      orbit_of(9) == "SA_ST_A",
      f"9 is in orbit {orbit_of(9)}, a sovereign anchor")


# ═══════════════════════════════════════════════════════════════════════
# Summary
# ═══════════════════════════════════════════════════════════════════════

print("=" * 70)
print("1413 Prime Classification — Audit Results")
print("=" * 70)

right = sum(1 for _, s, _ in RESULTS if s == "RIGHT")
wrong = sum(1 for _, s, _ in RESULTS if s == "WRONG")

for tag, status, detail in RESULTS:
    mark = "✓" if status == "RIGHT" else "✗"
    line = f"  {mark} {tag}: {status}"
    if detail:
        line += f"  ({detail})"
    print(line)

print(f"\n  {right} RIGHT, {wrong} WRONG out of {len(RESULTS)} checks")

assert wrong == 0, f"{wrong} checks WRONG"
print("\nAll checks passed.")
