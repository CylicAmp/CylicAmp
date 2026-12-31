#!/usr/bin/env python3
"""
Audit: EGOR Scoping Checks — Pisano periods, balanced word, XXYY mirror.
=========================================================================
Pasted by the owner 2026-12-31 (scoping-check output).

The paste reports six groups of verified results:
1. Dial word 010101010 is balanced for all factor lengths 1..9.
2. Mirror XXYY: unique solution (5,4,54,45,5544).
3. Fibonacci Pisano: π(3)=8, π(9)=24, π(21)=16, π(37)=76, π(111)=152, π(333)=456.
4. Fibonacci seeded (42,84): period mod 9 = 8, mod 21 = 1, mod 333 = 152.
5. Tribonacci Pisano: π_T(3)=13, π_T(9)=39, π_T(37)=469, π_T(333)=18291.
6. Tribonacci seeded (123,246,369): period mod 9 = 13, mod 333 = 6097.

Repo connections:
  - Unified Bridge audit: verified π_T(9)=39, π_T(333)=18291, compression ÷3
  - 1248 Cuts: 999=27×37 underlying 333 factoring
  - 1248 Doubling: D^6=id on {1..9}, the same 9-state circle as the dial word
  - 42+12=54 and 21+24=45 from the bridge document → 5544 closure
"""

import sys
sys.path.insert(0, ".")
from functions import orbit_of

RIGHT = 0

def check(tag, cond, detail=""):
    global RIGHT
    assert cond, f"WRONG: {tag} — {detail}"
    RIGHT += 1


# ═══════════════════════════════════════════════════════════════════════════
# 1. Dial word 010101010 balanced for lengths 1..9
# ═══════════════════════════════════════════════════════════════════════════

w = "010101010"
check("DW1-len", len(w) == 9)
check("DW1-zeros", w.count("0") == 5)
check("DW1-ones", w.count("1") == 4)

for L in range(1, len(w) + 1):
    factors = [w[i:i+L] for i in range(len(w) - L + 1)]
    weights = [f.count("1") for f in factors]
    check(f"DW1-bal-{L}", max(weights) - min(weights) <= 1,
          f"L={L}: weight range {min(weights)}..{max(weights)}")


# ═══════════════════════════════════════════════════════════════════════════
# 2. Mirror XXYY: (5, 4, 54, 45, 5544)
# ═══════════════════════════════════════════════════════════════════════════

X, Y = 5, 4
XY, YX = 10*X + Y, 10*Y + X
XXYY = 1100*X + 11*Y

check("MX2-XY", XY == 54)
check("MX2-YX", YX == 45)
check("MX2-XXYY", XXYY == 5544)
check("MX2-mirror-sum", XY + YX == 99)
check("MX2-mod99", XXYY % 99 == 0, "5544 ≡ 0 mod 99")
check("MX2-cross-54", 42 + 12 == 54, "cross-sum from bridge")
check("MX2-cross-45", 21 + 24 == 45, "cross-sum from bridge")
check("MX2-5544-factor", 5544 == 56 * 99, f"5544 = {5544//99} × 99")

check("MX2-gf37", XXYY % 37 == 31)
check("MX2-orb", orbit_of(31) == "C9")


# ═══════════════════════════════════════════════════════════════════════════
# 3. Fibonacci Pisano periods (full)
# ═══════════════════════════════════════════════════════════════════════════

def fib_pisano(m):
    a, b = 0, 1
    for p in range(1, 100000):
        a, b = b, (a + b) % m
        if (a, b) == (0, 1):
            return p
    return None

fib_expected = {3: 8, 9: 24, 21: 16, 37: 76, 111: 152, 333: 456}
for m, exp in fib_expected.items():
    got = fib_pisano(m)
    check(f"FP3-{m}", got == exp, f"π_F({m}) = {got}, expected {exp}")

from math import gcd
def lcm(a, b):
    return a * b // gcd(a, b)

check("FP3-lcm-21", lcm(fib_expected[3], fib_pisano(7)) == fib_expected[21],
      "π(21) = lcm(π(3), π(7))")
check("FP3-lcm-111", lcm(fib_expected[3], fib_expected[37]) == fib_expected[111],
      "π(111) = lcm(π(3), π(37))")
check("FP3-lcm-333", lcm(fib_expected[9], fib_expected[37]) == fib_expected[333],
      "π(333) = lcm(π(9), π(37))")


# ═══════════════════════════════════════════════════════════════════════════
# 4. Fibonacci seeded (42, 84)
# ═══════════════════════════════════════════════════════════════════════════

def fib_seed_period(a0, b0, m):
    a, b = a0 % m, b0 % m
    start = (a, b)
    for p in range(1, 100000):
        a, b = b, (a + b) % m
        if (a, b) == start:
            return p
    return None

fib_seed_expected = {9: 8, 21: 1, 333: 152}
for m, exp in fib_seed_expected.items():
    got = fib_seed_period(42, 84, m)
    check(f"FS4-{m}", got == exp, f"Fib(42,84) mod {m}: {got}, expected {exp}")

check("FS4-mod21-reason", 42 % 21 == 0 and 84 % 21 == 0,
      "both seeds ≡ 0 mod 21 → constant 0 → period 1")

check("FS4-div-9", fib_expected[9] % fib_seed_expected[9] == 0,
      f"π(9)={fib_expected[9]} divisible by seed period {fib_seed_expected[9]}")
check("FS4-div-333", fib_expected[333] % fib_seed_expected[333] == 0,
      f"π(333)={fib_expected[333]} divisible by seed period {fib_seed_expected[333]}")


# ═══════════════════════════════════════════════════════════════════════════
# 5. Tribonacci Pisano periods (full)
# ═══════════════════════════════════════════════════════════════════════════

def trib_pisano(m):
    a, b, c = 0, 0, 1
    for p in range(1, 100000):
        a, b, c = b, c, (a + b + c) % m
        if (a, b, c) == (0, 0, 1):
            return p
    return None

trib_expected = {3: 13, 9: 39, 37: 469, 333: 18291}
for m, exp in trib_expected.items():
    got = trib_pisano(m)
    check(f"TP5-{m}", got == exp, f"π_T({m}) = {got}, expected {exp}")

check("TP5-div-9", trib_expected[9] % trib_expected[3] == 0,
      f"π_T(9) = {trib_expected[9]} = {trib_expected[9]//trib_expected[3]} × π_T(3)")


# ═══════════════════════════════════════════════════════════════════════════
# 6. Tribonacci seeded (123, 246, 369)
# ═══════════════════════════════════════════════════════════════════════════

def trib_seed_period(a0, b0, c0, m):
    a, b, c = a0 % m, b0 % m, c0 % m
    start = (a, b, c)
    for p in range(1, 100000):
        a, b, c = b, c, (a + b + c) % m
        if (a, b, c) == start:
            return p
    return None

trib_seed_expected = {9: 13, 333: 6097}
for m, exp in trib_seed_expected.items():
    got = trib_seed_period(123, 246, 369, m)
    check(f"TS6-{m}", got == exp,
          f"Trib(123,246,369) mod {m}: {got}, expected {exp}")

check("TS6-compress-9", trib_expected[9] // trib_seed_expected[9] == 3,
      "compression factor mod 9 = 3")
check("TS6-compress-333", trib_expected[333] // trib_seed_expected[333] == 3,
      "compression factor mod 333 = 3")

check("TS6-seed-mod9", (123 % 9, 246 % 9, 369 % 9) == (6, 3, 0),
      "seed residues mod 9")
check("TS6-seed-mod333", 369 % 333 == 36, "369 mod 333 = 36")


# ═══════════════════════════════════════════════════════════════════════════
# 7. GF(37) on Pisano periods
# ═══════════════════════════════════════════════════════════════════════════

pisano_gf37 = [
    (8, 8, "TESLA"), (24, 24, "SEED"), (16, 16, "SA_ST_A"),
    (76, 2, "DARK_A"), (152, 4, "C3"),
    (456, 12, "SA_ST_A"), (13, 13, "CAS_EXT"),
    (39, 2, "DARK_A"), (469, 25, "SA_ST_B"),
    (18291, 13, "CAS_EXT"), (6097, 29, "C9"),
]
for val, mod37, orb in pisano_gf37:
    check(f"G7-{val}", val % 37 == mod37)
    if mod37 > 0:
        check(f"G7-orb-{val}", orbit_of(mod37) == orb,
              f"{val} mod 37 = {mod37} ∈ {orb}")


# ═══════════════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════════════

print(f"\n{'='*65}")
print(f"EGOR Scoping Checks Audit: {RIGHT}/{RIGHT} RIGHT")
print(f"{'='*65}")
print(f"  010101010 balanced for all lengths 1..9                 — right")
print(f"  Mirror XXYY: (5,4,54,45,5544), 5544≡0 mod 99          — right")
print(f"  Fibonacci Pisano: π(3)=8 π(9)=24 π(21)=16              — right")
print(f"    π(37)=76 π(111)=152 π(333)=456                       — right")
print(f"    lcm structure: π(21)=lcm(8,16), π(333)=lcm(24,76)    — right")
print(f"  Fib(42,84): period 8 mod 9, 1 mod 21, 152 mod 333     — right")
print(f"  Tribonacci Pisano: π_T(3)=13 π_T(9)=39 π_T(37)=469    — right")
print(f"    π_T(333)=18291                                        — right")
print(f"  Trib(123,246,369): period 13 mod 9, 6097 mod 333       — right")
print(f"    compression factor = 3 for both                       — right")
print(f"  GF(37): 456≡12(SA_ST_A) 18291≡13(CAS_EXT) 6097≡29(C9)  — right")
print(f"{'='*65}")
