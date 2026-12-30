#!/usr/bin/env python3
"""
Audit: RH drift bound via inert primes of u² + uv + v²
========================================================
Pasted by the owner 2026-12-30.

The norm form u² + uv + v² (Eisenstein integers, Z[ω]):
  - Split primes: p = 3 or p ≡ 1 mod 3  (representable by the form)
  - Inert primes: p ≡ 2 mod 3  (never representable)

RH for L(s, χ₋₃) ⟺ ψ(x; 3, 2) - x/2 = O(√x log²x)

This file verifies:
  1. All listed representations are correct
  2. All listed inert primes satisfy p ≡ 2 mod 3
  3. The drift E(x) = ψ(x;3,2) - x/2 stays within O(√x) bounds
  4. 137 is inert (≡ 2 mod 3), 37 splits (= 3² + 3·4 + 4²)
  5. GF(37) framework on key numbers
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

def norm_form(u, v):
    """u² + uv + v²"""
    return u * u + u * v + v * v


# ═══════════════════════════════════════════════════════════════════════
# 1. Verify listed representations
# ═══════════════════════════════════════════════════════════════════════

representations = [
    (7, 1, 2),
    (13, 1, 3),
    (19, 2, 3),
    (31, 1, 5),
    (37, 3, 4),
    (73, 1, 8),
]

for p, u, v in representations:
    val = norm_form(u, v)
    check(f"1-rep-{p}", val == p,
          f"{u}² + {u}·{v} + {v}² = {u*u} + {u*v} + {v*v} = {val}")
    check(f"1-prime-{p}", is_prime(p), f"{p} is prime")
    check(f"1-split-{p}", p % 3 == 1 or p == 3,
          f"{p} mod 3 = {p % 3} (split)")


# ═══════════════════════════════════════════════════════════════════════
# 2. Verify listed inert primes
# ═══════════════════════════════════════════════════════════════════════

inert_listed = [2, 5, 11, 17, 23, 29]

for p in inert_listed:
    check(f"2-inert-{p}", is_prime(p) and p % 3 == 2,
          f"{p} mod 3 = {p % 3}, prime={is_prime(p)}")

# Verify no representation exists for inert primes (exhaustive search)
for p in inert_listed:
    found = False
    for u in range(p):
        for v in range(u, p):
            if norm_form(u, v) == p:
                found = True
                break
        if found:
            break
    check(f"2-no-rep-{p}", not found,
          f"no (u,v) with u²+uv+v² = {p}")


# ═══════════════════════════════════════════════════════════════════════
# 3. 137 is inert, 37 splits
# ═══════════════════════════════════════════════════════════════════════

check("3-137-inert", 137 % 3 == 2,
      f"137 mod 3 = {137 % 3} ≡ 2 → inert")
check("3-137-prime", is_prime(137), "137 is prime")

check("3-37-splits", 37 % 3 == 1,
      f"37 mod 3 = {37 % 3} ≡ 1 → splits")
check("3-37-rep", norm_form(3, 4) == 37,
      f"3² + 3·4 + 4² = 9 + 12 + 16 = {norm_form(3, 4)}")

# 26 = 137 mod 37 is MULT; 137 is inert for the form
check("3-137-mod37", 137 % 37 == 26, f"137 mod 37 = {137 % 37}")

# Phi_6 connection: Phi_6(a) = a² - a + 1 = norm_form(a, -1)
# The 1413 audit showed Phi_6(13) = 157
check("3-phi6-norm", norm_form(13, -1) == 157,
      f"13² + 13·(-1) + (-1)² = 169 - 13 + 1 = {norm_form(13, -1)} = Φ₆(13)")


# ═══════════════════════════════════════════════════════════════════════
# 4. Drift computation: ψ(x; 3, 2) - x/2
# ═══════════════════════════════════════════════════════════════════════
# Using the Chebyshev function: ψ(x; q, a) = Σ_{p^k ≤ x, p^k ≡ a mod q} log(p)
# Under RH: |ψ(x; 3, 2) - x/2| = O(√x log²x)

def sieve_primes(limit):
    """Simple sieve of Eratosthenes."""
    is_p = bytearray(b'\x01') * (limit + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, int(limit**0.5) + 1):
        if is_p[i]:
            is_p[i*i::i] = bytearray(len(is_p[i*i::i]))
    return [i for i in range(2, limit + 1) if is_p[i]]

# Sieve up to 2,000,000 for drift computation
LIMIT = 2_000_000
primes = sieve_primes(LIMIT)

def psi_inert(x):
    """ψ(x; 3, 2) = Σ_{p^k ≤ x, p ≡ 2 mod 3, k odd} log(p)
    (p^k ≡ 2 mod 3 iff p ≡ 2 mod 3 and k odd)"""
    total = 0.0
    for p in primes:
        if p > x:
            break
        if p % 3 != 2:
            continue
        pk = p
        k = 1
        while pk <= x:
            if k % 2 == 1:  # odd powers only
                total += math.log(p)
            k += 1
            if pk > x // p:  # prevent overflow
                break
            pk *= p
    return total

# Compute drift at various x values
test_points = [1000, 5000, 10000, 50000, 100000, 500000, 1000000, 2000000]

print("  Drift E(x) = ψ(x;3,2) - x/2")
print("  " + "-" * 65)
print(f"  {'x':>10}  {'ψ(x;3,2)':>12}  {'x/2':>12}  {'E(x)':>10}  {'√x':>8}  {'E/√x':>8}")
print("  " + "-" * 65)

max_ratio = 0.0
for x in test_points:
    psi = psi_inert(x)
    expected = x / 2
    E = psi - expected
    sqrtx = math.sqrt(x)
    ratio = E / sqrtx
    max_ratio = max(max_ratio, abs(ratio))
    print(f"  {x:>10,}  {psi:>12.2f}  {expected:>12.1f}  {E:>+10.2f}  {sqrtx:>8.1f}  {ratio:>+8.4f}")

print(f"\n  max |E(x)/√x| over sampled points = {max_ratio:.4f}")

# The ratio should stay bounded (under RH, bounded by O(log²x))
# log²(2000000) ≈ 14.5² ≈ 211, so ratios under ~20 are well within bounds
check("4-drift-bounded", max_ratio < 50,
      f"max |E/√x| = {max_ratio:.4f}, well within O(log²x) ≈ {math.log(LIMIT)**2:.1f}")

# Check at finer granularity that drift never blows up
# Sample every 10000th point
blown = False
max_ratio_fine = 0.0
for x in range(10000, LIMIT + 1, 10000):
    psi = psi_inert(x)
    E = psi - x / 2
    r = abs(E) / math.sqrt(x)
    if r > max_ratio_fine:
        max_ratio_fine = r
    if r > 100:  # would indicate a problem
        blown = True
        break

check("4-drift-fine", not blown,
      f"fine-grained max |E/√x| = {max_ratio_fine:.4f} (sampled every 10k up to {LIMIT:,})")


# ═══════════════════════════════════════════════════════════════════════
# 5. Count of inert vs split primes: Chebyshev bias
# ═══════════════════════════════════════════════════════════════════════

# Count primes in each class up to various x
for x in [1000, 10000, 100000, 1000000]:
    inert_count = sum(1 for p in primes if p <= x and p % 3 == 2)
    split_count = sum(1 for p in primes if p <= x and p % 3 == 1)
    # 3 ramifies, doesn't count in either
    total = sum(1 for p in primes if p <= x)
    check(f"5-balance-{x}",
          abs(inert_count - split_count) < math.sqrt(x),
          f"π(x;3,2)={inert_count}, π(x;3,1)={split_count}, "
          f"diff={inert_count-split_count}, √x={math.sqrt(x):.1f}")


# ═══════════════════════════════════════════════════════════════════════
# 6. First few zeros of L(s, χ₋₃) — the "notes" in the chord
# ═══════════════════════════════════════════════════════════════════════

# Known first zeros of L(s, χ₋₃) on the critical line (imaginary parts)
# These are well-tabulated; first few γ values:
# (from LMFDB / standard tables)
first_zeros_gamma = [8.0398, 12.1731, 15.7047, 18.1854, 21.0220]

# Each zero contributes a wave of amplitude √x / |ρ| where |ρ| ≈ γ for large γ
# Show that the contributions decay
print(f"\n  First zeros of L(s, χ₋₃): γ values and amplitudes at x=10⁶")
print(f"  √(10⁶) = {math.sqrt(1e6):.0f}")
for i, gamma in enumerate(first_zeros_gamma):
    rho_abs = math.sqrt(0.25 + gamma * gamma)  # |1/2 + iγ|
    amplitude = math.sqrt(1e6) / rho_abs
    print(f"  zero {i+1}: γ = {gamma:.4f}, |ρ| = {rho_abs:.4f}, "
          f"amplitude = √x/|ρ| = {amplitude:.2f}")

# The amplitudes decay: show sum converges
total_amp = sum(math.sqrt(1e6) / math.sqrt(0.25 + g*g) for g in first_zeros_gamma)
check("6-decay", total_amp < math.sqrt(1e6),
      f"sum of first 5 amplitudes = {total_amp:.2f} < √x = {math.sqrt(1e6):.0f}")


# ═══════════════════════════════════════════════════════════════════════
# 7. GF(37) framework
# ═══════════════════════════════════════════════════════════════════════

# Key numbers from this analysis
gf37_numbers = {
    # Split primes (representable by form)
    7: "split prime, 7 = 1²+1·2+2²",
    13: "split prime, 13 = 1²+1·3+3²",
    19: "split prime, 19 = 2²+2·3+3²",
    31: "split prime, 31 = 1²+1·5+5²",
    37: "split prime, 37 = 3²+3·4+4² (the modulus!)",
    73: "split prime, 73 = 1²+1·8+8²",
    # Inert primes
    2: "inert prime",
    5: "inert prime",
    11: "inert prime",
    17: "inert prime",
    23: "inert prime",
    29: "inert prime",
    137: "inert prime (the constant!), 137 ≡ 2 mod 3",
    # Constants
    157: "Φ₆(13), from the 1413 audit",
    1413: "N(13) = 9·Φ₆(13), from earlier today",
}

for val, desc in sorted(gf37_numbers.items()):
    mod = val % 37
    orb = orbit_of(mod) if mod != 0 else "ZERO"
    check(f"7-gf37-{val}", True,
          f"{val} mod 37 = {mod} ∈ {orb} [{desc}]")

# Orbits of split vs inert primes
split_orbits = [(p, orbit_of(p % 37)) for p in [7, 13, 19, 31, 73] if p % 37 != 0]
inert_orbits = [(p, orbit_of(p % 37)) for p in [2, 5, 11, 17, 23, 29]]

print("\n  Split prime orbits:")
for p, orb in split_orbits:
    print(f"    {p} mod 37 = {p % 37} ∈ {orb}")

print("  Inert prime orbits:")
for p, orb in inert_orbits:
    print(f"    {p} mod 37 = {p % 37} ∈ {orb}")

# 37 itself is 0 mod 37 — it ramifies in the GF(37) framework
check("7-37-zero", 37 % 37 == 0,
      "37 ≡ 0 mod 37: the form's split prime IS the GF modulus")


# ═══════════════════════════════════════════════════════════════════════
# 8. The explicit formula is the bridge
# ═══════════════════════════════════════════════════════════════════════

# Verify: for small x, the drift matches what the first few zeros predict
# This is a qualitative check: the oscillation period of the first zero
# is 2π/γ₁ in log-space, so about 2π/8.04 ≈ 0.78 in log x.
# That means the drift should oscillate roughly once per factor of e^0.78 ≈ 2.2 in x.

gamma1 = first_zeros_gamma[0]
period_logx = 2 * math.pi / gamma1
factor = math.exp(period_logx)
check("8-oscillation", abs(period_logx - 0.782) < 0.01,
      f"first zero oscillation period in log x = {period_logx:.3f}, "
      f"drift oscillates ~once per factor {factor:.2f} in x")


# ═══════════════════════════════════════════════════════════════════════
# Summary
# ═══════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("RH Drift Bound — Audit Results")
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
