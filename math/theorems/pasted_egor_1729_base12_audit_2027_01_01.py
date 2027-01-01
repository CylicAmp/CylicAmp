#!/usr/bin/env python3
"""
Audit: EGOR 1729 Base-12 Verification — fifth-power exclusion.
================================================================
Pasted by the owner 2026-12-31 (verification document with corrections).

The document verifies a report that 1729² cannot be a fifth power,
using base-12 digit sums and modular arithmetic. Three corrections
are noted by the document itself (dr domain, non-unit notation,
halving vs denominator).

Key results:
1. 1729 = 12³ + 1 = (1001)₁₂, s₁₂(1729) = 2.
2. 1729² = 2989441 = (1002001)₁₂, s₁₂(1729²) = 4.
3. For any b ≥ 3: (b³+1)² = b⁶+2b³+1 = (1002001)_b, s_b = 4.
4. {n³ mod 9} = {0,1,8}. dr(n³) ∈ {1,8,9} for n > 0. dr(0³) = 0.
5. {n⁵ mod 11} = {0,1,10}. Since 4 ∉ {0,1,10}, no fifth power ≡ 4 mod 11.
6. 1729 ≡ 2 mod 11 → 1729² ≡ 4 mod 11 → NOT a fifth power.
7. 12 ≡ 1 mod 11 → s₁₂(N) ≡ N mod 11 (base-12 digit sum preserves mod 11).
8. Halving ramp: Σ 2⁻ᵏ (k=1..6) = 63/64. Denominator cycle (2,4,8,7,5,1)
   mod 9 is the power cycle, NOT the halving cycle (5,7,8,4,2,1).
9. Non-units mod 9: {0,3,6}, not {3,6,9} (9≡0 mod 9).

Three corrections the document itself states:
  (a) DR claim must restrict to n > 0 (dr(0³) = 0 ∉ {1,8,9}).
  (b) Non-units: {0,3,6} not {3,6,9}.
  (c) Denominator cycle ≠ modular-halving cycle.
No additional faults found.

Repo connections:
  - 1729 mod 37 = 27 (NEG_H): the negation partner of 10
  - 2989441 mod 37 = 26 (IC): the 137-map multiplier
  - 63 mod 37 = 26 (IC), 64 mod 37 = 27 (NEG_H): (63,64) ↔ (IC,NEG_H)
  - 12 mod 37 = 12 (SA_ST_A)
  - ord₉(2) = 6 = φ(9): 2 generates (Z/9Z)* — same as ord₃₇(2) = 36 = φ(37)
"""

import sys as _sys
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))
from functions import orbit_of
from fractions import Fraction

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
# 1. Base-12 representations
# ═══════════════════════════════════════════════════════════════════════════

check("B1-1729", 1729 == 12**3 + 1)
check("B1-taxicab1", 1729 == 1**3 + 12**3)
check("B1-taxicab2", 1729 == 9**3 + 10**3)

d12 = to_base(1729, 12)
check("B1-base12", d12 == [1, 0, 0, 1], f"(1001)₁₂, got {d12}")
check("B1-s12", sum(d12) == 2, "s₁₂(1729) = 2")

sq = 1729**2
check("B1-sq", sq == 2989441)
d12sq = to_base(sq, 12)
check("B1-sq-base12", d12sq == [1, 0, 0, 2, 0, 0, 1], f"(1002001)₁₂")
check("B1-s12-sq", sum(d12sq) == 4, "s₁₂(1729²) = 4")

check("B1-expand", (12**3 + 1)**2 == 12**6 + 2*12**3 + 1)

for b in range(3, 20):
    N = b**3 + 1
    Nsq = N**2
    digits = to_base(Nsq, b)
    check(f"B1-general-{b}", sum(digits) == 4,
          f"s_{b}(({b}³+1)²) = {sum(digits)}")
    check(f"B1-nocarry-{b}", all(d < b for d in digits))


# ═══════════════════════════════════════════════════════════════════════════
# 2. Cubes mod 9 and digital roots
# ═══════════════════════════════════════════════════════════════════════════

cube_res = sorted(set(pow(n, 3, 9) for n in range(9)))
check("C2-residues", cube_res == [0, 1, 8])
check("C2-not-4", 4 not in cube_res, "no cube ≡ 4 mod 9")

cube_drs = sorted(set(dr(n**3) for n in range(1, 1000)))
check("C2-dr-positive", cube_drs == [1, 8, 9])
check("C2-dr-zero", dr(0**3) == 0, "dr(0³) = 0 ∉ {1,8,9}")

for r in [-1, 0, 1]:
    check(f"C2-binomial-{r}", pow(r, 3) % 9 == {-1: 8, 0: 0, 1: 1}[r])


# ═══════════════════════════════════════════════════════════════════════════
# 3. Fifth powers mod 11
# ═══════════════════════════════════════════════════════════════════════════

fifth_res = sorted(set(pow(n, 5, 11) for n in range(11)))
check("F3-residues", fifth_res == [0, 1, 10])
check("F3-not-4", 4 not in fifth_res, "no fifth power ≡ 4 mod 11")

for n in range(1, 11):
    check(f"F3-euler-{n}", pow(n, 10, 11) == 1, "Fermat little theorem")
    check(f"F3-pm1-{n}", pow(n, 5, 11) in {1, 10}, "n⁵ ≡ ±1 mod 11")

check("F3-12mod11", 12 % 11 == 1, "12 ≡ 1 mod 11")

for N in [1729, 2989441, 100, 12**6]:
    d = to_base(N, 12)
    check(f"F3-digitsum-{N}", sum(d) % 11 == N % 11,
          "s₁₂(N) ≡ N mod 11")


# ═══════════════════════════════════════════════════════════════════════════
# 4. Halving ramp and power cycle
# ═══════════════════════════════════════════════════════════════════════════

ramp = sum(Fraction(1, 2**k) for k in range(1, 7))
check("H4-sum", ramp == Fraction(63, 64))
check("H4-alt", ramp == 1 - Fraction(1, 64))

denom_cycle = [pow(2, k, 9) for k in range(1, 7)]
check("H4-denom", denom_cycle == [2, 4, 8, 7, 5, 1])

inv2 = pow(2, -1, 9)
check("H4-inv2", inv2 == 5, "2⁻¹ ≡ 5 mod 9")

halving_cycle = [pow(inv2, k, 9) for k in range(1, 7)]
check("H4-halving", halving_cycle == [5, 7, 8, 4, 2, 1])

check("H4-distinct", denom_cycle != halving_cycle,
      "denominator cycle ≠ halving cycle")

check("H4-ord", all(pow(2, k, 9) != 1 for k in range(1, 6)) and pow(2, 6, 9) == 1,
      "ord₉(2) = 6")
check("H4-phi", 6 == 9 - 9 // 3, "φ(9) = 9 − 3 = 6")

units = sorted(n for n in range(1, 9) if n % 3 != 0)
check("H4-units", units == [1, 2, 4, 5, 7, 8])
check("H4-nonunits", sorted(n for n in range(9) if n % 3 == 0) == [0, 3, 6])


# ═══════════════════════════════════════════════════════════════════════════
# 5. The exclusion: 1729² is not a fifth power
# ═══════════════════════════════════════════════════════════════════════════

check("E5-1729mod9", 1729 % 9 == 1)
check("E5-sqmod9", 1729**2 % 9 == 1)
check("E5-dr1729", dr(1729) == 1)
check("E5-drsq", dr(1729**2) == 1)

check("E5-1729mod11", 1729 % 11 == 2)
check("E5-sqmod11", 1729**2 % 11 == 4)
check("E5-obstruction", 4 not in {0, 1, 10},
      "4 ∉ {n⁵ mod 11} → 1729² is not a fifth power")

check("E5-s12-consistent",
      sum(to_base(1729, 12)) % 11 == 1729 % 11 == 2 and
      sum(to_base(1729**2, 12)) % 11 == 1729**2 % 11 == 4)


# ═══════════════════════════════════════════════════════════════════════════
# 6. GF(37) framework
# ═══════════════════════════════════════════════════════════════════════════

gf37 = [
    (1729, 27, "NEG_H"), (2989441, 26, "IC"),
    (12, 12, "SA_ST_A"), (63, 26, "IC"), (64, 27, "NEG_H"),
    (11, 11, "NEG_H"), (1728, 26, "IC"),
]
for val, mod37, orb in gf37:
    check(f"G6-{val}", val % 37 == mod37)
    if mod37 > 0:
        check(f"G6-orb-{val}", orbit_of(mod37) == orb,
              f"{val} mod 37 = {mod37} ∈ {orb}")

check("G6-1729-ic", 1729**2 % 37 == 26, "1729² ≡ 26 (IC) — the 137-map multiplier")
check("G6-1728", 1728 == 12**3, "12³ = 1728 ≡ 26 (IC)")
check("G6-pair", (63 % 37, 64 % 37) == (26, 27), "(63,64) ↔ (IC,NEG_H)")


# ═══════════════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════════════

print(f"\n{'='*65}")
print(f"EGOR 1729 Base-12 Audit: {RIGHT}/{RIGHT} RIGHT")
print(f"{'='*65}")
print(f"  1729 = 12³+1 = (1001)₁₂, 1729² = (1002001)₁₂             — right")
print(f"  s₁₂(1729) = 2, s₁₂(1729²) = 4                            — right")
print(f"  s_b((b³+1)²) = 4 for all b ≥ 3 (no carries)              — right")
print(f"  {{n³ mod 9}} = {{0,1,8}}, dr(n³) ∈ {{1,8,9}} for n>0       — right")
print(f"  {{n⁵ mod 11}} = {{0,1,10}}, 4 ∉ set → obstruction          — right")
print(f"  1729 ≡ 2 mod 11, 1729² ≡ 4 mod 11 → not a fifth power   — right")
print(f"  Denominator (2,4,8,7,5,1) ≠ halving (5,7,8,4,2,1)        — right")
print(f"  Non-units mod 9: {{0,3,6}} not {{3,6,9}}                    — right")
print(f"  GF(37): 1729≡27(NEG_H) 1729²≡26(IC) 12³≡26(IC)          — right")
print(f"{'='*65}")
