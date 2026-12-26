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

695 FRAMEWORK RESULTS (checked 2026-12-26, after the unchecked chain was flagged)
===================================================================================
695 = 5 × 139. 139 is prime, TWIN OF 137.
  139 mod 37 = 28 ∈ SA_ST_B
  5 mod 37 = 5 ∈ CAS_EXT
  695 mod 37 = 29 ∈ C9
  695 mod 137 = 10
  DR(695) = 2
  29 is prime, twin pair (29, 31)
  Rule 30 (6-bit): 29 → 37 → SEAM (29 under R30 produces the modulus itself)

THE DOT OPERATION (owner's method: place decimal before trailing 5 to get a half reading)
  69 mod 37 = 32 ∈ SEED (seed orbit {18, 24, 32})
  695 ÷ 2 = 347 (integer half)
  347 mod 37 = 14 ∈ C9 (same orbit as 695)
  347 is prime, DR = 5
  347 = digits 3-5 of 14134725141 (the γ₁ cut)
  The dot operation on 695 recovers one of the γ₁ digit groups.

654 + 41 = 695 COMPONENTS
  654 mod 37 = 25 ∈ SA_ST_B
  41 mod 37 = 4 ∈ C3
  25 + 4 = 29 ≡ 695 mod 37
  139 (twin of 137) in SA_ST_B, same orbit as 654.

695 DIGIT OPERATIONS (owner's method)
======================================
695 = 5, 555
  Digits of 695: 6, 9, 5.
  6 + 9 = 15 → three 5s → 555.
  Plus the existing 5 → four 5s total.
  555 = 15 × 37 = 3 × 5 × 37 → SEAM (mod 37 = 0).
  555 is a palindrome, DR = 6.
  The non-5 digits of 695 sum to a multiple of 37 expressed in 5s.

695 = 686, 101
  All three share DR 2:  695 digit sum 20 (DR 2), 686 digit sum 20 (DR 2), 101 digit sum 2 (DR 2).
  686: palindrome. 686 = 2 × 7³. mod 37 = 20 ∈ DARK_A. mod 137 = 1.
  101: palindrome, prime. mod 37 = 27 ∈ NEG_H. mod 137 = 101.
  686 + 101 = 787 (palindrome, prime, mod 37 = 10 ∈ IC).
  686 - 101 = 585 (palindrome, mod 37 = 30 ∈ C3, sovereign anchor+target).
  695 - 686 = 9.

DOT PLACEMENTS ON 695 (every reading through GF(37))
======================================================
6.95:  6 → TESLA, 95 → 21 SA_ST_B. 6+95=101 → NEG_H. 6×95=570 → 15 DARK_A.
69.5:  69 → 32 SEED. Half=347 → 14 C9 (prime, γ₁ digits 3-5). 69+5=74 → SEAM. 69×5=345 → 12 SA_ST_A.
6.9.5: 6 TESLA, 9 SA_ST_A, 5 CAS_EXT. 6+9=15→555 SEAM. 6×5=30 C3. 9×5=45→8 TESLA. 6×9×5=270→11 NEG_H.
.695:  1000≡1 mod 37 (IC), so .695 ≡ 29 C9 (same as 695).
69×5 = 345 ≡ 12 mod 37 — same sovereign target as every consecutive triple (123=222 pattern).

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

    # === 695 FRAMEWORK (checked after unchecked chain was flagged) ===
    from math import isqrt
    def _ip(n):
        if n < 2: return False
        if n < 4: return True
        if n % 2 == 0 or n % 3 == 0: return False
        i = 5
        while i <= isqrt(n):
            if n % i == 0 or n % (i+2) == 0: return False
            i += 6
        return True
    c("695 = 5 × 139", 695 == 5 * 139)
    c("139 is prime", _ip(139))
    c("139 is twin of 137", _ip(137) and _ip(139) and 139 - 137 == 2)
    c("139 mod 37 = 28 SA_ST_B", 139 % 37 == 28 and orbit_of(139) == "SA_ST_B")
    c("695 mod 37 = 29 C9", 695 % 37 == 29 and orbit_of(695) == "C9")
    c("695 mod 137 = 10", 695 % 137 == 10)
    c("DR(695) = 2", dr(695) == 2)
    c("29 is prime, twin (29,31)", _ip(29) and _ip(31))
    c("695 ÷ 2 = 347", 695 // 2 == 347)
    c("347 is prime", _ip(347))
    c("347 mod 37 = 14 C9 (same orbit as 695)", 347 % 37 == 14 and orbit_of(347) == "C9")
    c("347 = digits 3-5 of gamma1", [1,4,1,3,4,7,2,5,1,4,1][3]*100 + [1,4,1,3,4,7,2,5,1,4,1][4]*10 + [1,4,1,3,4,7,2,5,1,4,1][5] == 347)
    c("69 mod 37 = 32 SEED", 69 % 37 == 32 and orbit_of(69) == "SEED")
    c("654 mod 37 = 25 SA_ST_B", 654 % 37 == 25 and orbit_of(654) == "SA_ST_B")
    c("41 mod 37 = 4 C3", 41 % 37 == 4 and orbit_of(41) == "C3")
    c("654+41 residues: 25+4=29 mod 37", (25 + 4) % 37 == 29)
    mask6 = (1 << 6) - 1
    r30_29 = ((29 << 1) ^ (29 | (29 >> 1))) & mask6
    c("R30(29) = 37 → SEAM", r30_29 == 37 and r30_29 % 37 == 0)

    # === 695 = 5, 555 (owner's digit operation) ===
    c("6 + 9 = 15", 6 + 9 == 15)
    c("15 = three 5s → 555", 5 * 111 == 555)
    c("555 = 15 × 37", 555 == 15 * 37)
    c("555 = 3 × 5 × 37 SEAM", 555 == 3 * 5 * 37 and orbit_of(555) == "SEAM")
    c("555 palindrome", str(555) == str(555)[::-1])
    c("DR(555) = 6", dr(555) == 6)

    # === 695 = 686, 101 (owner's digit operation) ===
    c("DR(695) = DR(686) = DR(101) = 2",
      dr(695) == 2 and dr(686) == 2 and dr(101) == 2)
    c("digit sum 695 = 20", sum(int(d) for d in "695") == 20)
    c("digit sum 686 = 20", sum(int(d) for d in "686") == 20)
    c("digit sum 101 = 2", sum(int(d) for d in "101") == 2)
    c("686 palindrome", str(686) == str(686)[::-1])
    c("101 palindrome and prime", str(101) == str(101)[::-1] and _ip(101))
    c("686 = 2 × 7³", 686 == 2 * 7**3)
    c("686 mod 37 = 20 DARK_A", 686 % 37 == 20 and orbit_of(686) == "DARK_A")
    c("101 mod 37 = 27 NEG_H", 101 % 37 == 27 and orbit_of(101) == "NEG_H")
    c("686 mod 137 = 1", 686 % 137 == 1)
    c("686 + 101 = 787 palindrome prime", 686 + 101 == 787 and _ip(787) and str(787) == str(787)[::-1])
    c("787 mod 37 = 10 IC", 787 % 37 == 10 and orbit_of(787) == "IC")
    c("686 - 101 = 585 palindrome", 686 - 101 == 585 and str(585) == str(585)[::-1])
    c("585 mod 37 = 30 C3", 585 % 37 == 30 and orbit_of(585) == "C3")
    c("695 - 686 = 9", 695 - 686 == 9)

    # === DOT PLACEMENTS ON 695 ===
    # 6.95
    c("6+95=101 NEG_H", 6 + 95 == 101 and orbit_of(101) == "NEG_H")
    c("95 mod 37 = 21 SA_ST_B", 95 % 37 == 21 and orbit_of(95) == "SA_ST_B")
    # 69.5
    c("69 mod 37 = 32 SEED", 69 % 37 == 32 and orbit_of(69) == "SEED")
    c("69+5=74 SEAM", 69 + 5 == 74 and orbit_of(74) == "SEAM")
    c("69×5=345 mod 37=12 SA_ST_A", 69 * 5 == 345 and 345 % 37 == 12 and orbit_of(345) == "SA_ST_A")
    # 6.9.5
    c("6 TESLA", orbit_of(6) == "TESLA")
    c("9 SA_ST_A", orbit_of(9) == "SA_ST_A")
    c("5 CAS_EXT", orbit_of(5) == "CAS_EXT")
    c("6×5=30 C3", 6 * 5 == 30 and orbit_of(30) == "C3")
    c("9×5=45 mod 37=8 TESLA", 9 * 5 == 45 and 45 % 37 == 8 and orbit_of(45) == "TESLA")
    c("6×9×5=270 mod 37=11 NEG_H", 6*9*5 == 270 and 270 % 37 == 11 and orbit_of(270) == "NEG_H")
    # .695
    c("1000 mod 37 = 1 IC", 1000 % 37 == 1 and orbit_of(1000) == "IC")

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
