# CLASS: AUDIT
"""
EGOR Pseudoprime detection: the 561 register.

561 = 3 * 11 * 17, the smallest Carmichael number.
Korselt: squarefree, (p-1) | 560 for p in {3, 11, 17}.
  560/2 = 280, 560/10 = 56, 560/16 = 35.
a^560 = 1 mod 561 for all 320 coprime bases (Fermat universal pass).

Miller-Rabin base 2: 560 = 2^4 * 35.
  2^35 = 263, 2^70 = 166, 2^140 = 67, 2^280 = 1 mod 561.
  67 is nontrivial sqrt(1): MR detects composite.

Factor extraction: 67^2 - 1 = (66)(68).
  gcd(66, 561) = 33 = 3*11.
  gcd(68, 561) = 17.

Digital root: DR(561) = 3. Complement: 45+54 = 99 = 9*11.
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr
from math import gcd

# --- 561 structure ---
assert 561 == 3 * 11 * 17

# Korselt criterion
assert 560 % 2 == 0 and 560 // 2 == 280
assert 560 % 10 == 0 and 560 // 10 == 56
assert 560 % 16 == 0 and 560 // 16 == 35

# Carmichael: Fermat for all coprime bases
assert sum(1 for a in range(1, 561) if gcd(a, 561) == 1 and pow(a, 560, 561) == 1) == 320

# Miller-Rabin base 2
assert 560 == 2**4 * 35
seq = [pow(2, 35, 561)]
for _ in range(4):
    seq.append(pow(seq[-1], 2, 561))
assert seq == [263, 166, 67, 1, 1]

# 67 is nontrivial square root of 1
assert pow(67, 2, 561) == 1
assert 67 != 1 and 67 != 560

# Factor extraction
assert 67**2 == 4489 == 8 * 561 + 1
assert gcd(66, 561) == 33
assert gcd(68, 561) == 17
assert 33 * 17 == 561

# Digital root
assert dr(561) == 3
assert 45 + 54 == 99 == 9 * 11

# GF(37) framework
assert orbit_of(561) == "TESLA"   # 561 mod 37 = 6
assert orbit_of(67) == "C3"      # nontrivial sqrt(1)
assert orbit_of(320) == "SEED"   # phi(561)

print("EGOR Pseudoprime 561 register audit: all assertions passed")
print("561 = 3*11*17, smallest Carmichael number")
print("Korselt: 2|560, 10|560, 16|560: RIGHT")
print("MR base 2: 263 -> 166 -> 67 -> 1 (composite detected)")
print("Factor extraction: gcd(66,561)=33, gcd(68,561)=17")
print("GF(37): 561 -> TESLA (mod 37 = 6)")
