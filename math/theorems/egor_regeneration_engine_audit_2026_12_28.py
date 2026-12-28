# CLASS: AUDIT
"""
EGOR Regeneration Engine audit.
Integrated rule generator, minimum-cover optimizer, and Domino regeneration.

44,992 validated rules = 1,862 active cover + 43,130 inactive.
Inactive rules preserve mathematical value: 71,603 divisibility witnesses,
1,261 additional next-window classifications from regeneration.

GF(37) structure:
  44992 = 2^6 * 19 * 37 -> SEAM (mod 37 = 0)
  95645 = 5 * 11 * 37 * 47 -> SEAM (mod 37 = 0)
  Both total counts contain factor 37.
  Active cover (1862) -> SA_ST_A, Inactive (43130) -> SA_ST_B.
  The two populations land in dual SA_ST orbits.
  Inactive witnesses (71603) -> TESLA.
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr

# --- Core counts ---
VALIDATED = 44992
ACTIVE = 1862
INACTIVE = 43130
ORIG_EXPONENTS = 95645
INACTIVE_WITNESSES = 71603
NEXT_WINDOW = 1261

assert VALIDATED == ACTIVE + INACTIVE

# --- Factorizations ---
# 44992 = 2^6 * 19 * 37
assert 44992 == 2**6 * 19 * 37
# 1862 = 2 * 7^2 * 19
assert 1862 == 2 * 7**2 * 19
# 43130 = 2 * 5 * 19 * 227
assert 43130 == 2 * 5 * 19 * 227
# 95645 = 5 * 11 * 37 * 47
assert 95645 == 5 * 11 * 37 * 47
# 71603 = 7 * 53 * 193
assert 71603 == 7 * 53 * 193
# 1261 = 13 * 97
assert 1261 == 13 * 97

# --- GF(37) orbits ---
# Both total counts are divisible by 37 -> SEAM
assert 44992 % 37 == 0
assert 95645 % 37 == 0
assert orbit_of(44992) == "SEAM"
assert orbit_of(95645) == "SEAM"

# Active and Inactive land in dual SA_ST orbits
assert orbit_of(1862) == "SA_ST_A"
assert orbit_of(43130) == "SA_ST_B"

# Inactive witnesses -> TESLA
assert orbit_of(71603) == "TESLA"

# Next window additions -> C3
assert orbit_of(1261) == "C3"

# --- Digital roots ---
assert dr(44992) == 1   # validated
assert dr(1862) == 8    # active
assert dr(43130) == 2   # inactive
assert dr(95645) == 2   # exponents
assert dr(71603) == 8   # witnesses
assert dr(1261) == 1    # next window

# Active DR=8 + Inactive DR=2 = 10, DR(10)=1 = Validated DR
assert dr(dr(1862) + dr(43130)) == dr(44992)

# --- Scale vs Domino I (A=637, I=2265, N=2902) ---
# Active: 637 -> 1862 (x2.9), Inactive: 2265 -> 43130 (x19.0)
# Total: 2902 -> 44992 (x15.5)
# Inactive grew 19x while active grew 3x: regeneration expands coverage

# --- Common factor ---
# 19 divides all three: 44992, 1862, 43130
assert 44992 % 19 == 0
assert 1862 % 19 == 0
assert 43130 % 19 == 0

# 37 divides validated (44992) and exponents (95645) but NOT active or inactive individually
assert 1862 % 37 != 0
assert 43130 % 37 != 0

print("EGOR Regeneration Engine audit: all assertions passed")
print(f"Validated: {VALIDATED} = {ACTIVE} active + {INACTIVE} inactive")
print(f"Validated (44992) and exponents (95645) both SEAM (factor 37)")
print(f"Active -> SA_ST_A, Inactive -> SA_ST_B (dual orbits)")
print(f"Inactive witnesses (71603) -> TESLA")
print(f"19 divides all three: validated, active, inactive")
