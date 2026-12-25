"""
Eight-digit anagram rows: block structure under GF(37) weights.

Three 8-digit strings — 23225235, 22323552, 22325325 — share the same
digit multiset {2⁴, 3², 5²} (four 2s, two 3s, two 5s).  Cutting each
into four 2-digit blocks exposes the interplay between pair sums
(a function of the digit positions) and mod-37 residues (governed by the
positional weights 100^k mod 37 = [1, 10, 26, 1]).

Owner's material, audited 2026-12-25.
"""
from collections import Counter
from itertools import permutations
from math import factorial

# ── helpers ──────────────────────────────────────────────────────────
def dr(n):
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

pow2 = [pow(2, i, 37) for i in range(36)]
ORBIT_NAMES = [
    'IC','DARK_A','C3','CAS_EXT','TESLA','D7',
    'SA_ST_A','NEG_H','C9','NQR17','SEED','SA_ST_B',
]

def orbit_of(n):
    n = n % 37
    if n == 0:
        return 'ZERO', -1
    idx = pow2.index(n)
    return ORBIT_NAMES[idx % 12], idx

# ── Section 1: the three rows ───────────────────────────────────────
ROWS = ['23225235', '22323552', '22325325']
BLOCKS = [tuple(int(s[i:i+2]) for i in range(0, 8, 2)) for s in ROWS]

EXPECTED_DIGITS = Counter({'2': 4, '3': 2, '5': 2})
for s in ROWS:
    assert Counter(s) == EXPECTED_DIGITS, f'{s} has wrong digits'

for s in ROWS:
    assert sum(int(c) for c in s) == 24
    assert dr(sum(int(c) for c in s)) == 6

EXPECTED_MOD37 = [2, 9, 6]
for s, expected in zip(ROWS, EXPECTED_MOD37):
    assert int(s) % 37 == expected

# ── Section 2: block weights ────────────────────────────────────────
WEIGHTS = [pow(100, i, 37) for i in (3, 2, 1, 0)]
assert WEIGHTS == [1, 10, 26, 1]

for s, blocks in zip(ROWS, BLOCKS):
    weighted = sum(w * b for w, b in zip(WEIGHTS, blocks)) % 37
    assert weighted == int(s) % 37

# ── Section 3: pair-sum routes ──────────────────────────────────────
assert 23 + 52 == 75
assert 22 + 35 == 57
assert 75 + 57 == 132
assert sum(BLOCKS[0]) == 132

assert 22 + 35 == 57
assert 32 + 52 == 84
assert 57 + 84 == 141
assert sum(BLOCKS[1]) == 141

assert 22 + 53 == 75
assert 32 + 25 == 57
assert 75 + 57 == 132
assert sum(BLOCKS[2]) == 132

# ── Section 4: pair-sum algebra ─────────────────────────────────────
# pair_sum = 10*(sum of tens digits) + (sum of units digits)
#          = 10*T + (24 - T)   because T + U = 24
#          = 9*T + 24
for blocks in BLOCKS:
    T = sum(b // 10 for b in blocks)
    assert sum(blocks) == 9 * T + 24

# ── Section 5: 420 permutations and distribution ────────────────────
assert factorial(8) // (factorial(4) * factorial(2) * factorial(2)) == 420

all_rows = set(permutations('22223355'))
assert len(all_rows) == 420

dist = Counter()
for row in all_rows:
    blocks = [int(row[i] + row[i+1]) for i in range(0, 8, 2)]
    dist[sum(blocks)] += 1

EXPECTED_DIST = {
    96: 6, 105: 48, 114: 36, 123: 48,
    132: 144, 141: 48, 150: 36, 159: 48, 168: 6,
}
assert dict(dist) == EXPECTED_DIST

# 132 is the mode: 144 of 420 rows (34.3%)
assert max(dist.values()) == 144
assert dist[132] == 144

# ── Section 6: 132 = L(11) = 11 × 12 ──────────────────────────────
assert 132 == 11 * 12

# ── Section 7: four sums from {2,2,3,5} ────────────────────────────
# rearranging digits 2,2,3,5 into two 2-digit blocks
FOUR_SUMS = {
    48:  [(23, 25)],
    57:  [(22, 35), (25, 32)],
    75:  [(22, 53), (23, 52)],
    84:  [(32, 52)],
}
for target, pairs in FOUR_SUMS.items():
    for a, b in pairs:
        assert a + b == target
        assert sorted(str(a) + str(b)) == sorted('2235')

# ── Section 8: weight 26 splits same pair-sum ──────────────────────
# Rows 1 and 3 both have pair sum 132 but different mod-37 residues
# because weight 26 on block 3 amplifies the block difference
assert sum(BLOCKS[0]) == sum(BLOCKS[2]) == 132
assert int(ROWS[0]) % 37 != int(ROWS[2]) % 37
assert int(ROWS[0]) % 37 == 2
assert int(ROWS[2]) % 37 == 6

# ── Section 9: delta ────────────────────────────────────────────────
delta = int(ROWS[2]) - int(ROWS[1])
assert delta == 1773
assert delta % 37 == 34

# ── Section 10: permutation residue structure ───────────────────────
# Each row's 4 distinct blocks can be permuted 4! = 24 ways
# The mod-37 residues distribute interestingly
for s, blocks in zip(ROWS, BLOCKS):
    assert len(set(blocks)) == len(blocks)  # all blocks distinct
    residues = Counter(
        sum(w * b for w, b in zip(WEIGHTS, perm)) % 37
        for perm in permutations(blocks)
    )
    assert sum(residues.values()) == 24  # 4! permutations

# ── Section 11: GF(37) orbit classification ─────────────────────────
# mod-37 residues and their orbits
for s, r37 in zip(ROWS, EXPECTED_MOD37):
    name, idx = orbit_of(r37)
    assert r37 != 0

# Row residues: 2 (DARK_A), 9 (TESLA), 6 (CAS_EXT)
assert orbit_of(2)[0] == 'DARK_A'
assert orbit_of(9)[0] == 'TESLA'
assert orbit_of(6)[0] == 'CAS_EXT'

# Pair sums mod 37
assert 132 % 37 == 21  # SEED orbit
assert 141 % 37 == 30  # C3 orbit — sovereign anchor
assert orbit_of(21)[0] == 'SEED'
assert orbit_of(30)[0] == 'C3'

# Delta residue
assert 1773 % 37 == 34  # C9 orbit
assert orbit_of(34)[0] == 'C9'

# ── Section 12: the corrected row for reference ─────────────────────
# 25525225 uses different digits: {2⁴, 5⁴} not {2⁴, 3², 5²}
corrected = '25525225'
assert Counter(corrected) == Counter({'2': 4, '5': 4})
assert sum(int(c) for c in corrected) == 28
assert dr(28) == 1
assert int(corrected) % 37 == 35

# The three "new rows" share digits with each other but not with 25525225
assert Counter(corrected) != EXPECTED_DIGITS

print('All 12 sections pass.')
