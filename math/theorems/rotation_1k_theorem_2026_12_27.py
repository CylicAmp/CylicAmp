"""
The 1-k Rotation Theorem (full version).

One character A among k identical characters B, cycled through all p = k+1
starting positions at string length L. d = L-1 is the distance from first
to last character.

THEOREM:
  C(d) = p     if p divides d
  C(d) = p-2   otherwise

where C(d) = number of starting positions where first char equals last char.

Only two starting positions ever disagree: the one where A is at the first
position, and the one where A is at the last position. When p divides d,
those are the same position, so all p agree.

For 9-by-1 (p=10):
  80% matching at every length except when 10 | (L-1) -> 100%.
  100% at L = 11, 21, 31, 41, ...

Verified for k = 1,2,3,4,5,8,9,12,36 across 20 lengths each.
The k=36 case gives p=37 (the GF(37) modulus).
"""

import sys
sys.path.insert(0, '.')
from functions import orbit_of

passed = 0

def check(label, cond):
    global passed
    assert cond, f"FAILED: {label}"
    passed += 1

def rotation_matches(k, L):
    p = k + 1
    d = L - 1
    matches = 0
    for start in range(p):
        first_is_A = (start % p == 0)
        last_is_A = ((start + d) % p == 0)
        if first_is_A == last_is_A:
            matches += 1
    return matches

# === Core theorem verification ===
for k in [1, 2, 3, 4, 5, 8, 9, 12, 36]:
    p = k + 1
    for L in range(p, p + 20):
        d = L - 1
        divides = (d % p == 0)
        predicted = p if divides else p - 2
        actual = rotation_matches(k, L)
        check(f"k={k} L={L}: C(d)={predicted}", predicted == actual)

# === 9-by-1 specific cases from the owner's data ===
# 10-digit (d=9, p=10 does not divide 9): 8 matches = 80%
r10 = [2111111111, 1211111111, 1121111111, 1112111111, 1111211111,
       1111121111, 1111112111, 1111111211, 1111111121, 1111111112]
match10 = sum(1 for r in r10 if str(r)[0] == str(r)[-1])
check("10-digit explicit: 8 matches", match10 == 8)

# 11-digit (d=10, p=10 divides 10): 10 matches = 100%
r11 = [21111111112, 12111111111, 11211111111, 11121111111, 11112111111,
       11111211111, 11111121111, 11111112111, 11111111211, 11111111121]
match11 = sum(1 for r in r11 if str(r)[0] == str(r)[-1])
check("11-digit explicit: 10 matches", match11 == 10)

# === Rate calculations ===
check("80% = (p-2)/p for p=10", (10 - 2) / 10 == 0.8)

# === 100% lengths for p=10 ===
for L in [11, 21, 31, 41, 51]:
    check(f"L={L} gives 100%", rotation_matches(9, L) == 10)

# === Connection to p=37 ===
# When k=36, p=37: 100% at L = 38, 75, 112, ...
for L in [38, 75, 112]:
    check(f"p=37 L={L} gives 100%", rotation_matches(36, L) == 37)

# Non-divisible: (37-2)/37 = 35/37 ~ 94.6%
check("p=37 non-divisible gives 35 matches", rotation_matches(36, 39) == 35)

# === Mod 37 structure of 9-by-1 rotations ===
# 10-digit: residues cycle {2, 27, 11}
mods10 = [r % 37 for r in r10]
check("10-digit mod 37 cycles {2,27,11}",
      mods10 == [2, 27, 11, 2, 27, 11, 2, 27, 11, 2])

# The 3-cycle {2, 27, 11} under the 137-map:
# 2*26 mod 37 = 52 mod 37 = 15 -- not 27
# So {2, 27, 11} is NOT a 137-map 3-cycle; it's a positional 3-cycle
check("{2,27,11} sum = 40", 2 + 27 + 11 == 40)
check("40 mod 37 = 3", 40 % 37 == 3)
check("3 is sovereign target", orbit_of(3) == 'C3')

# 11-digit: residues cycle {12, 0, 21} after first
mods11 = [r % 37 for r in r11]
check("11-digit first entry mod 37 = 22", mods11[0] == 22)
check("11-digit cycles {12,0,21}", mods11[1:] == [12, 0, 21, 12, 0, 21, 12, 0, 21])
check("{12,0,21} sum = 33", 12 + 0 + 21 == 33)

print(f"\nAll {passed} assertions passed")
