#!/usr/bin/env python3
"""
Audit: EGOR Binary Dial 10 — complementary 10-bit balanced words.
==================================================================
Pasted by the owner 2026-12-31 (two pipe-delimited binary strings).

    01|010|101|01
    10|101|010|10

Two alternating 10-bit words cut into palindromic blocks [2,3,3,2].

Key results:
1. Full strings: 0101010101 and 1010101010 — bitwise complements.
2. Palindromic partition [2,3,3,2]. Each block is the complement
   of the corresponding block in the other row.
3. Internal structure: A|B|B̄|A (top), Ā|B̄|B|Ā (bottom).
   Middle blocks 010 and 101 are complements (and palindromes).
   Outer blocks 01 = 01 (identical within each row).
4. Both words balanced for all factor lengths 1..10.
5. Binary values: 341 (top), 682 (bottom), sum 1023 = 2^10 − 1.
   341 = 11 × 31 = 333 + 8 = 9·37 + 8.
6. Block weights [1,1,2,1] (top) and [1,2,1,1] (bottom) — reverses.
7. Top[0:9] = 010101010 = dial word from the scoping checks.
   Bot[1:10] = 010101010 = same dial word, offset by 1.
8. Block sums as integers: [1,2,5,1] (top, sum 9), [2,5,2,2] (bot, sum 11).

Repo connections:
  - Scoping Checks: dial word 010101010 balanced for lengths 1..9
  - 1248 Cuts: palindromic partition [36,18,12,12,12,18,36] on 36 digits
  - Here: palindromic partition [2,3,3,2] on 10 bits — same symmetry
  - GF(37): 341≡8(TESLA), 682≡16(SA_ST_A), 1023≡24(SEED)
  - 341 = 333 + 8: exactly one SEAM-quantum (9×37) above 8
"""

import sys
sys.path.insert(0, ".")
from functions import orbit_of

RIGHT = 0

def check(tag, cond, detail=""):
    global RIGHT
    assert cond, f"WRONG: {tag} — {detail}"
    RIGHT += 1


TOP_BLOCKS = ["01", "010", "101", "01"]
BOT_BLOCKS = ["10", "101", "010", "10"]
TOP = "".join(TOP_BLOCKS)
BOT = "".join(BOT_BLOCKS)


# ═══════════════════════════════════════════════════════════════════════════
# 1. Basic structure
# ═══════════════════════════════════════════════════════════════════════════

check("S1-top", TOP == "0101010101")
check("S1-bot", BOT == "1010101010")
check("S1-len", len(TOP) == 10 and len(BOT) == 10)

comp = "".join("1" if c == "0" else "0" for c in TOP)
check("S1-complement", comp == BOT, "bitwise complement")


# ═══════════════════════════════════════════════════════════════════════════
# 2. Palindromic partition [2,3,3,2]
# ═══════════════════════════════════════════════════════════════════════════

lengths = [len(b) for b in TOP_BLOCKS]
check("PP2-lengths", lengths == [2, 3, 3, 2])
check("PP2-palindrome", lengths == lengths[::-1])
check("PP2-sum", sum(lengths) == 10)


# ═══════════════════════════════════════════════════════════════════════════
# 3. Block-level complement
# ═══════════════════════════════════════════════════════════════════════════

for i, (t, b) in enumerate(zip(TOP_BLOCKS, BOT_BLOCKS)):
    tc = "".join("1" if c == "0" else "0" for c in t)
    check(f"BC3-{i}", tc == b, f"complement({t}) = {tc} = {b}")


# ═══════════════════════════════════════════════════════════════════════════
# 4. Internal mirror: A|B|B̄|A structure
# ═══════════════════════════════════════════════════════════════════════════

check("IM4-outer", TOP_BLOCKS[0] == TOP_BLOCKS[3], "outer blocks identical (top)")
check("IM4-outer-bot", BOT_BLOCKS[0] == BOT_BLOCKS[3], "outer blocks identical (bot)")

c_mid = "".join("1" if c == "0" else "0" for c in TOP_BLOCKS[1])
check("IM4-mid-comp", c_mid == TOP_BLOCKS[2],
      f"complement({TOP_BLOCKS[1]}) = {c_mid} = {TOP_BLOCKS[2]}")

check("IM4-010-palindrome", TOP_BLOCKS[1] == TOP_BLOCKS[1][::-1], "010 is palindrome")
check("IM4-101-palindrome", TOP_BLOCKS[2] == TOP_BLOCKS[2][::-1], "101 is palindrome")


# ═══════════════════════════════════════════════════════════════════════════
# 5. Balanced word property
# ═══════════════════════════════════════════════════════════════════════════

for label, w in [("top", TOP), ("bot", BOT)]:
    for L in range(1, len(w) + 1):
        factors = [w[i:i+L] for i in range(len(w) - L + 1)]
        weights = [f.count("1") for f in factors]
        check(f"BW5-{label}-{L}", max(weights) - min(weights) <= 1,
              f"L={L}: weight range {min(weights)}..{max(weights)}")


# ═══════════════════════════════════════════════════════════════════════════
# 6. Binary values
# ═══════════════════════════════════════════════════════════════════════════

top_val = int(TOP, 2)
bot_val = int(BOT, 2)
total = top_val + bot_val

check("BV6-top", top_val == 341)
check("BV6-bot", bot_val == 682)
check("BV6-sum", total == 1023)
check("BV6-allones", total == 2**10 - 1, "10-bit all-ones")
check("BV6-double", bot_val == 2 * top_val, "682 = 2 × 341")
check("BV6-factor", 341 == 11 * 31)
check("BV6-333", 341 == 333 + 8, "341 = 9×37 + 8")


# ═══════════════════════════════════════════════════════════════════════════
# 7. Block weights — reversed between top and bottom
# ═══════════════════════════════════════════════════════════════════════════

top_wt = [b.count("1") for b in TOP_BLOCKS]
bot_wt = [b.count("1") for b in BOT_BLOCKS]

check("BW7-top", top_wt == [1, 1, 2, 1])
check("BW7-bot", bot_wt == [1, 2, 1, 1])
check("BW7-reverse", top_wt[::-1] == bot_wt)
check("BW7-total", sum(top_wt) == 5 and sum(bot_wt) == 5)

top_bv = [int(b, 2) for b in TOP_BLOCKS]
bot_bv = [int(b, 2) for b in BOT_BLOCKS]
check("BW7-top-vals", top_bv == [1, 2, 5, 1])
check("BW7-bot-vals", bot_bv == [2, 5, 2, 2])
check("BW7-top-sum", sum(top_bv) == 9)
check("BW7-bot-sum", sum(bot_bv) == 11)


# ═══════════════════════════════════════════════════════════════════════════
# 8. Dial word connection
# ═══════════════════════════════════════════════════════════════════════════

dial = "010101010"
check("DC8-top9", TOP[:9] == dial, "top[0:9] = dial word")
check("DC8-bot9", BOT[1:10] == dial, "bot[1:10] = dial word")
check("DC8-dial-len", len(dial) == 9)


# ═══════════════════════════════════════════════════════════════════════════
# 9. GF(37) framework
# ═══════════════════════════════════════════════════════════════════════════

gf37 = [
    (341, 8, "TESLA"), (682, 16, "SA_ST_A"), (1023, 24, "SEED"),
    (9, 9, "SA_ST_A"), (11, 11, "NEG_H"),
]
for val, mod37, orb in gf37:
    check(f"G9-{val}", val % 37 == mod37)
    if mod37 > 0:
        check(f"G9-orb-{val}", orbit_of(mod37) == orb,
              f"{val} mod 37 = {mod37} ∈ {orb}")


# ═══════════════════════════════════════════════════════════════════════════
# 10. Bit-pattern structure: 0x155 and 0x2AA
# ═══════════════════════════════════════════════════════════════════════════

check("BP10-hex-top", top_val == 0x155)
check("BP10-hex-bot", bot_val == 0x2AA)
check("BP10-hex-sum", total == 0x3FF)
check("BP10-mask", 0x3FF == (1 << 10) - 1)

# 32-bit analogue from Binary_578: 0x55555555 + 0xAAAAAAAA = 0xFFFFFFFF
check("BP10-pattern", 0x55555555 + 0xAAAAAAAA == 0xFFFFFFFF,
      "32-bit even/odd bit split from Binary_578")
# Same pattern at 10 bits
check("BP10-10bit", 0x155 + 0x2AA == 0x3FF,
      "10-bit version of the same split")


# ═══════════════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════════════

print(f"\n{'='*65}")
print(f"EGOR Binary Dial 10 Audit: {RIGHT}/{RIGHT} RIGHT")
print(f"{'='*65}")
print(f"  0101010101 and 1010101010: bitwise complements             — right")
print(f"  Palindromic partition [2,3,3,2], sum 10                    — right")
print(f"  Structure: A|B|B̄|A (top), Ā|B̄|B|Ā (bot)                   — right")
print(f"  Both balanced for all factor lengths 1..10                 — right")
print(f"  Values: 341 + 682 = 1023 = 2^10 − 1                      — right")
print(f"  341 = 11×31 = 333+8; weights [1,1,2,1]↔[1,2,1,1]         — right")
print(f"  Top[0:9] = Bot[1:10] = dial word 010101010                — right")
print(f"  10-bit even/odd split: 0x155+0x2AA=0x3FF                  — right")
print(f"    (same as 32-bit 0x55555555+0xAAAAAAAA=0xFFFFFFFF)        — right")
print(f"  GF(37): 341≡8(TESLA) 682≡16(SA_ST_A) 1023≡24(SEED)       — right")
print(f"{'='*65}")
