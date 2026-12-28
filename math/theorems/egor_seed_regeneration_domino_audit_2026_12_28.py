# CLASS: AUDIT
"""
EGOR seed regeneration / Domino Principle audit.
Contraction 2902 -> 637 optimizes the sieve; 2265 inactive rules remain.

Key structural finding:
- 637 = 7^2 * 13, mod 37 = 8 (TESLA, cascade base member)
- 2902 = 2 * 1451, mod 37 = 16 (SA_ST_A)
- 2265 = 3 * 5 * 151, mod 37 = 8 (TESLA) — same orbit as 637
- 48 minimum covers, mod 37 = 11 (NEG_H)
- 5664 unclassified, mod 37 = 3 (C3)

1451 is a twin prime (1451, 1453) and Sophie Germain (2*1451+1=2903 prime).
151 is a twin prime (149, 151).
Four-phase residue sum: 8+8+11+3 = 30 mod 37 -> C3.
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr

from sympy import isprime, factorint

# --- Factorizations ---
assert 637 == 7 ** 2 * 13
assert 2902 == 2 * 1451
assert isprime(1451)
assert 2265 == 3 * 5 * 151
assert isprime(151)
assert 48 == 2 ** 4 * 3
assert 5664 == 2 ** 5 * 3 * 59

# --- Contraction ---
assert 2902 - 637 == 2265

# --- GF(37) orbits ---
assert 637 % 37 == 8
assert orbit_of(637) == "TESLA"
assert 8 in {8, 13, 24}  # cascade base

assert 2902 % 37 == 16
assert orbit_of(2902) == "SA_ST_A"

assert 2265 % 37 == 8
assert orbit_of(2265) == "TESLA"  # same orbit as 637

assert 48 % 37 == 11
assert orbit_of(48) == "NEG_H"

assert 5664 % 37 == 3
assert orbit_of(5664) == "C3"

# --- Digital roots ---
assert dr(637) == 7
assert dr(2902) == 4
assert dr(2265) == 6
assert dr(48) == 3
assert dr(5664) == 3

# --- Factor orbits ---
assert orbit_of(7) == "D7"
assert orbit_of(13) == "CAS_EXT"
assert orbit_of(1451) == "TESLA"  # 1451 mod 37 = 8
assert 1451 % 37 == 8
assert orbit_of(151) == "C3"  # 151 mod 37 = 3
assert 151 % 37 == 3

# --- Twin prime checks ---
assert isprime(1451) and isprime(1453)  # (1451, 1453) twin pair
assert isprime(149) and isprime(151)    # (149, 151) twin pair

# --- Sophie Germain ---
assert isprime(1451) and isprime(2 * 1451 + 1)  # 2903 is prime
assert 2903 % 37 == 17  # NQR17
assert orbit_of(2903) == "NQR17"

# --- Four-phase cycle residues ---
# Plant=637(8), Grow=2265(8), Harvest=48(11), Replant=5664(3)
phase_residues = [8, 8, 11, 3]
assert sum(phase_residues) % 37 == 30
assert orbit_of(30) == "C3"

# Product of phase residues
prod = 8 * 8 * 11 * 3
assert prod == 2112
assert 2112 % 37 == 3
assert orbit_of(2112) == "C3"

# --- 637 and 2265 share TESLA ---
# Both the active and inactive rule sets map to the same orbit
assert orbit_of(637) == orbit_of(2265) == "TESLA"

# --- 1451 (factor of 2902) also TESLA ---
assert orbit_of(1451) == "TESLA"

# --- DR triplet {7, 4, 6} from 637, 2902, 2265 ---
assert [dr(637), dr(2902), dr(2265)] == [7, 4, 6]
assert dr(7 + 4 + 6) == 8  # DR(17) = 8

print("EGOR seed regeneration / Domino Principle audit: all assertions passed")
print(f"637 = 7^2 * 13, TESLA (cascade base). 2265 also TESLA.")
print(f"2902 = 2 * 1451 (SA_ST_A). 1451: twin prime, Sophie Germain, TESLA.")
print(f"151: twin prime (149,151), C3.")
print(f"Phase residue sum = 30 -> C3. Product = 2112 -> C3.")
print(f"Active and inactive rules share TESLA orbit.")
