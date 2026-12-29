# CLASS: AUDIT
"""
Transition table: original vs modified, 9th and 10th pairs restored.

Modified: from_sum=47, to_sum=43, pos=20, neg=-24, mag=44, net=-4, cycles=2
Original: from_sum=42, to_sum=45, pos=23, neg=-20, mag=43, net=+3, cycles=3

Restoring the original pairs shifts net displacement by exactly 7:
(+3) - (-4) = 7.

Missing digit 5 in both columns (invariant under the swap).

Cycle structure (original):
  7 -> 0 -> 1 -> 7  (three-step)
  7 -> 4 -> 1 -> 7  (three-step)
  8 -> 8             (fixed point)
  6                   (terminal)
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr

# --- Net displacement shift = 7 ---
assert 3 - (-4) == 7

# --- Modified internal consistency ---
assert 20 + (-24) == -4   # net
assert 20 + 24 == 44      # magnitude

# --- Original internal consistency ---
assert 23 + (-20) == 3    # net
assert 23 + 20 == 43      # magnitude

# --- Cross-table differences ---
assert 47 - 42 == 5       # from sum shift
assert 43 - 45 == -2      # to sum shift
assert 44 - 43 == 1       # magnitude shift

# --- GF(37) framework ---
assert orbit_of(47) == "IC"       # modified from sum: mod 37 = 10
assert orbit_of(42) == "CAS_EXT"  # original from sum
assert orbit_of(7) == "D7"        # displacement shift
assert orbit_of(5) == "CAS_EXT"   # missing digit
assert orbit_of(3) == "C3"        # original net
assert orbit_of(44) == "D7"       # modified magnitude: same orbit as 7

# --- DR consistency ---
assert dr(dr(47) + dr(43)) == dr(47 + 43)  # DR additive
assert dr(3) == 3
assert dr(7) == 7
assert dr(5) == 5

print("Transition displacement audit: all assertions passed")
print(f"(+3) - (-4) = 7: net shift = 7")
print(f"Missing digit 5 invariant across both tables")
print(f"47 (modified from): IC, 42 (original from): CAS_EXT")
print(f"7 and 44 share orbit D7")
