# CLASS: AUDIT
"""
EGOR Domino Regeneration II audit.
Higher-order branching from A=637 active, I=2265 inactive, N=2902 total rules.

Branch populations via Vandermonde: sum C(A,j)*C(I,k-j) = C(N,k).
All six orders verified exactly.

Triple decomposition: 98.95% of order-3 combinations include inactive rules.
A*A*A, A*A*I, A*I*I, I*I*I all verified.

Witness polynomial P_x(z) = (1+z)^W(x): [z^k]P_x(z) = C(W,k).
For W=12: generations 1-6 verified (12, 66, 220, 495, 792, 924).

Gram spectral correspondence: G_R = MM^T and G_E = M^T*M share nonzero spectra (SVD).
M dimensions 2902 x 5664 = 16,436,928 entries. G_R = 2902^2 = 8,421,604 entries.

GF(37): A*A*A and I*I*I both map to CAS_EXT (mod 37 = 19).
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr

from math import comb

A = 637
I = 2265
N = A + I
assert N == 2902

# --- Branch populations through order 6 ---
assert comb(N, 1) == 2902
assert comb(N, 2) == 4209351
assert comb(N, 3) == 4069039300
assert comb(N, 4) == 2949036232675
assert comb(N, 5) == 1709261400458430
assert comb(N, 6) == 825288379521345285

# --- Vandermonde identity holds for each order ---
for k in range(1, 7):
    vandermonde = sum(comb(A, j) * comb(I, k - j) for j in range(k + 1))
    assert vandermonde == comb(N, k), f"Vandermonde failed at order {k}"

# --- Triple decomposition ---
aaa = comb(A, 3)
aai = comb(A, 2) * comb(I, 1)
aii = comb(A, 1) * comb(I, 2)
iii = comb(I, 3)

assert aaa == 42876470
assert aai == 458811990
assert aii == 1633255260
assert iii == 1934095580
assert aaa + aai + aii + iii == comb(N, 3)

# 98.95% contain at least one inactive
with_inactive = aai + aii + iii
pct = with_inactive / comb(N, 3) * 100
assert abs(pct - 98.95) < 0.01

# --- Witness polynomial W=12 ---
W = 12
assert comb(W, 1) == 12
assert comb(W, 2) == 66
assert comb(W, 3) == 220
assert comb(W, 4) == 495
assert comb(W, 5) == 792
assert comb(W, 6) == 924

# --- Gram matrix dimensions ---
assert 2902 * 5664 == 16436928
assert 2902 ** 2 == 8421604

# --- GF(37) framework ---
# A*A*A and I*I*I both map to CAS_EXT
assert 42876470 % 37 == 19
assert 1934095580 % 37 == 19
assert orbit_of(42876470) == "CAS_EXT"
assert orbit_of(1934095580) == "CAS_EXT"

# Branch orders through GF(37)
assert orbit_of(4209351) == "SA_ST_A"    # order 2
assert orbit_of(4069039300) == "CAS_EXT" # order 3
assert orbit_of(2949036232675) == "D7"   # order 4

# Incidence and Gram
assert orbit_of(16436928) == "NEG_H"
assert orbit_of(8421604) == "D7"

# Witness generations
assert orbit_of(924) == "NEG_H"   # gen 6
assert orbit_of(792) == "DARK_A"  # gen 5
assert orbit_of(495) == "C9"      # gen 4

# DR analysis
assert dr(42876470) == 2   # A^3
assert dr(1934095580) == 8  # I^3
# 2 + 8 = 10, DR(10) = 1
assert dr(dr(42876470) + dr(1934095580)) == 1

# 495 = 5 * 99 = 5 * 9 * 11, mod 37 = 14 (C9)
assert 495 % 37 == 14
assert orbit_of(495) == "C9"

# 924 = 4 * 231 = 4 * 3 * 7 * 11, mod 37 = 36 (NEG_H)
assert 924 % 37 == 36
assert orbit_of(924) == "NEG_H"

print("EGOR Domino Regeneration II audit: all assertions passed")
print(f"Branch populations orders 1-6: all verified (Vandermonde)")
print(f"Triple decomposition: {pct:.2f}% with inactive (98.95%)")
print(f"Witness polynomial W=12: generations 1-6 verified")
print(f"A^3 and I^3 both CAS_EXT (mod 37 = 19)")
print(f"Gram: 16,436,928 incidence entries, 8,421,604 Gram entries")
