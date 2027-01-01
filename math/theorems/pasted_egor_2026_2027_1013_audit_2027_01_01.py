#!/usr/bin/env python3
"""
Audit: EGOR 2026/2027/1013 Verification — factorization, modular arithmetic.
=============================================================================
Pasted by the owner 2027-01-01.

Step-by-step arithmetic verification of 2026, 2027, and 1013.
Owner's note at the end: "1013=23" — the digit-pair split 10+13=23.

Key results:
  2026 = 2 × 1013, 1013 prime (trial division to 31).
  2027 = 2×1013+1, prime (trial division to 43).
  1013 is a Sophie Germain prime, 2027 is a safe prime.
  Chain terminates: 2×2027+1 = 4055 = 5×811 composite.
  (2027, 2029) is a twin prime pair.
  1013 ≡ 1 mod 23, and 10+13 = 23.

  Mod 9:  1013≡5, 2026≡1, 2027≡2. dr: 5, 1, 2.
  Mod 11: 1013≡1, 2026≡2, 2027≡3. s₁₂ preserves mod 11.
  Mod 12: 1013≡5, 2026≡10, 2027≡11.
  Mod 37: 1013≡14(C9), 2026≡28(SA_ST_B), 2027≡29(C9).
  Base 12: 1013=705₁₂, 2026=120A₁₂, 2027=120B₁₂.

No faults found.
"""

import sys as _sys
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))
from functions import orbit_of
from sympy import isprime, factorint

RIGHT = 0

def check(tag, cond, detail=""):
    global RIGHT
    assert cond, f"WRONG: {tag} — {detail}"
    RIGHT += 1


def dr(n):
    if n == 0:
        return 0
    return 1 + (n - 1) % 9


def to_base(n, b):
    if n == 0:
        return [0]
    digits = []
    while n > 0:
        digits.append(n % b)
        n //= b
    return digits[::-1]


# ═══════════════════════════════════════════════════════════════════════════
# 1. Factorization and primality
# ═══════════════════════════════════════════════════════════════════════════

check("F1-factor", 2026 == 2 * 1013)
check("F1-1013-prime", isprime(1013))
check("F1-factorint", factorint(2026) == {2: 1, 1013: 1})
check("F1-sqrt1013", int(1013**0.5) == 31 and 31**2 == 961 and 32**2 == 1024)

primes_to_31 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
check("F1-trial-count", len(primes_to_31) == 11)
for p in primes_to_31:
    check(f"F1-1013mod{p}", 1013 % p != 0, f"1013 mod {p} = {1013 % p}")

check("F1-2027", 2 * 1013 + 1 == 2027)
check("F1-2027-prime", isprime(2027))
check("F1-sqrt2027", int(2027**0.5) == 45 and 45**2 == 2025 and 46**2 == 2116)

primes_to_43 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
check("F1-trial2-count", len(primes_to_43) == 14)
for p in primes_to_43:
    check(f"F1-2027mod{p}", 2027 % p != 0, f"2027 mod {p} = {2027 % p}")


# ═══════════════════════════════════════════════════════════════════════════
# 2. Mod 9 and digital roots
# ═══════════════════════════════════════════════════════════════════════════

check("M2-1013", 1013 % 9 == 5 and 9 * 112 == 1008 and 1013 - 1008 == 5)
check("M2-2026", 2026 % 9 == 1 and 9 * 225 == 2025 and 2026 - 2025 == 1)
check("M2-2027", 2027 % 9 == 2 and 2027 - 2025 == 2)

check("M2-dr1013", dr(1013) == 5 and sum(int(d) for d in "1013") == 5)
check("M2-dr2026", dr(2026) == 1 and sum(int(d) for d in "2026") == 10)
check("M2-dr2027", dr(2027) == 2 and sum(int(d) for d in "2027") == 11)

check("M2-double", (2 * 5) % 9 == 1, "2×5 = 10 ≡ 1 mod 9")
check("M2-double1", (2 * 5 + 1) % 9 == 2, "2×5+1 = 11 ≡ 2 mod 9")


# ═══════════════════════════════════════════════════════════════════════════
# 3. Mod 11 and base-12
# ═══════════════════════════════════════════════════════════════════════════

check("B3-1013mod11", 1013 % 11 == 1 and 11 * 92 == 1012)
check("B3-2026mod11", 2026 % 11 == 2 and 11 * 184 == 2024)
check("B3-2027mod11", 2027 % 11 == 3)

d12_1013 = to_base(1013, 12)
d12_2026 = to_base(2026, 12)
d12_2027 = to_base(2027, 12)

check("B3-base12-1013", d12_1013 == [7, 0, 5],
      f"1013 = 705₁₂")
check("B3-s12-1013", sum(d12_1013) == 12 and 12 % 11 == 1)

check("B3-base12-2026", d12_2026 == [1, 2, 0, 10],
      "2026 = 120A₁₂")
check("B3-s12-2026", sum(d12_2026) == 13 and 13 % 11 == 2)

check("B3-base12-2027", d12_2027 == [1, 2, 0, 11],
      "2027 = 120B₁₂")
check("B3-s12-2027", sum(d12_2027) == 14 and 14 % 11 == 3)

for n, d12 in [(1013, d12_1013), (2026, d12_2026), (2027, d12_2027)]:
    check(f"B3-preserve-{n}", sum(d12) % 11 == n % 11,
          "s₁₂(N) ≡ N mod 11")


# ═══════════════════════════════════════════════════════════════════════════
# 4. Mod 12
# ═══════════════════════════════════════════════════════════════════════════

check("R4-1013", 1013 % 12 == 5 and 12 * 84 == 1008)
check("R4-2026", 2026 % 12 == 10 and 12 * 168 == 2016)
check("R4-2027", 2027 % 12 == 11)


# ═══════════════════════════════════════════════════════════════════════════
# 5. Mod 37
# ═══════════════════════════════════════════════════════════════════════════

check("G5-1013", 1013 % 37 == 14 and 37 * 27 == 999 and 1013 - 999 == 14)
check("G5-2026", 2026 % 37 == 28 and 37 * 54 == 1998 and 2026 - 1998 == 28)
check("G5-2027", 2027 % 37 == 29 and 2027 - 1998 == 29)
check("G5-double", 2 * 14 == 28)
check("G5-double1", 2 * 14 + 1 == 29)


# ═══════════════════════════════════════════════════════════════════════════
# 6. Sophie Germain chain
# ═══════════════════════════════════════════════════════════════════════════

check("SG6-1013", isprime(1013) and isprime(2 * 1013 + 1),
      "1013 is a Sophie Germain prime")
check("SG6-2027-safe", isprime(2027) and isprime((2027 - 1) // 2),
      "2027 is a safe prime")
check("SG6-chain-end", 2 * 2027 + 1 == 4055)
check("SG6-4055", 4055 % 5 == 0 and 4055 == 5 * 811)
check("SG6-4055-composite", not isprime(4055))


# ═══════════════════════════════════════════════════════════════════════════
# 7. Owner note: 1013 = 23 (digit-pair split)
# ═══════════════════════════════════════════════════════════════════════════

check("D7-split", 10 + 13 == 23, "digit-pair split 10|13 → 23")
check("D7-23prime", isprime(23))
check("D7-mod23", 1013 % 23 == 1, "1013 ≡ 1 mod 23")
check("D7-decomp", 1013 == 44 * 23 + 1)


# ═══════════════════════════════════════════════════════════════════════════
# 8. Twin prime status
# ═══════════════════════════════════════════════════════════════════════════

check("T8-2027-twin", isprime(2027) and isprime(2029),
      "(2027, 2029) is a twin prime pair")
check("T8-1013-not-twin", not (isprime(1011) or isprime(1015)),
      "1013 is not in a twin pair")
check("T8-23-not-twin", not (isprime(21) or isprime(25)),
      "23 is not in a twin pair")


# ═══════════════════════════════════════════════════════════════════════════
# 9. GF(37) framework
# ═══════════════════════════════════════════════════════════════════════════

gf37 = [
    (1013, 14, "C9"), (2026, 28, "SA_ST_B"), (2027, 29, "C9"),
    (2029, 2029 % 37, None), (23, 23, "TESLA"),
    (4055, 4055 % 37, None), (811, 811 % 37, None),
]
for val, mod37, orb in gf37:
    check(f"G9-{val}", val % 37 == mod37, f"{val} mod 37 = {mod37}")
    if orb is not None and mod37 > 0:
        check(f"G9-orb-{val}", orbit_of(mod37) == orb,
              f"{val} mod 37 = {mod37} ∈ {orb}")

check("G9-pair-C9", orbit_of(14) == orbit_of(29) == "C9",
      "1013 and 2027 share C9 orbit")
check("G9-2029", 2029 % 37 == 31 and orbit_of(31) == "C9",
      "2029 mod 37 = 31 ∈ C9 — twin (2027,2029) both in C9")


# ═══════════════════════════════════════════════════════════════════════════
# 10. Sophie Germain: 23 is also SG
# ═══════════════════════════════════════════════════════════════════════════

check("SG10-23", isprime(23) and isprime(2 * 23 + 1),
      "23 is SG prime (2×23+1=47)")
check("SG10-chain", isprime(23) and isprime(47) and
      2 * 47 + 1 == 95 and not isprime(95),
      "chain: 23→47 stops (2×47+1=95=5×19)")
check("SG10-split-sg", isprime(1013) and isprime(2 * 1013 + 1) and
      isprime(10 + 13) and isprime(2 * (10 + 13) + 1),
      "both 1013 and its digit-pair sum 23 are SG primes")


# ═══════════════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════════════

print(f"\n{'='*65}")
print(f"EGOR 2026/2027/1013 Audit: {RIGHT}/{RIGHT} RIGHT")
print(f"{'='*65}")
print(f"  2026 = 2×1013, 1013 prime, 2027 = 2×1013+1 prime           — right")
print(f"  1013 SG prime, 2027 safe prime, chain stops at 4055=5×811  — right")
print(f"  (2027, 2029) twin prime pair                                — right")
print(f"  Mod 9: dr(1013)=5, dr(2026)=1, dr(2027)=2                 — right")
print(f"  Mod 11: 1≡1, 2026≡2, 2027≡3; s₁₂ preserves               — right")
print(f"  Base 12: 705₁₂, 120A₁₂, 120B₁₂                            — right")
print(f"  Mod 37: 14(C9), 28(SA_ST_B), 29(C9)                       — right")
print(f"  10+13=23, 1013≡1 mod 23, both 1013 and 23 are SG primes   — right")
print(f"{'='*65}")
