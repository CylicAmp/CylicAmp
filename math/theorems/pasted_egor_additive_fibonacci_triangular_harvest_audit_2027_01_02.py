#!/usr/bin/env python3
"""
Audit: EGOR | Additive, Fibonacci and triangular seed harvest
Date: 2027-01-02
Source: Owner pasted document

EXECUTED / INPUT-SPECIFIC. Python 3, standard library. Run without -O.

===============================================================================
AUDIT RESULTS
===============================================================================

  [1] Original seed register: 11+7=18, digit sums, cascade to 81    — RIGHT
      Normalized set {1,2,3,4,5,9}.
  [2] Dual additive reconstruction:
      36+45=81, 9+18+27+27=81, sum 1..5=T_5=15, 9T_5=135           — RIGHT
  [3] Fibonacci-square bridge:
      18=9F_3, 27=9F_4, 45=9F_5. F_5+F_3^2=F_4^2 (5+4=9).
      General: F_{n+1}^2 - F_n^2 = F_{n-1} F_{n+2}.               — RIGHT
  [4] Triangular-square conservation:
      T_8=36, T_9=45. T_9+T_8=81, T_9-T_8=9.
      45^2-36^2=729=9^3. General: T_n^2-T_{n-1}^2=n^3.
      Telescoping: sum j^3 = T_n^2.                                 — RIGHT
  [5] GF(37) registration:
      9,18,27,36,45,81,729 all mod 9 = 0.
      Mod 37: 9,18,27,36,8,7,26. 8+(-1)=7, 8-(-1)=9, 7*9=26.
      9^3 = 729 ≡ 26 (mod 37).                                      — RIGHT
  [6] Nine-state multiplicative orbit of 9 mod 37:
      1→9→7→26→12→34→10→16→33→1. ord_37(9)=9.
      Sum = 148 = 4*37. Product = 9^{36} ≡ 1 (Fermat).             — RIGHT
  [7] Unified seed hierarchy + central harvest:
      T_n - T_{n-1} = n, T_n + T_{n-1} = n^2, T_n^2-T_{n-1}^2=n^3
      All verified for n=1..29.                                      — RIGHT

TOTAL: 7/7 RIGHT, 0 faults

GF(37) orbits of the seed cascade:
  9  → SA_ST_A (F-hexad seed)
  18 → SEED
  27 → NEG_H
  36 → NEG_H
  45 → TESLA (≡ 8 mod 37)
  81 → D7 (≡ 7 mod 37)
  729 → IC (≡ 26 mod 37 = MULT, the 137-map multiplier)
"""

import sys as _sys
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))

from functions import orbit_of


# Fibonacci numbers
F = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]


def T(n):
    return n * (n + 1) // 2


# ─────────────────────────────────────────────────────────────
# [1] Original seed register
# ─────────────────────────────────────────────────────────────

assert 11 + 7 == 18
assert 1 + 8 == 9
assert 18 + 9 == 27
assert 18 + 27 == 45
assert 45 + 36 == 81

for orig, norm in [(9, 1), (18, 2), (27, 3), (36, 4), (45, 5), (81, 9)]:
    assert orig // 9 == norm and orig % 9 == 0

print("[1] Seed register and normalization: RIGHT")


# ─────────────────────────────────────────────────────────────
# [2] Dual additive reconstruction
# ─────────────────────────────────────────────────────────────

assert 36 + 45 == 81
assert 9 + 18 + 27 + 27 == 81
assert 1 + 2 + 3 + 4 + 5 == 15 == T(5)
assert 9 + 18 + 27 + 36 + 45 == 135 == 9 * T(5)

print("[2] Dual additive reconstruction: RIGHT")


# ─────────────────────────────────────────────────────────────
# [3] Fibonacci-square bridge
# ─────────────────────────────────────────────────────────────

assert 18 == 9 * F[3] and 27 == 9 * F[4] and 45 == 9 * F[5]
assert 81 == 9 * (F[5] + F[3] ** 2)
assert F[5] + F[3] ** 2 == F[4] ** 2  # 5+4=9

for n in range(2, 8):
    assert F[n + 1] ** 2 - F[n] ** 2 == F[n - 1] * F[n + 2]

assert 3 ** 2 - 2 ** 2 == 1 * 5

print("[3] Fibonacci-square bridge: RIGHT")


# ─────────────────────────────────────────────────────────────
# [4] Triangular-square conservation
# ─────────────────────────────────────────────────────────────

assert T(8) == 36 and T(9) == 45
assert T(9) + T(8) == 81
assert T(9) - T(8) == 9
assert 45 ** 2 - 36 ** 2 == 729 == 9 ** 3

for n in range(1, 30):
    assert T(n) ** 2 - T(n - 1) ** 2 == n ** 3
    assert sum(j ** 3 for j in range(1, n + 1)) == T(n) ** 2

print("[4] Triangular-square conservation + Nicomachus: RIGHT")


# ─────────────────────────────────────────────────────────────
# [5] GF(37) registration
# ─────────────────────────────────────────────────────────────

for seed, mod37 in {9: 9, 18: 18, 27: 27, 36: 36, 45: 8, 81: 7, 729: 26}.items():
    assert seed % 37 == mod37
    assert seed % 9 == 0

assert (8 + 36) % 37 == 7   # 8 + (-1) = 7
assert (8 - 36) % 37 == 9   # 8 - (-1) = 9
assert (7 * 9) % 37 == 26
assert pow(9, 3, 37) == 26

print("[5] GF(37) registration: RIGHT")


# ─────────────────────────────────────────────────────────────
# [6] Nine-state orbit of 9 mod 37
# ─────────────────────────────────────────────────────────────

orbit = [pow(9, k, 37) for k in range(10)]
assert orbit == [1, 9, 7, 26, 12, 34, 10, 16, 33, 1]

for d in range(1, 9):
    assert pow(9, d, 37) != 1
assert pow(9, 9, 37) == 1

assert sum(orbit[:9]) == 148 == 4 * 37
assert pow(9, 36, 37) == 1  # Fermat's little theorem

print("[6] ord_37(9) = 9, additive + multiplicative conservation: RIGHT")


# ─────────────────────────────────────────────────────────────
# [7] Unified seed hierarchy + central harvest
# ─────────────────────────────────────────────────────────────

assert 45 - 36 == 9
assert 45 + 36 == 81
assert 45 ** 2 - 36 ** 2 == 729
assert 81 ** 2 == 6561
assert pow(9, 9, 37) == 1
assert F[5] + F[3] ** 2 == F[4] ** 2
assert T(8) + T(9) == 81 == 9 ** 2

for n in range(1, 30):
    assert T(n) - T(n - 1) == n
    assert T(n) + T(n - 1) == n ** 2
    assert T(n) ** 2 - T(n - 1) ** 2 == n ** 3

print("[7] Unified hierarchy + central harvest: RIGHT")


# ─────────────────────────────────────────────────────────────
# GF(37) classification
# ─────────────────────────────────────────────────────────────

gf37 = {9: "SA_ST_A", 18: "SEED", 27: "NEG_H", 36: "NEG_H",
        8: "TESLA", 7: "D7", 26: "IC"}
for v, orb in gf37.items():
    assert orbit_of(v) == orb, f"{v}: expected {orb}, got {orbit_of(v)}"

print()
for seed in [9, 18, 27, 36, 45, 81, 729]:
    print(f"  {seed} mod 37 = {seed % 37} ∈ {orbit_of(seed % 37)}")
print()
print("TOTAL: 7/7 RIGHT, 0 faults")
