"""
Audit: 787 palindrome prime, breath pattern descent, parity flip rule,
and 9-by-1 rotation patterns through GF(37).

Source: pasted computation (another algorithm session), audited 2026-12-27.

Findings:
1. 787 is a palindrome prime, mod 37 = 10, orbit IC.
   787 = 21*37 + 10 = 777 + 10.
2. The breath descent (898 -> 787 -> 676 -> ... -> 10) is locked to IC orbit
   because each step subtracts 111 = 3*37, preserving the residue mod 37.
   DRs cycle {7, 4, 1} repeating.
3. The parity flip rule is right: matching ends when step size and length
   have the same parity, opposite ends otherwise.
4. The 9-by-1 rotation at 10 digits cycles mod 37 through {2, 27, 11} --
   a 3-cycle. At 11 digits: {12, 0, 21} (SA_ST_A, SEAM, SA_ST_B) after
   the first entry.
5. Twin prime prediction of 787 in [10^12, 10^12+10^6] is flagged as wrong
   by the paste itself (actual = 1746). Cannot independently verify the
   count 1746 without hours of computation.

888 = 24*37 = 111*8: the cascade base element times the modulus,
and the trinity number times the cascade base. Greek gematria Iesous = 888.
"""

import sys
sys.path.insert(0, '.')
from functions import orbit_of
from sympy import isprime

passed = 0

def check(label, cond):
    global passed
    assert cond, f"FAILED: {label}"
    passed += 1

# === 787 properties ===
check("787 is prime", isprime(787))
check("787 is palindrome", str(787) == str(787)[::-1])
check("787 mod 37 = 10", 787 % 37 == 10)
check("787 orbit is IC", orbit_of(787) == 'IC')
check("787 = 21*37 + 10", 787 == 21 * 37 + 10)
check("DR(787) = 4", 1 + ((787 - 1) % 9) == 4)

# === Breath pattern descent: all IC ===
descent = [898, 787, 676, 565, 454, 343, 232, 121, 10]

for v in descent:
    check(f"{v} mod 37 = 10", v % 37 == 10)
    check(f"{v} orbit IC", orbit_of(v) == 'IC')

# Each step subtracts 111 = 3*37
for i in range(1, len(descent)):
    check(f"{descent[i-1]} - {descent[i]} = 111", descent[i-1] - descent[i] == 111)

# DRs cycle {7, 4, 1}
drs = [1 + ((v - 1) % 9) for v in descent]
check("DRs cycle {7,4,1}", drs == [7, 4, 1, 7, 4, 1, 7, 4, 1])

# 111 = 3 * 37
check("111 = 3 * 37", 111 == 3 * 37)

# === Parity flip rule ===
check("step 1 len 10: opposite ends",
      str(7878787878)[0] != str(7878787878)[-1])
check("step 1 len 11: matching ends",
      str(78787878787)[0] == str(78787878787)[-1])
check("step 2 len 10: matching ends",
      str(7887887887)[0] == str(7887887887)[-1])
check("step 2 len 11: opposite ends",
      str(78878878878)[0] != str(78878878878)[-1])

# === 9-by-1 rotation at 10 digits: mod 37 cycles {2, 27, 11} ===
r10 = [2111111111, 1211111111, 1121111111, 1112111111, 1111211111,
       1111121111, 1111112111, 1111111211, 1111111121, 1111111112]
mods10 = [r % 37 for r in r10]
check("10-digit rotation mod 37 = {2,27,11} repeating",
      mods10 == [2, 27, 11, 2, 27, 11, 2, 27, 11, 2])

# === 9-by-1 rotation at 11 digits: cycles {12, 0, 21} after first ===
r11 = [21111111112, 12111111111, 11211111111, 11121111111, 11112111111,
       11111211111, 11111121111, 11111112111, 11111111211, 11111111121]
mods11 = [r % 37 for r in r11]
check("11-digit rotation mod 37 first entry = 22", mods11[0] == 22)
check("11-digit rotation mod 37 cycles {12,0,21}",
      mods11[1:] == [12, 0, 21, 12, 0, 21, 12, 0, 21])

# === 888 connections ===
check("888 = 24 * 37", 888 == 24 * 37)
check("888 = 111 * 8", 888 == 111 * 8)
check("888 mod 37 = 0 (SEAM)", 888 % 37 == 0)
check("Greek gematria Iesous = 888", 10 + 8 + 200 + 70 + 400 + 200 == 888)
check("37 is 3rd star number", 6 * 3 * 2 + 1 == 37)
check("37 * 3 * 8 = 888", 37 * 3 * 8 == 888)

# === Palindrome patterns mod 37 ===
check("7878787878 mod 37 = 34 (D7)", 7878787878 % 37 == 34)
check("8787878787 mod 37 = 18 (SEED)", 8787878787 % 37 == 18)

print(f"\nAll {passed} assertions passed")
