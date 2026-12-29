# CLASS: AUDIT
"""
EGOR Repunit Staggered Reset / CRT audit.

Reading convention: for (k+1)-digit number with digits d_0..d_k,
reading[i] = (d_{i+1} - d_i) mod 10. All-zeros reading = repunit.

Reset checkpoints: S_{k,j} = 10^{k-j} * R_{j+1} where R_k = (10^k-1)/9.
Distance from j to j+1: 10^{k-j-1}.

137-map connection: distances mod 37 cycle 1 -> 26 -> 10 -> 1.
Each transition is multiplication by 26 = 10^{-1} mod 37 = 137 mod 37.
All three distances {1, 10, 26} live in IC = {1, 10, 26}, the 137-map orbit.

Periods: R_k mod 9 has period 9, mod 37 has period 3, mod 333 has period 9.
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr
from math import lcm


def reading(n, slots):
    s = str(n).zfill(slots + 1)
    return [(int(s[i + 1]) - int(s[i])) % 10 for i in range(len(s) - 1)]


def R(k):
    return (10**k - 1) // 9


# --- Reading table for k=4 (5-digit) ---
assert reading(10000, 4) == [9, 0, 0, 0]
assert reading(10999, 4) == [9, 9, 0, 0]
assert reading(11000, 4) == [0, 9, 0, 0]
assert reading(11099, 4) == [0, 9, 9, 0]
assert reading(11100, 4) == [0, 0, 9, 0]
assert reading(11109, 4) == [0, 0, 9, 9]
assert reading(11110, 4) == [0, 0, 0, 9]
assert reading(11111, 4) == [0, 0, 0, 0]

# --- Reset distances ---
checkpoints_4 = [10000, 11000, 11100, 11110, 11111]
distances_4 = [checkpoints_4[i + 1] - checkpoints_4[i] for i in range(4)]
assert distances_4 == [1000, 100, 10, 1]

# --- Mod 37: the 137-map cycle ---
assert [d % 37 for d in distances_4] == [1, 26, 10, 1]
assert 10 * 26 % 37 == 1   # 26 = 10^{-1} mod 37
assert 1 * 26 % 37 == 26   # transition 1
assert 26 * 26 % 37 == 10  # transition 2
assert 10 * 26 % 37 == 1   # transition 3
assert 137 % 37 == 26      # 26 IS the 137-map multiplier

# All distances in IC orbit
assert orbit_of(1) == "IC"
assert orbit_of(10) == "IC"
assert orbit_of(26) == "IC"

# --- ord_37(10) = 3 ---
assert pow(10, 3, 37) == 1
assert pow(10, 1, 37) != 1
assert pow(10, 2, 37) != 1

# --- Repunit formula ---
for k in range(1, 18):
    assert R(k) == int('1' * k)

# --- Checkpoint formula ---
for j in range(5):
    assert 10**(4 - j) * R(j + 1) == checkpoints_4[j]

# --- Modular periods ---
# R_k mod 37: period 3
r37 = [R(k) % 37 for k in range(1, 10)]
assert r37[:3] == r37[3:6] == r37[6:9]
assert r37[:3] == [1, 11, 0]

# R_k mod 9: R_k = k mod 9, period 9
for k in range(1, 19):
    assert R(k) % 9 == k % 9

# R_k mod 333: period lcm(9,3) = 9
assert lcm(9, 3) == 9
r333 = [R(k) % 333 for k in range(1, 28)]
assert r333[:9] == r333[9:18] == r333[18:27]

# --- R_3 = 111 = 3 * 37 -> SEAM ---
assert 111 == 3 * 37
assert orbit_of(111) == "SEAM"

# 999 = 27 * 37, 333 = 9 * 37: both SEAM
assert 999 == 27 * 37
assert 333 == 9 * 37
assert orbit_of(999) == "SEAM"
assert orbit_of(333) == "SEAM"

# --- Generalized k=1..17 ---
count = 0
for k in range(1, 18):
    cps = [10**(k - j) * R(j + 1) for j in range(k + 1)]
    # Final checkpoint is repunit: all-zero reading
    assert reading(cps[-1], k) == [0] * k
    count += 1
    # Start reading: [9, 0, 0, ..., 0]
    r_start = reading(cps[0], k)
    assert r_start[0] == 9
    assert all(x == 0 for x in r_start[1:])
    count += 1
    for j in range(k):
        d = cps[j + 1] - cps[j]
        assert d == 10**(k - j - 1)
        count += 1
        assert d % 37 == pow(10, k - j - 1, 37)
        count += 1
        assert d % 9 == pow(10, k - j - 1, 9)
        count += 1
        assert d % 333 == pow(10, k - j - 1, 333)
        count += 1
    for j in range(k + 1):
        assert cps[j] == 10**(k - j) * R(j + 1)
        count += 1

assert count >= 800

print("EGOR Repunit Staggered Reset / CRT audit: all assertions passed")
print(f"Reading table k=4: 8 checkpoints verified")
print(f"Distances mod 37: 1 -> 26 -> 10 -> 1 (137-map cycle in IC)")
print(f"Each transition = *26 = *10^(-1) = *137 mod 37")
print(f"Periods: mod 9 = 9, mod 37 = 3, mod 333 = 9")
print(f"Generalized k=1..17: {count} assertions passed")
