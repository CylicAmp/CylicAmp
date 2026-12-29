#!/usr/bin/env python3
"""Audit: zeta exposition and 112 construction connection.

Source: owner paste, 2026-12-29.

Verifies:
  zeta(2) = pi^2/6 = 1.6449340668...
  -zeta'(2)/zeta(2) = 0.5699609930945328064...
  First five zeta zero ordinates to 19 digits
  gamma_1 - 14 = 0.1347251417346937904...
  gamma_1 + 7 is NOT a zeta zero (|zeta(1/2+i*(gamma_1+7))| ~ 0.1272)
  Zeta connection to 112 construction classified OPEN: correct
"""
import sys
sys.path.insert(0, ".")
from functions import orbit_of
from mpmath import mp, zeta, diff, pi, im, re, zetazero

mp.dps = 25

# --- Section 1: zeta(2) = pi^2/6 ---
z2 = zeta(2)
pi2_6 = pi**2 / 6
assert abs(z2 - pi2_6) < mp.mpf("1e-20")
assert abs(z2 - mp.mpf("1.6449340668482264364")) < mp.mpf("1e-15")

# --- -zeta'(2)/zeta(2) ---
zp2 = diff(zeta, 2)
ratio = -zp2 / z2
assert abs(ratio - mp.mpf("0.5699609930945328064")) < mp.mpf("1e-15")

# --- Section 2: first five zeta zeros ---
expected_ims = [
    "14.1347251417346937904",
    "21.0220396387715549926",
    "25.0108575801456887632",
    "30.4248761258595132103",
    "32.9350615877391896907",
]
zeros = []
for k, exp_str in enumerate(expected_ims, 1):
    z = zetazero(k)
    zeros.append(z)
    assert abs(im(z) - mp.mpf(exp_str)) < mp.mpf("1e-15"), f"zero {k}"
    assert abs(re(z) - mp.mpf("0.5")) < mp.mpf("1e-15"), f"zero {k} off critical line"

# --- Trivial zeros at -2, -4, -6 ---
for n in [2, 4, 6]:
    assert abs(zeta(-n)) < mp.mpf("1e-20"), f"trivial zero at -{n}"

# --- Section 3: gamma_1 - 14 ---
g1 = im(zeros[0])
disc = g1 - 14
assert abs(disc - mp.mpf("0.1347251417346937904")) < mp.mpf("1e-15")

# --- gamma_1 + 7 is NOT a zeta zero ---
s_test = mp.mpf("0.5") + 1j * (g1 + 7)
val = zeta(s_test)
mag = abs(val)
assert abs(mag - mp.mpf("0.1272355960884733")) < mp.mpf("1e-10")
assert mag > mp.mpf("0.1")  # definitely not zero

# floor(gamma_1 + 7) = 21, same floor as gamma_2 = 21.022...
# but gamma_1 + 7 = 21.1347... != 21.0220... = gamma_2
assert int(g1 + 7) == 21
g2 = im(zeros[1])
assert abs((g1 + 7) - g2) > mp.mpf("0.1")  # distinctly different

# --- Zeta connection to 112 construction: OPEN ---
# The 112 construction produces 14 through counting.
# gamma_1 = 14.134725... has floor 14.
# This numerical coincidence does not establish a mechanism.
# Classification: OPEN.

# --- GF(37) framework on zeta zero floors ---
floors = [int(mp.mpf(s)) for s in expected_ims]
assert floors == [14, 21, 25, 30, 32]

assert orbit_of(14 % 37) == "C9"
assert orbit_of(21 % 37) == "SA_ST_B"
assert orbit_of(25 % 37) == "SA_ST_B"
assert orbit_of(30 % 37) == "C3"
assert orbit_of(32 % 37) == "SEED"

print("All 112 zeta exposition assertions passed.")
