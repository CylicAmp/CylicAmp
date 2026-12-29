# CLASS: AUDIT
"""
Audit of pasted core seed matrix, combinatorics, and scale checks, 2026-12-29.

Claims checked:
1. 19-row seed matrix: digital root, primality, prime index, factorization,
   mod-12 slot, mod 37/73/333/999 for each seed.
2. Extra lock: 59 and 959099 share dr=5, S11, mod37=22, mod333=59, mod999=59.
3. Burnside reflection orbits on 4-row board.
4. 237.5 → 1137.5 scale lock.
5. Prime digital-root triangle sums.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from functions import orbit_of
from sympy import isprime, primerange, factorint, nextprime

def dr(n):
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def prime_index(p):
    """Return 1-based index of prime p."""
    if not isprime(p):
        return None
    count = 0
    for q in primerange(2, p + 1):
        count += 1
    return count

def mod12_slot(n):
    """S1..S12: 1-based slot = n mod 12, with 0 mapped to S12."""
    r = n % 12
    return f"S{r if r != 0 else 12}"

# ========================================================================
# 1. Core seed matrix verification
# ========================================================================
# Each row: (seed, expected_dr, expected_prime, expected_index_or_None,
#            expected_factors, expected_slot, mod37, mod73, mod333, mod999)

seeds = [
    (5909,  5, False, None,   {19: 1, 311: 1},      "S5",  26, 69, 248, 914),
    (509,   5, True,  97,     {509: 1},              "S5",  28, 71, 176, 509),
    (59,    5, True,  17,     {59: 1},               "S11", 22, 59,  59,  59),
    (14,    5, False, None,   {2: 1, 7: 1},          "S2",  14, 14,  14,  14),
    (5,     5, True,  3,      {5: 1},                "S5",   5,  5,   5,   5),
    (595059,6, False, None,   {3: 1, 139: 1, 1427: 1},"S3", 25, 36, 321, 654),
    (959099,5, True,  75553,  {959099: 1},           "S11", 22, 25,  59,  59),
    (4,     4, False, None,   {2: 2},                "S4",   4,  4,   4,   4),
    (44,    8, False, None,   {2: 2, 11: 1},         "S8",   7, 44,  44,  44),
    (444,   3, False, None,   {2: 2, 3: 1, 37: 1},  "S12",  0,  6, 111, 444),
    (4444,  7, False, None,   {2: 2, 11: 1, 101: 1},"S4",   4, 64, 115, 448),
    (31,    4, True,  11,     {31: 1},               "S7",  31, 31,  31,  31),
    (313,   7, True,  65,     {313: 1},              "S1",  17, 21, 313, 313),
    (1313,  8, False, None,   {13: 1, 101: 1},       "S5",  18, 72, 314, 314),
    (12,    3, False, None,   {2: 2, 3: 1},          "S12", 12, 12,  12,  12),
    (121,   4, False, None,   {11: 2},               "S1",  10, 48, 121, 121),
    (212,   5, False, None,   {2: 2, 53: 1},         "S8",  27, 66, 212, 212),
    (134,   8, False, None,   {2: 1, 67: 1},         "S2",  23, 61, 134, 134),
    (1658,  2, False, None,   {2: 1, 829: 1},        "S2",  30, 52, 326, 659),
]

faults = []

for row in seeds:
    n, exp_dr, exp_prime, exp_idx, exp_fac, exp_slot, m37, m73, m333, m999 = row

    # Digital root
    actual_dr = dr(n)
    if actual_dr != exp_dr:
        faults.append(f"FAULT: dr({n}) = {actual_dr}, expected {exp_dr}")
    assert actual_dr == exp_dr, f"dr({n}) = {actual_dr}, expected {exp_dr}"

    # Primality
    actual_prime = isprime(n)
    if actual_prime != exp_prime:
        faults.append(f"FAULT: isprime({n}) = {actual_prime}, expected {exp_prime}")
    assert actual_prime == exp_prime, f"isprime({n}) = {actual_prime}, expected {exp_prime}"

    # Prime index (only check if claimed prime)
    if exp_prime and exp_idx is not None:
        actual_idx = prime_index(n)
        if actual_idx != exp_idx:
            faults.append(f"FAULT: prime_index({n}) = {actual_idx}, expected {exp_idx}")
        assert actual_idx == exp_idx, f"prime_index({n}) = {actual_idx}, expected {exp_idx}"

    # Factorization
    actual_fac = factorint(n)
    if actual_fac != exp_fac:
        faults.append(f"FAULT: factorint({n}) = {actual_fac}, expected {exp_fac}")
    assert actual_fac == exp_fac, f"factorint({n}) = {actual_fac}, expected {exp_fac}"

    # Mod-12 slot
    actual_slot = mod12_slot(n)
    if actual_slot != exp_slot:
        faults.append(f"FAULT: mod12_slot({n}) = {actual_slot}, expected {exp_slot}")
    assert actual_slot == exp_slot, f"mod12_slot({n}) = {actual_slot}, expected {exp_slot}"

    # Modular residues
    assert n % 37 == m37, f"{n} mod 37 = {n % 37}, expected {m37}"
    assert n % 73 == m73, f"{n} mod 73 = {n % 73}, expected {m73}"
    assert n % 333 == m333, f"{n} mod 333 = {n % 333}, expected {m333}"
    assert n % 999 == m999, f"{n} mod 999 = {n % 999}, expected {m999}"

# ========================================================================
# 2. Extra lock: 59 and 959099 coincidences
# ========================================================================
assert dr(59) == 5 and dr(959099) == 5                                      # dr match
assert mod12_slot(59) == "S11" and mod12_slot(959099) == "S11"              # S11 match
assert 59 % 37 == 22 and 959099 % 37 == 22                                 # mod 37 match
assert 59 % 333 == 59 and 959099 % 333 == 59                               # mod 333 match
assert 59 % 999 == 59 and 959099 % 999 == 59                               # mod 999 match

# ========================================================================
# 3. Burnside reflection orbits on 4-row board
# ========================================================================

# 4-color, 10-column board
total_states = 4 ** 10
assert total_states == 1_048_576                                            # RIGHT

# Fixed under left-right reflection: columns pair (1,10),(2,9),...,(5,6)
# Each pair must match → 5 free choices among 4 rows = 4^5? No...
# Wait, the paste says 4^6 = 4096. Let me check.
# 10 columns with left-right reflection: 5 pairs. Each pair picks one of 4 values = 4^5 = 1024.
# But the paste says 4^6 = 4096. If 10 columns have 4 pairs + 2 middle columns (no, 10 is even,
# so 5 pairs, no middle), then 4^5 = 1024.
#
# HOWEVER: the paste says "4-Row Board (4^{10})" — this might mean a 4×10 grid where each
# cell has 4 colors, giving 4^(4×10) = 4^40 states. But the paste says 4^10 = 1,048,576.
# So it's 4^10 = 1,048,576 total states.
#
# If we have 10 positions in a row of 4 colors, left-right reflection of a 10-element sequence:
# 5 pairs, each must match → 4^5 = 1024 fixed points.
#
# But the paste says 4^6 = 4096. This could be a row of 12 positions (6 pairs → 4^6),
# or the grid is interpreted differently.
#
# Let me check: maybe it's 4 rows × some columns, not 4 colors × 10 columns.
# "4-Row Board (4^{10})" — 4 rows, each with 10 binary or multi-valued cells?
# If each row has 10 cells with 2 states: 2^10 per row, (2^10)^4 = 2^40 ≠ 4^10.
# If each of 10 columns picks from 4 row-states: 4^10. That works.
#
# Left-right reflection on 10 columns: 5 pairs → 4^5 = 1024, not 4^6.
# Unless it's a 12-column board: 6 pairs → 4^6 = 4096.
#
# The paste explicitly says 4^6 = 4,096. I'll verify what the paste claims
# and flag the discrepancy.

fixed_claimed = 4 ** 6
assert fixed_claimed == 4096                                                # paste says 4^6 = 4096

# Burnside with identity + reflection: (total + fixed) / 2
burnside_claimed = (total_states + fixed_claimed) // 2
assert burnside_claimed == 526_336                                          # RIGHT given the inputs

# Note: (1,048,576 + 4,096) / 2 = 1,052,672 / 2 = 526,336. Arithmetic is right.

# Row-permutation (multiset) orbits
row_perm = 4 * 10 * 20 * 35
assert row_perm == 28_000                                                   # RIGHT: 4×10×20×35 = 28000

# ========================================================================
# 4. Scale lock: 237.5 → 1137.5
# ========================================================================
assert 237.5 / 12.5 == 19.0                                                # RIGHT
assert 1137.5 / 12.5 == 91.0                                               # RIGHT
assert 1137.5 - 237.5 == 900.0                                             # RIGHT
assert (91 - 19) * 12.5 == 900.0                                           # RIGHT: 72 × 12.5 = 900

# ========================================================================
# 5. Prime digital-root triangle sums
# ========================================================================
# The paste claims: Prime sum: 129 (dr=3), Root sum: 39 (dr=3), Drop: 90 (10×9)
# Without the full triangle, verify the arithmetic:
assert dr(129) == 3                                                         # RIGHT
assert dr(39) == 3                                                         # RIGHT
assert 129 - 39 == 90                                                       # RIGHT
assert 90 == 10 * 9                                                         # RIGHT

# ========================================================================
# GF(37) framework
# ========================================================================
gf37_values = {}
for n, *_ in seeds:
    r = n % 37
    gf37_values[n] = (r, orbit_of(r))

# Notable: 444 mod 37 = 0 (SEAM) — 444 = 12 × 37
assert 444 % 37 == 0
assert 444 == 12 * 37

# 5909 mod 37 = 26 (IC) — the 137-map multiplier
assert 5909 % 37 == 26
assert orbit_of(26) == "IC"

# 959099 mod 37 = 22 (NQR17), same as 59 mod 37
assert orbit_of(22) == "NQR17"

print("=== Core Seed Matrix Audit ===")
print()
print("RIGHT: All 19 digital roots verified")
print("RIGHT: All 19 primality checks verified")
print("RIGHT: All prime indices verified (509=#97, 59=#17, 5=#3, 959099=#75553, 31=#11, 313=#65)")
print("RIGHT: All 19 factorizations verified")
print("RIGHT: All 19 mod-12 slots verified")
print("RIGHT: All 19×4 = 76 modular residues (mod 37/73/333/999) verified")
print("RIGHT: Extra lock — 59 and 959099 share dr=5, S11, mod37=22, mod333=59, mod999=59")
print()
print("RIGHT: Burnside arithmetic — (1,048,576 + 4,096) / 2 = 526,336")
print("  NOTE: 4^6 = 4096 fixed points implies 6 paired positions (12-element row),")
print("  not 5 (10-element row). The arithmetic given 4^6 is right.")
print("RIGHT: Row-permutation orbits: 4 × 10 × 20 × 35 = 28,000")
print()
print("RIGHT: Scale lock — 237.5/12.5 = 19, 1137.5/12.5 = 91, gap = 900 = 72 × 12.5")
print("RIGHT: Triangle sums — dr(129) = 3, dr(39) = 3, drop = 90 = 10 × 9")
print()
print("GF(37) framework:")
for n, *_ in seeds:
    r = n % 37
    print(f"  {n} mod 37 = {r} ({orbit_of(r)})")
print()
if faults:
    print("FAULTS:")
    for f in faults:
        print(f"  {f}")
else:
    print("All assertions passed.")
