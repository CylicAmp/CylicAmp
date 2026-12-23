"""
Audit of owner's 141347 digit grid.

Owner's lines (verbatim):
  14.1347
  5+4+2=1+1=2
  33213
  141|347
  884|488
  778877
  557755
  115511
  221122
  336633
  442244
  884488

Decoded structure:
  - 14.1347 → 141347, the 6-digit seed
  - 5+4+2=1+1=2: pair dr sums → 11 → 2 = dr(141347)
  - 33213: consecutive absolute differences of digits
  - 141|347: seed split at midpoint
  - 884|488: seed + reverse(seed), digit-wise
  - Remaining rows: D-monoid multiples of 115511 = [1,1,5,5,1,1]
  - All rows after seed are palindromes
  - D-doubling cycle length 6 from 884488
  - Grid includes 7 of 9 nonzero multiples; missing: 6×=663366, 9×=999999
"""


def dr(n):
    """Digital root: dr(0)=0, dr(n)=1+((n-1)%9) for n>0."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)


def dr_mult(k, ds):
    """D-monoid k-fold multiplication: dr(k*d) for each digit d."""
    return [dr(k * d) for d in ds]


# ── Seed ──
seed = [1, 4, 1, 3, 4, 7]
n_seed = 141347
assert [int(d) for d in str(n_seed)] == seed
assert dr(n_seed) == 2
assert sum(seed) == 20

# ── 1. 5+4+2=1+1=2: pair dr sums ──
# Non-overlapping pairs: (1,4), (1,3), (4,7) → sums 5, 4, 11 → dr sums 5, 4, 2
pairs = [(seed[i], seed[i + 1]) for i in range(0, 6, 2)]
assert pairs == [(1, 4), (1, 3), (4, 7)]
pair_sums = [a + b for a, b in pairs]
assert pair_sums == [5, 4, 11]
pair_dr = [dr(s) for s in pair_sums]
assert pair_dr == [5, 4, 2]
chain_sum = sum(pair_dr)
assert chain_sum == 11
assert dr(chain_sum) == 2 == dr(n_seed)

# ── 2. 33213 = consecutive absolute differences ──
diffs = [abs(seed[i + 1] - seed[i]) for i in range(5)]
assert diffs == [3, 3, 2, 1, 3]

# ── 3. 884488 = seed + reverse(seed) ──
rev = list(reversed(seed))
assert rev == [7, 4, 3, 1, 4, 1]
row1 = [a + b for a, b in zip(seed, rev)]
assert row1 == [8, 8, 4, 4, 8, 8]

# ── 4. The grid rows ──
grid = [
    [8, 8, 4, 4, 8, 8],  # 884488
    [7, 7, 8, 8, 7, 7],  # 778877
    [5, 5, 7, 7, 5, 5],  # 557755
    [1, 1, 5, 5, 1, 1],  # 115511
    [2, 2, 1, 1, 2, 2],  # 221122
    [3, 3, 6, 6, 3, 3],  # 336633
    [4, 4, 2, 2, 4, 4],  # 442244
    [8, 8, 4, 4, 8, 8],  # 884488
]

# ── 5. All grid rows are palindromes ──
for i, row in enumerate(grid):
    assert row == list(reversed(row)), f"row {i} not palindrome"

# ── 6. Grid rows = D-monoid multiples of 115511 ──
base = [1, 1, 5, 5, 1, 1]
assert grid[3] == base  # 115511 = 1× is row 4 (index 3)

expected_mults = [8, 7, 5, 1, 2, 3, 4, 8]
for i, k in enumerate(expected_mults):
    assert grid[i] == dr_mult(k, base), (
        f"row {i}: expected {k}×115511 = {dr_mult(k, base)}, got {grid[i]}"
    )

# ── 7. D-doubling orbit from 884488 ──
# D-double: dr(2*d) per digit
# Orbit: 884488 → 778877 → 557755 → 115511 → 221122 → 442244 → 884488
# Cycle length = 6 = ord_9(2)
orbit = [grid[0]]
current = grid[0]
for _ in range(10):
    current = [dr(2 * d) for d in current]
    if current == orbit[0]:
        break
    orbit.append(current)
assert len(orbit) == 6
assert orbit == [
    [8, 8, 4, 4, 8, 8],  # 884488  8×
    [7, 7, 8, 8, 7, 7],  # 778877  7×
    [5, 5, 7, 7, 5, 5],  # 557755  5×
    [1, 1, 5, 5, 1, 1],  # 115511  1×
    [2, 2, 1, 1, 2, 2],  # 221122  2×
    [4, 4, 2, 2, 4, 4],  # 442244  4×
]

# The grid inserts 336633 (3×) between 221122 (2×) and 442244 (4×).
# 3× is from the {3,6} orbit of D-doubling (dr(2*3)=6, dr(2*6)=3).
# The grid includes 7 of 9 nonzero multiples; missing: 6× and 9×.
assert dr_mult(6, base) == [6, 6, 3, 3, 6, 6]  # 663366
assert dr_mult(9, base) == [9, 9, 9, 9, 9, 9]  # 999999
present_mults = sorted(set(expected_mults))
assert present_mults == [1, 2, 3, 4, 5, 7, 8]
missing_mults = sorted(set(range(1, 10)) - set(present_mults))
assert missing_mults == [6, 9]

# ── 8. D-doubling check: which transitions are D-doubles ──
d_double_transitions = []
for i in range(len(grid) - 1):
    is_d2 = [dr(2 * d) for d in grid[i]] == grid[i + 1]
    d_double_transitions.append(is_d2)
# Rows 0→1, 1→2, 2→3, 3→4: D-double ✓
# Row 4→5: D-double of 221122 = 442244 ≠ 336633 ✗
# Row 5→6: D-double of 336633 = 663366 ≠ 442244 ✗
# Row 6→7: D-double of 442244 = 884488 ✓
assert d_double_transitions == [True, True, True, True, False, False, True]

# ── 9. Digital root sequence ──
dr_seq = [dr(sum(row)) for row in grid]
assert dr_seq == [4, 8, 7, 5, 1, 6, 2, 4]
# Full row including seed:
all_dr = [dr(n_seed)] + dr_seq
assert all_dr == [2, 4, 8, 7, 5, 1, 6, 2, 4]

# ── 10. 115511 properties ──
n_base = 115511
assert dr(n_base) == 5
assert n_base % 37 == 34  # GF(37): 34 = 37-3, in orbit C3
assert n_base == 11 * 10501  # factorization

# ── 11. 141347 properties ──
assert n_seed % 37 == 7  # GF(37): 7, in orbit SA (sovereign anchor)
assert n_seed % 137 == 100

# ── Null control: wrong seed gives wrong differences ──
wrong_seed = [1, 4, 1, 3, 4, 8]  # last digit 8 instead of 7
wrong_diffs = [abs(wrong_seed[i + 1] - wrong_seed[i]) for i in range(4)]
assert wrong_diffs != diffs[:4] or abs(wrong_seed[4] - wrong_seed[5]) != diffs[4]
wrong_pair_dr = [dr(wrong_seed[i] + wrong_seed[i + 1]) for i in range(0, 6, 2)]
assert wrong_pair_dr != pair_dr  # [5, 4, 3] ≠ [5, 4, 2]

print("ALL CHECKS PASS")
print()
print("=== RESULTS ===")
print(f"Seed: 141347  dr=2  mod 37=7 (SA)  mod 137=100")
print(f"5+4+2=1+1=2: pair dr sums → chain → dr: RIGHT")
print(f"33213 = consecutive |diffs| of 141347: RIGHT")
print(f"884488 = seed + reverse(seed): RIGHT")
print(f"Grid = D-monoid multiples of 115511:")
print(f"  8×=884488, 7×=778877, 5×=557755, 1×=115511")
print(f"  2×=221122, 3×=336633, 4×=442244, 8×=884488")
print(f"  D-doubling: rows 0→1→2→3→4 ✓, 4→5 ✗ (3× inserted), 6→7 ✓")
print(f"  D-doubling orbit: length 6 (= ord_9(2))")
print(f"  Missing: 6×=663366 (dr=3), 9×=999999 (dr=9)")
print(f"  All rows are palindromes: RIGHT")
print(f"115511: dr=5, mod 37=34 (C3), 11×10501")
print(f"Null control: wrong seed → wrong pair sums, wrong diffs")
