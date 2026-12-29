# CLASS: AUDIT
"""
Audit of pasted independent mathematical audit: regular polygon invariants (n=3..16)
and OEIS A094604 modular analysis (n=0..46), 2026-12-29.

Section 1: Regular polygon interior angle sums, digital roots, mod-9 splitting by
3-adic valuation of n.

Section 2: OEIS A094604 (largest consecutive rightmost black cells in Rule 30 rows,
a(n)=b(2^n) where b=A094603). Mod-37 locks, density claims, cluster jumps.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from functions import orbit_of
from math import gcd
from fractions import Fraction

def dr(n):
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def v3(n):
    """3-adic valuation of n."""
    if n == 0:
        return float("inf")
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c

# ========================================================================
# Section 1: Regular Polygon Invariants
# ========================================================================

# --- Claim: S_n = (n-2)*180 is divisible by 9 for all n >= 3, and dr(S_n) = 9 ---
assert 180 == 20 * 9                                                       # "180 = 20 * 9"
for n in range(3, 200):
    S = (n - 2) * 180
    assert S % 9 == 0, (n, S)
    assert dr(S) == 9, (n, S, dr(S))

# --- Claim: theta_n = 180 - 360/n is integer iff n | 360 ---
divisors_360 = sorted(d for d in range(1, 361) if 360 % d == 0)
for n in range(3, 200):
    theta = Fraction(180) - Fraction(360, n)
    is_integer = theta.denominator == 1
    divides = (360 % n == 0)
    assert is_integer == divides, (n, theta, is_integer, divides)

# --- Mod-9 split by v_3(n) for divisors of 360 with n >= 3 ---
# 360 = 2^3 * 3^2 * 5, so v_3(360) = 2
assert 360 == 8 * 9 * 5
assert v3(360) == 2

for n in divisors_360:
    if n < 3:
        continue
    phi = 360 // n                                                          # exterior angle
    theta = 180 - phi                                                       # interior angle
    v = v3(n)
    if v == 0:
        # Both factors of 3 remain in phi: 9 | phi, so theta ≡ 0 (mod 9), dr = 9
        assert phi % 9 == 0, (n, phi)
        assert theta % 9 == 0, (n, theta)
        assert dr(theta) == 9, (n, theta, dr(theta))
    elif v == 1:
        # One factor cancels: 3 || phi, so dr(theta) in {3, 6}
        assert phi % 3 == 0 and phi % 9 != 0, (n, phi)
        assert dr(theta) in (3, 6), (n, theta, dr(theta))
    elif v == 2:
        # Both cancel: 3 does not divide phi, so dr(theta) not in {3, 6, 9}
        assert phi % 3 != 0, (n, phi)
        assert dr(theta) not in (3, 6, 9), (n, theta, dr(theta))

# --- Specific category examples from the paste ---
# v_3 = 0: n = 4, 5, 8, 10 (and 20, 40)
for n in [4, 5, 8, 10, 20, 40]:
    assert v3(n) == 0, (n, v3(n))
    assert 360 % n == 0, n
    theta = 180 - 360 // n
    assert dr(theta) == 9, (n, theta, dr(theta))

# v_3 = 1: n = 3, 6, 12, 15
for n in [3, 6, 12, 15]:
    assert v3(n) == 1, (n, v3(n))
    assert 360 % n == 0, n
    theta = 180 - 360 // n
    assert dr(theta) in (3, 6), (n, theta, dr(theta))

# v_3 = 2: n = 9
assert v3(9) == 2
assert 360 % 9 == 0
theta_9 = 180 - 360 // 9
assert theta_9 == 140
assert dr(140) == 5
assert dr(140) not in (3, 6, 9)

# --- Specific angle values for n = 3..16 ---
EXACT = {
    3:  (180, 60, 120),    # S, theta, phi
    4:  (360, 90, 90),
    5:  (540, 108, 72),
    6:  (720, 120, 60),
    8:  (1080, 135, 45),
    9:  (1260, 140, 40),
    10: (1440, 144, 36),
    12: (1800, 150, 30),
    15: (2340, 156, 24),
}
for n, (exp_S, exp_theta, exp_phi) in EXACT.items():
    S = (n - 2) * 180
    theta = 180 - 360 // n
    phi = 360 // n
    assert S == exp_S, (n, S, exp_S)
    assert theta == exp_theta, (n, theta, exp_theta)
    assert phi == exp_phi, (n, phi, exp_phi)

# Non-integer angle cases from the paste
# n = 7: theta ≈ 128.5714
theta_7 = Fraction(180) - Fraction(360, 7)
assert theta_7 == Fraction(900, 7)
assert abs(float(theta_7) - 128.5714) < 0.001

# n = 11: S = 1620, theta ≈ 147.2727, phi ≈ 32.7273
assert (11 - 2) * 180 == 1620
theta_11 = Fraction(180) - Fraction(360, 11)
assert abs(float(theta_11) - 147.2727) < 0.001
phi_11 = Fraction(360, 11)
assert abs(float(phi_11) - 32.7273) < 0.001

# n = 13: S = 1980, theta ≈ 152.3077, phi ≈ 27.6923
assert (13 - 2) * 180 == 1980
theta_13 = Fraction(180) - Fraction(360, 13)
assert abs(float(theta_13) - 152.3077) < 0.001
phi_13 = Fraction(360, 13)
assert abs(float(phi_13) - 27.6923) < 0.001

# n = 14: S = 2160, theta ≈ 154.2857, phi ≈ 25.7143
assert (14 - 2) * 180 == 2160
theta_14 = Fraction(180) - Fraction(360, 14)
assert abs(float(theta_14) - 154.2857) < 0.001

# n = 16: S = 2520, theta = 157.5 (exact half-integer, non-integer)
assert (16 - 2) * 180 == 2520
theta_16 = Fraction(180) - Fraction(360, 16)
assert theta_16 == Fraction(315, 2)
assert float(theta_16) == 157.5
assert 360 % 16 != 0                                                       # 16 does not divide 360

# ========================================================================
# Section 2: OEIS A094604 Modular Audit
# ========================================================================

# A094604: largest number of consecutive rightmost black cells in Rule 30 rows,
# a(n) = b(2^n) where b = A094603.  Terms from OEIS (Eric Rowland, 2004).
A094604 = [
    1, 3, 4, 6, 7, 9, 15, 16, 24, 25, 27, 29, 34, 36, 37, 39, 41, 43,
    48, 49, 51, 54, 55, 58, 60, 63, 64, 66, 69, 70, 72, 74, 77, 79, 80,
    82, 84, 86, 90, 91, 93, 100, 103, 104, 106, 108, 111, 112, 114, 119,
    120, 122, 124, 127, 128, 133, 135, 137
]
assert len(A094604) == 58                                                   # a(0)..a(57)

# --- Paste covers n = 0..46, so a(46) = 111 ---
assert A094604[46] == 111                                                   # "upper bound a(46) = 111" -- RIGHT

# --- "Total span: 46 - 14 = 32" ---
assert 46 - 14 == 32                                                        # arithmetic right
assert A094604[14] == 37                                                    # a(14) = 37 (first mult of 37)

# --- "Three exact multiples of 37 up to 111" ---
mults_37 = [x for x in range(37, 112, 37)]
assert mults_37 == [37, 74, 111]                                            # RIGHT

# Which indices hold them in A094604[0:47]?
seq47 = A094604[:47]
idx_37 = [i for i, v in enumerate(seq47) if v % 37 == 0]
assert 37 in seq47 and 74 in seq47 and 111 in seq47
assert seq47.index(37) == 14
assert seq47.index(74) == 31
assert seq47.index(111) == 46
# So the three multiples of 37 sit at indices 14, 31, 46 with gaps 17, 15.

# --- Mod 3 density: "21/47 = 44.7%" ---
mod3_hits = [v for v in seq47 if v % 3 == 0]
assert len(mod3_hits) == 21, len(mod3_hits)                                 # RIGHT
pct3 = 21 / 47 * 100
assert abs(pct3 - 44.6808) < 0.001                                         # 44.68...% ≈ 44.7% RIGHT

# --- Mod 9 density: "8/47 = 17.0%" ---
mod9_hits = [v for v in seq47 if v % 9 == 0]
assert len(mod9_hits) == 8, (len(mod9_hits), mod9_hits)                     # RIGHT
pct9 = 8 / 47 * 100
assert abs(pct9 - 17.0212) < 0.001                                         # 17.02...% ≈ 17.0% RIGHT

# --- "Every listed [mod 9] term is {9,27,36,54,63,72,90,108}" ---
assert sorted(mod9_hits) == [9, 27, 36, 54, 63, 72, 90, 108]               # RIGHT
assert mod9_hits == [9 * k for k in [1, 3, 4, 6, 7, 8, 10, 12]]           # "9 × {1,3,4,6,7,8,10,12}" RIGHT

# --- "Missing multiples of 9 below 111 are 18, 45, 81, 99" ---
all_m9 = list(range(9, 111, 9))                                            # 9, 18, ..., 108
missing_m9 = sorted(set(all_m9) - set(seq47))
assert missing_m9 == [18, 45, 81, 99]                                      # RIGHT

# --- Major cluster jumps (Δa(n) >= 4) ---
JUMPS_CLAIMED = [
    (5, 6, 6),    # a(5)=9 -> a(6)=15, delta=6
    (7, 8, 8),    # a(7)=16 -> a(8)=24, delta=8
    (11, 12, 5),  # a(11)=29 -> a(12)=34, delta=5
    (17, 18, 5),  # a(17)=43 -> a(18)=48, delta=5
    (37, 38, 4),  # a(37)=86 -> a(38)=90, delta=4
    (40, 41, 7),  # a(40)=93 -> a(41)=100, delta=7
]
for n1, n2, delta in JUMPS_CLAIMED:
    actual_delta = seq47[n2] - seq47[n1]
    assert actual_delta == delta, (n1, n2, seq47[n1], seq47[n2], actual_delta, delta)
    assert delta >= 4                                                       # all are >=4 jumps

# Check that these are ALL the jumps >= 4 in a(0..46)
all_jumps_ge4 = [(i, i + 1, seq47[i + 1] - seq47[i])
                 for i in range(len(seq47) - 1) if seq47[i + 1] - seq47[i] >= 4]
claimed_set = {(n1, n2) for n1, n2, _ in JUMPS_CLAIMED}
actual_set = {(n1, n2) for n1, n2, _ in all_jumps_ge4}
# The paste lists these as the major jumps; check if any are missing
MISSED_JUMPS = actual_set - claimed_set

# --- Boundary observation: a(5)=9 on +6 boundary, a(38)=90 on +4 boundary ---
assert seq47[5] == 9 and seq47[5] % 9 == 0                                 # a(5)=9 is a multiple of 9
assert seq47[6] - seq47[5] == 6                                            # +6 jump starts at a(5)=9
assert seq47[38] == 90 and seq47[38] % 9 == 0                              # a(38)=90 is a multiple of 9
assert seq47[37] == 86                                                      # a(37)=86
assert seq47[38] - seq47[37] == 4                                          # +4 jump 37->38

# --- "a(14)=37 lock lands immediately after a(13)=36 (a +1 step from 36→37)" ---
assert seq47[13] == 36
assert seq47[14] == 37
assert seq47[14] - seq47[13] == 1                                          # +1 step RIGHT

# ========================================================================
# GF(37) Framework
# ========================================================================

# Key numbers from the polygon section
# dr values of integer interior angles for divisors of 360 in 3..16
DR_TABLE = {}
for n in [3, 4, 5, 6, 8, 9, 10, 12, 15]:
    theta = 180 - 360 // n
    DR_TABLE[n] = (theta, dr(theta), theta % 37, orbit_of(theta % 37))

# Key polygon angles mod 37
assert 60 % 37 == 23;  assert orbit_of(23) == "TESLA"
assert 90 % 37 == 16;  assert orbit_of(16) == "SA_ST_A"
assert 108 % 37 == 34;  assert orbit_of(34) == "D7"
assert 120 % 37 == 9;   assert orbit_of(9) == "SA_ST_A"
assert 135 % 37 == 24;  assert orbit_of(24) == "SEED"
assert 140 % 37 == 29;  assert orbit_of(29) == "C9"
assert 144 % 37 == 33;  assert orbit_of(33) == "D7"
assert 150 % 37 == 2;   assert orbit_of(2) == "DARK_A"
assert 156 % 37 == 8;   assert orbit_of(8) == "TESLA"
assert 180 % 37 == 32;  assert orbit_of(32) == "SEED"

# Key numbers from A094604 section
assert 111 % 37 == 0  # a(46) = 111 = 3 * 37
assert orbit_of(111 % 37) == "SEAM"
assert 37 % 37 == 0   # a(14) = 37
assert 74 % 37 == 0   # a(31) = 74 = 2 * 37

# Sequence density: 21 mod-3 hits out of 47 terms
assert 21 % 37 == 21;  assert orbit_of(21) == "SA_ST_B"
assert 47 % 37 == 10;  assert orbit_of(10) == "IC"

# 8 mod-9 hits out of 47 terms
assert 8 % 37 == 8;    assert orbit_of(8) == "TESLA"

# The 6 jump magnitudes through GF(37)
JUMP_DELTAS = {4: "C3", 5: "CAS_EXT", 6: "TESLA", 7: "D7", 8: "TESLA"}
for delta in [6, 8, 5, 5, 4, 7]:
    assert orbit_of(delta % 37) == JUMP_DELTAS[delta], (delta, orbit_of(delta % 37))

# 360 and its factorization through GF(37)
assert 360 % 37 == 27;  assert orbit_of(27) == "NEG_H"
assert 9 % 37 == 9;     assert orbit_of(9) == "SA_ST_A"
assert 20 % 37 == 20;   assert orbit_of(20) == "DARK_A"
assert 180 % 37 == 32;  assert orbit_of(32) == "SEED"

# The exterior angle 360/n for integer cases: n | 360
# phi values: 120, 90, 72, 60, 45, 40, 36, 30, 24
ext_angles = [120, 90, 72, 60, 45, 40, 36, 30, 24]
ext_orbits = [orbit_of(phi % 37) for phi in ext_angles]

print("=== SECTION 1: Regular Polygon Invariants ===")
print("RIGHT: S_n = (n-2)*180 is divisible by 9 for all n >= 3, dr(S_n) = 9")
print("RIGHT: theta_n integer iff n | 360")
print("RIGHT: 180 = 20 * 9")
print("RIGHT: mod-9 split by v_3(n): v3=0 -> dr=9, v3=1 -> dr in {3,6}, v3=2 -> dr not in {3,6,9}")
print("RIGHT: v3=0 examples: n = 4, 5, 8, 10, 20, 40")
print("RIGHT: v3=1 examples: n = 3, 6, 12, 15")
print("RIGHT: v3=2 example: n = 9, theta=140, dr=5")
print("RIGHT: missing rows n = 11, 13, 14 (none divide 360) -- angles verified")
print()
print("Interior angles mod 37:")
for n, (theta, d, r37, orb) in sorted(DR_TABLE.items()):
    print(f"  n={n:2d}: theta={theta:3d}, dr={d}, theta mod 37 = {r37:2d} ({orb})")
print()

print("=== SECTION 2: OEIS A094604 ===")
print("A094604: largest consecutive rightmost black cells in Rule 30, a(n)=b(2^n)")
print(f"RIGHT: a(46) = 111")
print(f"RIGHT: total span 46 - 14 = 32")
print(f"RIGHT: 3 exact multiples of 37 up to 111: {mults_37}")
print(f"  indices in seq: a(14)=37, a(31)=74, a(46)=111")
print(f"RIGHT: mod-3 density: {len(mod3_hits)}/47 = {pct3:.1f}%")
print(f"RIGHT: mod-9 density: {len(mod9_hits)}/47 = {pct9:.1f}%")
print(f"RIGHT: mod-9 terms: {sorted(mod9_hits)} = 9 * {{1,3,4,6,7,8,10,12}}")
print(f"RIGHT: missing multiples of 9 below 111: {missing_m9}")
print(f"RIGHT: all 6 claimed jumps >= 4 verified")
if MISSED_JUMPS:
    print(f"NOTE: {len(MISSED_JUMPS)} additional jump(s) >= 4 not listed in paste: {sorted(MISSED_JUMPS)}")
else:
    print("  (and these are exactly all jumps >= 4 in the range)")
print(f"RIGHT: a(5)=9 on +6 boundary, a(38)=90 on +4 boundary")
print(f"RIGHT: a(13)=36 -> a(14)=37 is +1 step")
print()
print(f"GF(37): a(46)=111 -> 111 mod 37 = 0 (SEAM)")
print(f"GF(37): 360 mod 37 = 27 (NEG_H), 180 mod 37 = 32 (SEED)")
print(f"GF(37): mod-3 count 21 -> orbit SA_ST_B, mod-9 count 8 -> orbit TESLA")
print()
print("All assertions passed.")
