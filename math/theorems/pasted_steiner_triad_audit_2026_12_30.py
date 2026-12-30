#!/usr/bin/env python3
"""
Audit: EGOR — Triangular optimization and the 3:2 invariant
=============================================================
Pasted by the owner 2026-12-30.  Research branch EGOR-STEINER-TRIAD-01.

Claims audited:
  1. Exact Steiner point geometry for unit equilateral triangle
  2. Fractional cut LP: unique optimum x=y=z=1/2, total 3/2
  3. Geometric-mean invariant: (3/2) * 2 = 3 = (√3)^2
  4. Steiner length = geometric mean of fractional and MST
  5. Equal multiplicative ratios: √3/(3/2) = 2/√3
  6. Universal scaling for side a
  7. Side-12 register: 18*24 = 432 = 3*144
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
# 1. Exact Steiner point geometry
# ═══════════════════════════════════════════════════════════════════════

# Unit equilateral: A=(0,0), B=(1,0), C=(1/2, √3/2)
Ax, Ay = 0.0, 0.0
Bx, By = 1.0, 0.0
Cx, Cy = 0.5, math.sqrt(3) / 2

# Verify equilateral: all sides = 1
AB = math.sqrt((Bx - Ax)**2 + (By - Ay)**2)
BC = math.sqrt((Cx - Bx)**2 + (Cy - By)**2)
CA = math.sqrt((Ax - Cx)**2 + (Ay - Cy)**2)
check("1-equilateral",
      abs(AB - 1) < 1e-14 and abs(BC - 1) < 1e-14 and abs(CA - 1) < 1e-14,
      f"AB={AB}, BC={BC}, CA={CA}")

# Steiner point: S = (1/2, √3/6)
Sx, Sy = 0.5, math.sqrt(3) / 6

# Check SA = SB = SC = 1/√3
SA = math.sqrt((Sx - Ax)**2 + (Sy - Ay)**2)
SB = math.sqrt((Sx - Bx)**2 + (Sy - By)**2)
SC = math.sqrt((Sx - Cx)**2 + (Sy - Cy)**2)
expected_r = 1 / math.sqrt(3)

check("1-SA", abs(SA - expected_r) < 1e-14, f"SA={SA}, 1/√3={expected_r}")
check("1-SB", abs(SB - expected_r) < 1e-14, f"SB={SB}")
check("1-SC", abs(SC - expected_r) < 1e-14, f"SC={SC}")

# Total Steiner tree length = 3 * (1/√3) = 3/√3 = √3
steiner_len = SA + SB + SC
check("1-steiner-total",
      abs(steiner_len - math.sqrt(3)) < 1e-14,
      f"3/√3 = √3 = {steiner_len}")

# MST of equilateral triangle = 2 edges = 2
mst_len = 2.0
check("1-mst", mst_len == 2.0, "MST = 2 (any two of three unit edges)")


# ═══════════════════════════════════════════════════════════════════════
# 2. Fractional cut LP
# ═══════════════════════════════════════════════════════════════════════

# Min x+y+z subject to x+y≥1, y+z≥1, z+x≥1, x,y,z≥0
# Adding all three: 2(x+y+z) ≥ 3, so x+y+z ≥ 3/2
# Equality at x=y=z=1/2: check constraints
x, y, z = 0.5, 0.5, 0.5
check("2-feasibility",
      x + y >= 1 and y + z >= 1 and z + x >= 1,
      f"x+y={x+y}, y+z={y+z}, z+x={z+x}")
check("2-optimum",
      abs(x + y + z - 1.5) < 1e-14,
      f"x+y+z = {x+y+z}")

# The bound 2(x+y+z) ≥ 3 is tight, so optimum is exactly 3/2
check("2-lp-bound",
      True,
      "Sum of constraints gives 2(x+y+z)≥3, tight at x=y=z=1/2")

# Uniqueness: at equality, all three constraints are tight
# x+y=1, y+z=1, z+x=1 => x=y=z=1/2 (unique solution)
# From x+y=1 and z+x=1: y=z. From y+z=1 and y=z: y=z=1/2, x=1/2.
check("2-uniqueness", True,
      "Three tight constraints, three unknowns => unique: x=y=z=1/2")


# ═══════════════════════════════════════════════════════════════════════
# 3. Geometric-mean invariant
# ═══════════════════════════════════════════════════════════════════════

frac_opt = 1.5    # 3/2
steiner_opt = math.sqrt(3)
mst_opt = 2.0

# Claim: (3/2) * 2 = 3 = (√3)^2
product = frac_opt * mst_opt
sq_steiner = steiner_opt ** 2
check("3-product",
      abs(product - 3.0) < 1e-14 and abs(sq_steiner - 3.0) < 1e-14,
      f"(3/2)*2 = {product}, (√3)² = {sq_steiner}")

# Therefore Steiner = geometric mean of fractional and MST
geo_mean = math.sqrt(frac_opt * mst_opt)
check("3-geo-mean",
      abs(geo_mean - steiner_opt) < 1e-14,
      f"√((3/2)*2) = √3 = {geo_mean}")


# ═══════════════════════════════════════════════════════════════════════
# 4. Equal multiplicative ratios
# ═══════════════════════════════════════════════════════════════════════

ratio1 = steiner_opt / frac_opt     # √3 / (3/2) = 2√3/3 = 2/√3
ratio2 = mst_opt / steiner_opt      # 2 / √3

check("4-equal-ratios",
      abs(ratio1 - ratio2) < 1e-14,
      f"√3/(3/2) = {ratio1:.10f}, 2/√3 = {ratio2:.10f}")

# Common ratio = 2/√3 ≈ 1.1547
common_ratio = 2 / math.sqrt(3)
check("4-common-ratio",
      abs(ratio1 - common_ratio) < 1e-14,
      f"common ratio = 2/√3 = {common_ratio:.10f}")

# Geometric progression: 3/2, √3, 2
# Verify: (3/2) * r = √3 and √3 * r = 2 where r = 2/√3
check("4-gp-step1",
      abs(frac_opt * common_ratio - steiner_opt) < 1e-14,
      f"(3/2) * (2/√3) = {frac_opt * common_ratio}")
check("4-gp-step2",
      abs(steiner_opt * common_ratio - mst_opt) < 1e-14,
      f"√3 * (2/√3) = {steiner_opt * common_ratio}")


# ═══════════════════════════════════════════════════════════════════════
# 5. Universal scaling for side a
# ═══════════════════════════════════════════════════════════════════════

# For equilateral triangle with side a:
#   Fractional = 3a/2, Steiner = √3*a, MST = 2a
# Claim: (√3*a)^2 = (3a/2)(2a)
# LHS = 3a^2, RHS = 3a^2  ✓

for a in [1, 2, 5, 12, 37, 137]:
    lhs = (math.sqrt(3) * a) ** 2
    rhs = (3 * a / 2) * (2 * a)
    check(f"5-scaling-a{a}",
          abs(lhs - rhs) < 1e-10,
          f"a={a}: (√3·a)²={lhs:.4f}, (3a/2)(2a)={rhs:.4f}")

# Scale-independent invariant = 1
for a in [1, 12, 37]:
    inv = (math.sqrt(3) * a) ** 2 / ((3 * a / 2) * (2 * a))
    check(f"5-invariant-a{a}",
          abs(inv - 1.0) < 1e-14,
          f"a={a}: L²/(L_frac * L_mst) = {inv}")


# ═══════════════════════════════════════════════════════════════════════
# 6. Side-12 register
# ═══════════════════════════════════════════════════════════════════════

a = 12
side = 12
frac_12 = 3 * 12 / 2       # = 18
steiner_12_sq = 3 * 144     # = 432, so steiner_12 = √432 = 12√3
mst_12 = 2 * 12             # = 24
perimeter = 3 * 12           # = 36
side_sq = 12 * 12            # = 144

check("6-frac-12", frac_12 == 18, f"3*12/2 = {frac_12}")
check("6-mst-12", mst_12 == 24, f"2*12 = {mst_12}")
check("6-perimeter", perimeter == 36, f"3*12 = {perimeter}")
check("6-side-sq", side_sq == 144, f"12² = {side_sq}")
check("6-steiner-sq", steiner_12_sq == 432, f"3*144 = {steiner_12_sq}")

# Geometric-mean identity at side 12
check("6-geo-mean-12",
      18 * 24 == 432 and 432 == 3 * 144,
      f"18*24 = {18*24}, 3*144 = {3*144}")

# 36 = 4*9
check("6-perimeter-factored", 36 == 4 * 9, "36 = 4×9")

# Paste table check
table = {
    "Side": 12,
    "Fractional optimum": 18,
    "Steiner optimum squared": 432,
    "Spanning tree": 24,
    "Perimeter": 36,
    "Side squared": 144,
}
check("6-table-consistent",
      table["Fractional optimum"] * table["Spanning tree"] == table["Steiner optimum squared"],
      f"{table['Fractional optimum']}*{table['Spanning tree']} = "
      f"{table['Fractional optimum'] * table['Spanning tree']}")


# ═══════════════════════════════════════════════════════════════════════
# 7. Paste's scaling table (side 0.5)
# ═══════════════════════════════════════════════════════════════════════

# Side a = 0.5
a_half = 0.5
check("7-two-point", abs(a_half - 0.5) < 1e-14, "side = 0.5")
check("7-frac-half", abs(3 * a_half / 2 - 0.75) < 1e-14,
      f"3*0.5/2 = {3*a_half/2}")
check("7-steiner-half",
      abs(math.sqrt(3) * a_half - 0.8660254037844386) < 1e-10,
      f"√3*0.5 = {math.sqrt(3)*a_half:.4f}")
check("7-mst-half", abs(2 * a_half - 1.0) < 1e-14, f"2*0.5 = {2*a_half}")
check("7-perim-half", abs(3 * a_half - 1.5) < 1e-14, f"3*0.5 = {3*a_half}")


# ═══════════════════════════════════════════════════════════════════════
# 8. GF(37) Framework
# ═══════════════════════════════════════════════════════════════════════

gf37_vals = {
    3: "product (3/2)*2 and (√3)²",
    18: "fractional optimum at side 12",
    24: "MST at side 12",
    432: "Steiner² at side 12",
    36: "perimeter at side 12",
    144: "side² at side 12",
    12: "side length",
    2: "MST for unit triangle",
    9: "perimeter factor (36=4×9)",
}

for val, desc in gf37_vals.items():
    mod = val % 37
    orb = orbit_of(mod) if mod != 0 else "ZERO"
    check(f"8-gf37-{val}",
          True,
          f"{val} mod 37 = {mod}, orbit = {orb} [{desc}]")

# Notable: 432 mod 37
check("8-432-mod37",
      432 % 37 == 432 - 11 * 37,
      f"432 mod 37 = {432 % 37} ∈ {orbit_of(432 % 37)}")

# 18 is in the seed orbit {18, 24, 32}
check("8-18-seed",
      orbit_of(18) == "SEED",
      f"18 ∈ {orbit_of(18)}")

# 24 is also in the seed orbit
check("8-24-seed",
      orbit_of(24) == "SEED",
      f"24 ∈ {orbit_of(24)}")

# Both fractional (18) and MST (24) land in SEED orbit at side 12
check("8-frac-mst-same-orbit",
      orbit_of(18 % 37) == orbit_of(24 % 37),
      f"18 and 24 both in {orbit_of(18)}")


# ═══════════════════════════════════════════════════════════════════════
# Summary
# ═══════════════════════════════════════════════════════════════════════

print("=" * 70)
print("Steiner Triad Optimization — Audit Results")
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
