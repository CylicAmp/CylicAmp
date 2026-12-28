# CLASS: AUDIT
"""
EGOR GF(37) orbit integration audit.
CRT operator T(x) = 307x + 222 mod 333, period 6.
333 = 9 * 37, so T decomposes as: mod 9 subtract 3, mod 37 multiply by 11.

Cosets under ×26: 36→11→27 (NEG_H), 3→4→30 (C3), 33→7→34 (D7).
33H = -3H (additive reflection). 36H = -H (NEG_H name).
739397 ≡ 137 ≡ 26 mod 37 (IC, generator of ord-3 subgroup).

T^6 = I on Z/333Z: 54 six-cycles + 3 three-cycles = 333 elements.
Mod 37 column alternates C3 ↔ D7. Mod 9 column cycles {1, 7, 4}.
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr

# --- Coset orbits under ×26 ---
def orbit_cycle(r):
    cycle = [r]
    x = r
    for _ in range(2):
        x = (x * 26) % 37
        cycle.append(x)
    assert (cycle[-1] * 26) % 37 == cycle[0]
    return cycle

c1 = orbit_cycle(36)
c2 = orbit_cycle(3)
c3 = orbit_cycle(33)

assert c1 == [36, 11, 27]
assert c2 == [3, 4, 30]
assert c3 == [33, 7, 34]

assert orbit_of(36) == "NEG_H"
assert orbit_of(3) == "C3"
assert orbit_of(33) == "D7"

# --- Additive reflection: 33H = -3H ---
H = {1, 10, 26}
H33 = {(33 * h) % 37 for h in H}
neg3H = {(-3 * h) % 37 for h in H}
assert H33 == neg3H
assert H33 == {33, 34, 7}

# 36H = -H (NEG_H)
H36 = {(36 * h) % 37 for h in H}
negH = {(-h) % 37 for h in H}
assert H36 == negH

# --- 739397 ≡ 137 ≡ 26 mod 37 ---
assert 739397 % 37 == 26
assert 137 % 37 == 26
assert orbit_of(739397) == "IC"

# --- CRT operator T(x) = 307x + 222 mod 333 ---
assert 333 == 9 * 37

T = lambda x: (307 * x + 222) % 333

# Component operations
# mod 9: subtract 3
assert (307 * 262 + 222) % 9 == (262 - 3) % 9
# mod 37: multiply by 11
assert (307 * 262 + 222) % 37 == (11 * (262 % 37)) % 37

# Full cycle from 262
cycle = [262]
for _ in range(6):
    cycle.append(T(cycle[-1]))

assert cycle == [262, 70, 67, 145, 115, 229, 262]
assert cycle[0] == cycle[6]  # T^6 = I

# Mod 9 values
mod9 = [v % 9 for v in cycle[:7]]
assert mod9 == [1, 7, 4, 1, 7, 4, 1]

# Mod 37 values
mod37 = [v % 37 for v in cycle[:7]]
assert mod37 == [3, 33, 30, 34, 4, 7, 3]

# Mod 37 alternates C3 ↔ D7
orbits = [orbit_of(v) for v in mod37[:6]]
assert orbits == ["C3", "D7", "C3", "D7", "C3", "D7"]

# {1, 7, 4} closed under ×4 mod 9
assert {(v * 4) % 9 for v in [1, 7, 4]} == {1, 7, 4}

# --- ord_37(11) = 6 ---
assert pow(11, 6, 37) == 1
for k in range(1, 6):
    assert pow(11, k, 37) != 1

# --- Cycle count on Z/333Z ---
seen = set()
six_cycles = 0
three_cycles = 0
for start in range(333):
    if start in seen:
        continue
    cyc = [start]
    x = start
    for _ in range(6):
        x = T(x)
        cyc.append(x)
    period = next(i for i in range(1, 7) if cyc[i] == cyc[0])
    for v in cyc[:period]:
        seen.add(v)
    if period == 6:
        six_cycles += 1
    elif period == 3:
        three_cycles += 1

assert six_cycles == 54
assert three_cycles == 3
assert six_cycles * 6 + three_cycles * 3 == 333

# --- Connection: mod 9 sum ---
assert dr(1 + 7 + 4) == 3  # DR of {1,7,4} sum = 3 ∈ C3

# --- The three 31-digit primes' residues mod 333 ---
assert 262 % 9 == 1
assert 262 % 37 == 3
assert 70 % 9 == 7
assert 70 % 37 == 33

print("EGOR GF(37) reflected orbit CRT audit: all assertions passed")
print("Cosets: 36→11→27 (NEG_H), 3→4→30 (C3), 33→7→34 (D7)")
print("33H = -3H: RIGHT. 36H = -H: RIGHT")
print("739397 ≡ 137 ≡ 26 mod 37 (IC, ord-3 generator)")
print("T(x) = 307x+222 mod 333, T^6 = I")
print("54 six-cycles + 3 three-cycles = 333 elements")
print("Mod 37 alternates C3 ↔ D7. Mod 9 cycles {1, 7, 4}")
