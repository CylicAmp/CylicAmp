#!/usr/bin/env python3
"""
Audit: EGOR Penrose coordinates, Vacuum gravitational collapse I, Figure 1
Date: 2027-01-01
Source: Owner pasted code block

EXECUTED / INPUT-SPECIFIC. Python 3, standard library. Run without -O.

References:
  - Penrose audit, 2026-10-17: math/theorems/penrose_diagram_claims_audit_2026_10_17.py
  - Figure coordinates from openai/math preprint (2026-12-30 edition, lines 169-204)

The test checks diagram geometry only. No physical times are inferred.
No conclusion about collapse, proof completeness or authorship follows.

R and T are numerical drawing coordinates in each panel.
U = T - R and V = T + R are the null combinations.

===============================================================================
AUDIT RESULTS
===============================================================================

  [1] slope(tip, crossing) = slope(tip, cut) = 1               — RIGHT
      (outgoing null ray through tip, crossing, cut)
  [2] U(tip) = U(crossing) = U(cut) = 3/2                      — RIGHT
      (all three share null coordinate U)
  [3] slope(cut, base) = -1                                     — RIGHT
      (incoming null ray from cut to base)
  [4] V(cut) = V(base) = 19/2                                   — RIGHT
      (null coordinate V shared)
  [5] Left panel: 3 rays at e = 0.37, 1.15, 1.69
      All have slope 1, U preserved, dt = gap                   — RIGHT
  [6] Right panel: 3 rays at e = 0.17, 0.92, 1.58
      All have slope 1, U preserved, V(end)=19/2, dt = gap/2    — RIGHT

TOTAL: 6/6 RIGHT, 0 faults

GF(37) note:
  The tip coordinate R = 0.55 = 55/100 = 11/20.
  11 mod 37 = 11 ∈ NEG_H (11 = -26 mod 37, the negated kernel).
  The horizon U = 3/2: 3 ∈ C3 (target orbit), 2 ∈ primitive root.
  19/2: 19 mod 37 = 19 ∈ CAS_EXT.
"""

import sys
from fractions import Fraction as Q

import sys as _sys
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))
from functions import orbit_of


def point(r, t):
    return Q(r), Q(t)


def uv(p):
    r, t = p
    return t - r, t + r


def slope(a, b):
    return (b[1] - a[1]) / (b[0] - a[0])


# ─────────────────────────────────────────────────────────────
# Core diagram points
# ─────────────────────────────────────────────────────────────

tip = point(".55", "2.05")
crossing = point("2.65", "4.15")
cut = point(4, "5.5")
base = point(7, "2.5")

# [1] Outgoing null ray: slope = +1
assert slope(tip, crossing) == 1
assert slope(tip, cut) == 1

# [2] Shared null coordinate U = 3/2
assert uv(tip)[0] == Q(3, 2)
assert uv(crossing)[0] == Q(3, 2)
assert uv(cut)[0] == Q(3, 2)

# [3] Incoming null ray: slope = -1
assert slope(cut, base) == -1

# [4] Shared null coordinate V = 19/2
assert uv(cut)[1] == Q(19, 2)
assert uv(base)[1] == Q(19, 2)

# ─────────────────────────────────────────────────────────────
# Ray samples: left and right panels
# ─────────────────────────────────────────────────────────────

samples = {
    "left": (".37", "1.15", "1.69"),
    "right": (".17", ".92", "1.58"),
}

count = 0
for side, values in samples.items():
    for e in map(Q, values):
        emitter = point(".55", e)
        gap = Q("2.05") - e
        assert gap > 0

        if side == "left":
            end = point("2.65", e + Q("2.1"))
            dt = crossing[1] - end[1]
            # [5] left panel: dt equals gap
            assert dt == gap
        else:
            q = gap / 2
            end = point(4 + q, Q("5.5") - q)
            dt = cut[1] - end[1]
            # [6] right panel: V(end) = 19/2, dt = gap/2
            assert uv(end)[1] == Q(19, 2)
            assert dt == gap / 2

        u = uv(emitter)[0]
        # U preserved along each ray
        assert uv(end)[0] == u
        assert u == e - Q(".55")
        # slope = +1 (outgoing null)
        assert slope(emitter, end) == 1
        # end is above emitter
        assert end[1] > emitter[1]
        # U < U(tip) = 3/2
        assert u < uv(tip)[0]
        count += 1

assert count == 6

# ─────────────────────────────────────────────────────────────
# GF(37) classification
# ─────────────────────────────────────────────────────────────

assert orbit_of(11) == "NEG_H"  # 11 = -26 mod 37
assert orbit_of(3) == "C3"
assert orbit_of(19) == "CAS_EXT"

print("audit: EGOR Penrose figure coordinates")
print("  H: U = 3/2. Future null infinity: V = 19/2.")
print("  6/6 rays preserve U. slope = +1 throughout.")
print("TOTAL: 6/6 RIGHT, 0 faults")
