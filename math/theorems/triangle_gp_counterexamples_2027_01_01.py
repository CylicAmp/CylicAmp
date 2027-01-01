#!/usr/bin/env python3
"""
Triangle geometric progression counterexamples.
================================================
Owner's claim (2027-01-01):
  "among nondegenerate triangles, the three lengths form a geometric
   progression exactly when the triangle is equilateral"

WRONG — 51 non-equilateral GP triangles exist with longest side ≤ 144.

The triangle inequality a+b > c with b² = ac (GP condition) requires
the common ratio r = b/a = c/b to satisfy 1 + r > r², i.e. r < φ
where φ = (1+√5)/2 ≈ 1.618. Any integer GP with 1 < r < φ works.

The two other claims in the same message are right:
  - 261,852 sorted triples with a+b ≥ c, longest side ≤ 144
  - 5,184 collinear triples (a+b = c), ratio (a+b)/c = 1 only there
"""

import sys as _sys
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))
from functions import orbit_of
from math import isqrt

RIGHT = 0

def check(tag, cond, detail=""):
    global RIGHT
    assert cond, f"WRONG: {tag} — {detail}"
    RIGHT += 1


# ═══════════════════════════════════════════════════════════════════════════
# 1. Enumeration counts
# ═══════════════════════════════════════════════════════════════════════════

N = 144
total = 0
triangle_ge = 0
triangle_gt = 0
collinear = 0

for c in range(1, N + 1):
    for b in range(1, c + 1):
        for a in range(1, b + 1):
            total += 1
            if a + b >= c:
                triangle_ge += 1
            if a + b > c:
                triangle_gt += 1
            if a + b == c:
                collinear += 1

check("E1-total", total == 508080, f"got {total}")
check("E1-ge", triangle_ge == 261852, f"got {triangle_ge}")
check("E1-gt", triangle_gt == 256668, f"got {triangle_gt}")
check("E1-collinear", collinear == 5184, f"got {collinear}")
check("E1-sum", triangle_gt + collinear == triangle_ge)


# ═══════════════════════════════════════════════════════════════════════════
# 2. Ratio (a+b)/c = 1 only on collinear triples
# ═══════════════════════════════════════════════════════════════════════════

ratio1_count = 0
for c in range(1, N + 1):
    for b in range(1, c + 1):
        for a in range(1, b + 1):
            if a + b >= c and a + b == c:
                ratio1_count += 1

check("R2-ratio1", ratio1_count == 5184)


# ═══════════════════════════════════════════════════════════════════════════
# 3. GP counterexamples — the claim is WRONG
# ═══════════════════════════════════════════════════════════════════════════

gp_nondegen = []
gp_equilateral = []
gp_non_equilateral = []

for c in range(1, N + 1):
    for b in range(1, c + 1):
        for a in range(1, b + 1):
            if a + b <= c:
                continue
            if b * b == a * c:
                gp_nondegen.append((a, b, c))
                if a == b == c:
                    gp_equilateral.append((a, b, c))
                else:
                    gp_non_equilateral.append((a, b, c))

check("GP3-total", len(gp_nondegen) == 195, f"got {len(gp_nondegen)}")
check("GP3-equilateral", len(gp_equilateral) == 144, f"got {len(gp_equilateral)}")
check("GP3-counterexamples", len(gp_non_equilateral) == 51,
      f"got {len(gp_non_equilateral)}")

check("GP3-claim-wrong", len(gp_non_equilateral) > 0,
      "GP does NOT imply equilateral")


# --- Verify each counterexample ---

for a, b, c in gp_non_equilateral:
    check(f"GP3-v-{a}_{b}_{c}",
          b * b == a * c and a + b > c and not (a == b == c),
          f"b²={b*b}, ac={a*c}")


# --- First counterexample in detail ---

a, b, c = 4, 6, 9
check("GP3-first", (a, b, c) == gp_non_equilateral[0])
check("GP3-gp", b * b == a * c, "6² = 36 = 4×9")
check("GP3-tri", a + b > c, "4+6 = 10 > 9")
check("GP3-ratio", b * 2 == a * 3, "ratio 3/2")


# ═══════════════════════════════════════════════════════════════════════════
# 4. The bound: ratio r < φ = (1+√5)/2
# ═══════════════════════════════════════════════════════════════════════════

phi = (1 + 5**0.5) / 2

for a, b, c in gp_non_equilateral:
    r = b / a
    check(f"PH4-{a}_{b}_{c}", 1 < r < phi,
          f"r = {r:.4f}, φ = {phi:.4f}")

distinct_ratios = sorted(set(b / a for a, b, c in gp_non_equilateral))
check("PH4-ratios", all(1 < r < phi for r in distinct_ratios))


# ═══════════════════════════════════════════════════════════════════════════
# 5. Classify the counterexamples by ratio
# ═══════════════════════════════════════════════════════════════════════════

from collections import Counter
from fractions import Fraction

ratio_counts = Counter()
for a, b, c in gp_non_equilateral:
    ratio_counts[Fraction(b, a)] += 1

for r, cnt in sorted(ratio_counts.items()):
    check(f"RC5-{r}", float(r) < phi)


# ═══════════════════════════════════════════════════════════════════════════
# 6. GF(37) framework
# ═══════════════════════════════════════════════════════════════════════════

gf37_vals = [
    (261852, 3, "C3"),
    (5184, 4, "C3"),
    (256668, 36, "NEG_H"),
    (144, 33, "D7"),
    (195, 10, "IC"),
    (51, 14, "C9"),
]

for val, mod37, orb in gf37_vals:
    check(f"GF6-{val}", val % 37 == mod37 and orbit_of(mod37) == orb,
          f"{val} mod 37 = {val % 37}")


# ═══════════════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════════════

print(f"\n{'='*70}")
print(f"Triangle GP Counterexamples: {RIGHT}/{RIGHT} RIGHT")
print(f"{'='*70}")
print(f"  Sorted triples a+b≥c, c≤144: 261,852                        — right")
print(f"  Collinear (a+b=c): 5,184, ratio=1 only there                 — right")
print(f"  GP iff equilateral:                                           — WRONG")
print(f"  51 non-equilateral GP triangles found (195 total GP, 144 eq)")
print(f"  Smallest: (4, 6, 9) — ratio 3/2, valid triangle")
print(f"  Bound: ratio r < φ = (1+√5)/2 ≈ 1.618 for triangle ineq")
print(f"{'='*70}")
print(f"\nAll 51 counterexamples:")
for a, b, c in gp_non_equilateral:
    r = Fraction(b, a)
    print(f"  ({a:3d}, {b:3d}, {c:3d})  ratio {r}  "
          f"mod 37: ({a%37},{b%37},{c%37})")
