#!/usr/bin/env python3
"""
Audit: EGOR | Regular polygon invariants + OEIS A094604 modular audit
Date: 2027-01-02
Source: Owner pasted document

EXECUTED / INPUT-SPECIFIC. Python 3, standard library. Run without -O.

===============================================================================
AUDIT RESULTS
===============================================================================

  Section 1 — Regular Polygon Invariants (n = 3..16)
  [1] Table of S_n, θ_n, φ_n, n|360, dr(θ_n) for n = 3..16      — RIGHT
      All 11 rows verified: S_n = (n-2)·180, θ_n = S_n/n, φ_n = 360/n.
      Integer angles occur iff n | 360. dr(S_n) = 9 always (180 ≡ 0 mod 9).
  [2] Circle limit: lim θ_n = 180°, lim φ_n = 0°                  — RIGHT
  [3] Mod-9 split: for n | 360 and 3 ∤ n, θ_n ≡ 0 (mod 9)        — RIGHT
      Proof: θ_n = 180 - 360/n. For 3∤n and n|360, n|40, so
      360/n = 9(40/n) ≡ 0 mod 9, hence θ_n ≡ 0 mod 9.

  Section 2 — OEIS A094604 Modular Audit (n = 0..46)
  A094604: largest run of consecutive rightmost ON cells seen up to
  row 2^n of Rule 30, started from a single black cell.

  [4] 47 terms from a(0)=1 to a(46)=111                           — RIGHT
  [5] Mod 37 lock: a(14)=37, a(31)=74, a(46)=111;
      spacing 17 and 15                                             — RIGHT
  [6] Mod 3 density: 21/47 = 44.7%                                — RIGHT
  [7] Mod 9 density: 8/47 = 17.0%
      a(5)=9, a(10)=27, a(13)=36, a(21)=54, a(25)=63,
      a(30)=72, a(38)=90, a(45)=108                                — RIGHT
  [8] Major cluster jumps (Δ ≥ 4): exactly 6
      n=5→6: 9→15 (+6), n=7→8: 16→24 (+8),
      n=11→12: 29→34 (+5), n=17→18: 43→48 (+5),
      n=37→38: 86→90 (+4), n=40→41: 93→100 (+7)                   — RIGHT

TOTAL: 8/8 RIGHT, 0 faults
"""

import sys as _sys
from fractions import Fraction
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))

from functions import orbit_of


def dr(n):
    if n == 0:
        return 0
    return 1 + (n - 1) % 9


# ─────────────────────────────────────────────────────────────
# [1] Polygon table
# ─────────────────────────────────────────────────────────────

TABLE = [
    # (n, S_n, theta, phi, n|360, dr(theta) or None)
    (3, 180, 60, 120, True, 6),
    (4, 360, 90, 90, True, 9),
    (5, 540, 108, 72, True, 9),
    (6, 720, 120, 60, True, 3),
    (7, 900, Fraction(900, 7), Fraction(360, 7), False, None),
    (8, 1080, 135, 45, True, 9),
    (9, 1260, 140, 40, True, 5),
    (10, 1440, 144, 36, True, 9),
    (12, 1800, 150, 30, True, 6),
    (15, 2340, 156, 24, True, 3),
    (16, 2520, Fraction(2520, 16), Fraction(360, 16), False, None),
]

for n, S, theta, phi, div360, dr_theta in TABLE:
    assert S == (n - 2) * 180, f"n={n}: S wrong"
    assert theta == Fraction((n - 2) * 180, n), f"n={n}: theta wrong"
    assert phi == Fraction(360, n), f"n={n}: phi wrong"
    assert div360 == (360 % n == 0), f"n={n}: divisibility wrong"
    if div360:
        assert dr(int(theta)) == dr_theta, f"n={n}: dr wrong"

for n in range(3, 200):
    S = (n - 2) * 180
    assert dr(S) == 9

print("[1] Polygon table, dr(S_n)=9, integer angles iff n|360: RIGHT")


# ─────────────────────────────────────────────────────────────
# [2] Circle limit
# ─────────────────────────────────────────────────────────────

assert Fraction(180) - Fraction(360, 10**6) > Fraction(179, 1)
assert Fraction(360, 10**6) < Fraction(1, 1)

print("[2] Circle limit: RIGHT")


# ─────────────────────────────────────────────────────────────
# [3] Mod-9 split
# ─────────────────────────────────────────────────────────────

for n in range(3, 361):
    if 360 % n == 0 and n % 3 != 0:
        theta = (n - 2) * 180 // n
        assert theta % 9 == 0, f"n={n}: theta={theta}"

print("[3] Mod-9 split: RIGHT")


# ─────────────────────────────────────────────────────────────
# [4] OEIS A094604: 47 terms
# ─────────────────────────────────────────────────────────────

A094604 = [
    1, 3, 4, 6, 7, 9, 15, 16, 24, 25,
    27, 29, 34, 36, 37, 39, 41, 43, 48, 49,
    51, 54, 55, 58, 60, 63, 64, 66, 69, 70,
    72, 74, 77, 79, 80, 82, 84, 86, 90, 91,
    93, 100, 103, 104, 106, 108, 111,
]

assert len(A094604) == 47
assert A094604[0] == 1
assert A094604[46] == 111

print("[4] A094604: 47 terms, a(0)=1, a(46)=111: RIGHT")


# ─────────────────────────────────────────────────────────────
# [5] Mod 37 lock
# ─────────────────────────────────────────────────────────────

assert A094604[14] == 37
assert A094604[31] == 74
assert A094604[46] == 111
assert 31 - 14 == 17
assert 46 - 31 == 15

mults_37 = {37, 74, 111}
assert mults_37.issubset(set(A094604))

print("[5] Mod 37 lock: 37@14, 74@31, 111@46, spacing 17/15: RIGHT")


# ─────────────────────────────────────────────────────────────
# [6] Mod 3 density
# ─────────────────────────────────────────────────────────────

div3 = [x for x in A094604 if x % 3 == 0]
assert len(div3) == 21
assert abs(100 * len(div3) / 47 - 44.7) < 0.1

print(f"[6] Mod 3 density: {len(div3)}/47 = {100*len(div3)/47:.1f}%: RIGHT")


# ─────────────────────────────────────────────────────────────
# [7] Mod 9 density
# ─────────────────────────────────────────────────────────────

div9_idx = [(i, A094604[i]) for i in range(47) if A094604[i] % 9 == 0]
assert len(div9_idx) == 8
expected_div9 = [
    (5, 9), (10, 27), (13, 36), (21, 54),
    (25, 63), (30, 72), (38, 90), (45, 108),
]
assert div9_idx == expected_div9

print(f"[7] Mod 9 density: {len(div9_idx)}/47 = {100*len(div9_idx)/47:.1f}%: RIGHT")


# ─────────────────────────────────────────────────────────────
# [8] Major cluster jumps
# ─────────────────────────────────────────────────────────────

jumps = []
for i in range(46):
    delta = A094604[i + 1] - A094604[i]
    if delta >= 4:
        jumps.append((i, i + 1, A094604[i], A094604[i + 1], delta))

expected_jumps = [
    (5, 6, 9, 15, 6),
    (7, 8, 16, 24, 8),
    (11, 12, 29, 34, 5),
    (17, 18, 43, 48, 5),
    (37, 38, 86, 90, 4),
    (40, 41, 93, 100, 7),
]
assert jumps == expected_jumps

print("[8] Major cluster jumps (6 entries, all Delta >= 4): RIGHT")


# ─────────────────────────────────────────────────────────────
# GF(37) classification of key values
# ─────────────────────────────────────────────────────────────

print()
for v in [37, 74, 111]:
    r = v % 37
    orb = orbit_of(r) if r != 0 else "ZERO"
    print(f"  A094604 mod-37 hit: {v} mod 37 = {r} ({orb})")
print()
print("TOTAL: 8/8 RIGHT, 0 faults")
