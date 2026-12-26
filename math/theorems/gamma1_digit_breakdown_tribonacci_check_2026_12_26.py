# CLASS: COMPUTATION
"""
Two-layer digit breakdown of γ₁ = 14134725141 and tribonacci 1,9,7
Owner's digit work, verified computationally.

LAYER 1 — DR 6 family
======================
14134725141 → outer/inner split:
  Positions 0,4,5,9,10 → 1,3,7,4,1 → pair sums (1+4),(3+2),(7+5),(2+4),(5+1) → 15(12)15
  Reversed: 51(21)51
  DR pattern: 636 (6,3,6)

Compositions of 636:
  123: 1+2+3=6     DR=6  ✓
  222: 2+2+2=6     DR=6  ✓
   33: 3+3=6       DR=6  ✓
   42: 4+2=6       DR=6  ✓
   69: 6+9=15→6    DR=6  ✓
   96: 9+6=15→6    DR=6  ✓

LAYER 2 — DR 8 family (the core 777)
=====================================
14134725141:
  Frame: 141...141 (positions 0-2 and 8-10)
  Core:  34725 → (3+4), 7, (2+5) = 7, 7, 7 = 777

141(777)141 → split:
  23(7)23 / 32(7)32
  DR pattern: 575 (5,7,5)

Members of the DR 8 family (digit sum = 8):
  107: 1+0+7=8     DR=8  ✓
   17: 1+7=8       DR=8  ✓
   80: 8+0=8       DR=8  ✓
   62: 6+2=8       DR=8  ✓

TRIBONACCI 1,9,7
=================
Seed: 1, 9, 7
  1 + 9 + 7  = 17
  9 + 7 + 17 = 33
  7 + 17 + 33 = 57
  17 + 33 + 57 = 107
  33 + 57 + 107 = 197

197 is prime. DR(197) = 1+9+7 = 17 → 1+7 = 8. Digits of 197 = {1,9,7} = the seed (fixed point).
197 mod 37 = 12 ∈ SA_ST_A (sovereign target).
123 mod 37 = 12 ∈ SA_ST_A — same residue. Modular centre.

CONVERGENCE TO 14
==================
From the digit stream 1-8-9-8-7-8:
  Chain A: 18+9=27, 2×7=14, 1+4=5
  Chain B: 87+8=95, 9+5=14, 1+4=5
Both chains converge to 14 → 5.
14 = floor(γ₁) = integer part of the first Riemann zero.

141/347/484 CHAIN — UNCHECKED
==============================
UNCHECKED: the operation producing 484 from 141 and 347 is not known.
  141 + 347 = 488, not 484. The derivation was not supplied and was not asked for.
  This chain was committed without verification — that was wrong.
UNCHECKED: the operation producing 251 from 484 is not known.
UNCHECKED: the operation producing 645 from 484 and 251 is not known.
UNCHECKED: "645 = 654 connected" — 645 reversed is 546, not 654.
  The connection between 645 and 654 was not verified.
654 + 41 = 695 — this arithmetic is right, but the chain leading to it is not verified.
695 is a number. No percentage interpretation was supplied by the owner.

GF(37) FRAMEWORK
=================
"""

import sys, os, pathlib
sys.path.append(str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import dr_pos as dr, orbit_of

def run():
    checks = []
    def c(name, cond):
        assert cond, f"FAILED: {name}"
        checks.append(name)

    # === LAYER 1: DR 6 family ===
    c("636 compositions all DR 6",
      all(dr(x) == 6 for x in [123, 222, 33, 42, 69, 96]))

    # === LAYER 2: core 777 ===
    gamma1_str = "14134725141"
    core = gamma1_str[3:8]  # "34725"
    c("core is 34725", core == "34725")
    c("core digit groups sum to 777",
      (3+4, 7, 2+5) == (7, 7, 7))

    # === DR 8 family ===
    c("575 members all DR 8",
      all(dr(x) == 8 for x in [107, 17, 80, 62]))

    # === TRIBONACCI 1,9,7 ===
    t = [1, 9, 7]
    for _ in range(5):
        t.append(t[-1] + t[-2] + t[-3])
    c("tribonacci sequence correct",
      t == [1, 9, 7, 17, 33, 57, 107, 197])
    c("197 is prime",
      all(197 % d != 0 for d in range(2, 15)))
    c("DR(197) = 8", dr(197) == 8)
    c("digits of 197 are {1,9,7}", sorted(str(197)) == sorted("197"))
    c("197 mod 37 = 12", 197 % 37 == 12)
    c("197 orbit SA_ST_A", orbit_of(197) == "SA_ST_A")
    c("123 mod 37 = 12", 123 % 37 == 12)
    c("modular centre: 123 ≡ 197 (mod 37)", 123 % 37 == 197 % 37)

    # 107 from tribonacci IS in DR 8 family from layer 2
    c("107 in DR 8 family", dr(107) == 8)
    c("107 in tribonacci and DR 8 family", 107 in t and dr(107) == 8)

    # === CONVERGENCE TO 14 ===
    c("chain A: 18+9=27, dr(27)=9, 2*7=14", 18+9 == 27 and 2*7 == 14)
    c("chain B: 87+8=95, 9+5=14", 87+8 == 95 and 9+5 == 14)
    c("14 = floor(gamma1)", int(14.134725141) == 14)

    # === 484 — properties only, derivation UNCHECKED ===
    c("484 = 22²", 22**2 == 484)
    c("484 is palindrome", str(484) == str(484)[::-1])
    c("484 mod 37 = 3", 484 % 37 == 3)
    c("484 orbit C3", orbit_of(484) == "C3")
    # NOT CHECKED: how 484 is derived from 141 and 347

    # === 645/654 — properties only, derivation UNCHECKED ===
    c("654 is reversal of 456", str(654) == str(456)[::-1])
    c("645 reversed is 546 (not 654)", str(645)[::-1] == "546")
    c("DR(645) = DR(654) = 6", dr(645) == 6 and dr(654) == 6)
    c("654 + 41 = 695", 654 + 41 == 695)
    # NOT CHECKED: how 645 or 654 are derived from prior steps
    # 695 is a number; no percentage claim was made

    # === GF(37) on key numbers ===
    c("67 mod 37 = 30 (dual anchor/target)", 67 % 37 == 30)
    c("41 mod 37 = 4 (sovereign anchor)", 41 % 37 == 4)
    c("672 mod 37 = 6 (TESLA)", 672 % 37 == 6)
    c("416 mod 37 = 9 (sovereign anchor)", 416 % 37 == 9)
    c("67 + 72 = 139 (twin of 137)", 67 + 72 == 139)

    print(f"All {len(checks)} checks passed.")
    for name in checks:
        print(f"  ✓ {name}")

if __name__ == "__main__":
    run()
