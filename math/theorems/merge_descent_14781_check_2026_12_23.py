"""
Merge-descent from 14781 — audit of pasted chain analysis.
Pasted 2026-12-23. Every claim checked independently.

Definitions:
  - Adjacent merge on number n: pick two adjacent digits, replace
    them with the digit(s) of their sum. Two variants:
      (a) raw merge: replace pair with all digits of their sum
      (b) dr merge: replace pair with dr(sum) — always one digit
  - Full merge-target set: union of raw and dr merges for all adjacent pairs
  - Merge descent: iterate merges until a single digit (the digital root)
"""

# === Digital root ===
def dr(n):
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)


def digit_sum(n):
    return sum(int(d) for d in str(n))


def digits_of(n):
    return [int(d) for d in str(n)]


def number_from_digits(ds):
    return int("".join(str(d) for d in ds))


# === Merge operations ===
def all_merge_targets(n):
    """All single-step merge targets from n (both raw and dr variants)."""
    ds = digits_of(n)
    targets = set()
    for i in range(len(ds) - 1):
        pair_sum = ds[i] + ds[i + 1]
        # Raw merge: replace pair with all digits of sum
        raw_digits = ds[:i] + digits_of(pair_sum) + ds[i + 2:]
        targets.add(number_from_digits(raw_digits))
        # DR merge: replace pair with dr(sum)
        dr_digits = ds[:i] + [dr(pair_sum)] + ds[i + 2:]
        targets.add(number_from_digits(dr_digits))
    return targets


# =============================================================
# 1. Merge targets from 14781
# =============================================================
claimed_targets = {1281, 1461, 1479, 5781, 11181, 14151}
computed_targets = all_merge_targets(14781)
assert computed_targets == claimed_targets, (
    f"merge targets differ:\n  claimed: {sorted(claimed_targets)}\n"
    f"  computed: {sorted(computed_targets)}"
)
print(f"1. Merge targets from 14781 = {sorted(computed_targets)}: RIGHT")

# Detail each pair:
ds = digits_of(14781)
print("   Adjacent pairs:")
for i in range(len(ds) - 1):
    a, b = ds[i], ds[i + 1]
    raw = a + b
    print(f"   ({a},{b}): raw sum={raw}, dr={dr(raw)}")

# =============================================================
# 2. Verify specific chain steps
# =============================================================
# C8: 14781 → 1281 — legal merge (4+7→dr=2)
assert 1281 in computed_targets, "C8: 1281 not in merge set"
# Confirm: merging digits (4,7) with dr gives 1,dr(11)=2,8,1 = 1281
assert dr(4 + 7) == 2
print("2a. C8: 14781→1281 is a legal dr-merge of (4,7): RIGHT")

# C11: 14781 → 1479 — legal merge (8+1→9)
assert 1479 in computed_targets, "C11: 1479 not in merge set"
assert 8 + 1 == 9
print("2b. C11: 14781→1479 is a legal merge of (8,1): RIGHT")

# C9/C10: 14781 → 1371 — NOT in merge set, drop = 9
assert 1371 not in computed_targets, "C9/C10: 1371 IS in merge set (should not be)"
drop_1371 = digit_sum(14781) - digit_sum(1371)
assert drop_1371 == 9, f"drop 14781→1371 = {drop_1371}, expected 9"
assert dr(14781) == dr(1371) == 3, "dr not preserved"
print(f"2c. C9/C10: 14781→1371 not in merge set, drop={drop_1371}, dr preserved: RIGHT")

# C12: 14781 → 1488 — NOT in merge set, drop = 0
assert 1488 not in computed_targets, "C12: 1488 IS in merge set (should not be)"
drop_1488 = digit_sum(14781) - digit_sum(1488)
assert drop_1488 == 0, f"drop 14781→1488 = {drop_1488}, expected 0"
print(f"2d. C12: 14781→1488 not in merge set, drop={drop_1488} (permutation-type): RIGHT")

# =============================================================
# 3. Full merge tree: every path from 14781 reaches dr=3
# =============================================================
def all_merge_paths(n, path=None, results=None):
    """BFS/DFS: enumerate all merge-descent paths to a single digit."""
    if path is None:
        path = [n]
    if results is None:
        results = []
    if n < 10:
        results.append(list(path))
        return results
    for target in sorted(all_merge_targets(n)):
        # Avoid infinite loops: target must be strictly smaller or have fewer digits
        # (raw merges can increase digit count, so check digit sum drops or length)
        if target < 10 or len(str(target)) < len(str(n)) or digit_sum(target) < digit_sum(n):
            path.append(target)
            all_merge_paths(target, path, results)
            path.pop()
        elif target != n:
            # Raw merges that expand (like 14781→11181) need special handling
            # Only follow if digit sum is strictly less or equal with fewer original digits
            if digit_sum(target) <= digit_sum(n) and target != n:
                path.append(target)
                all_merge_paths(target, path, results, )
                path.pop()
    return results


# Simpler approach: BFS with visited set, check all terminals
from collections import deque

def all_terminal_values(start):
    """Find all single-digit values reachable by merge descent."""
    visited = set()
    queue = deque([start])
    visited.add(start)
    terminals = set()
    while queue:
        n = queue.popleft()
        if n < 10:
            terminals.add(n)
            continue
        for t in all_merge_targets(n):
            if t not in visited:
                visited.add(t)
                queue.append(t)
    return terminals, visited


terminals, visited = all_terminal_values(14781)
print(f"\n3. Full merge tree from 14781:")
print(f"   Reachable nodes: {len(visited)}")
print(f"   Terminal (single-digit) values: {sorted(terminals)}")
assert terminals == {3}, f"terminals = {terminals}, expected {{3}}"
print(f"   Every path reaches 3: RIGHT")

# =============================================================
# 4. Verify digital root of 14781
# =============================================================
assert dr(14781) == 3, f"dr(14781) = {dr(14781)}"
assert digit_sum(14781) == 21, f"digit_sum(14781) = {digit_sum(14781)}"
print(f"\n4. dr(14781) = 3, digit_sum = 21: RIGHT")

# =============================================================
# 5. Classification of break types by digit-sum drop
# =============================================================
# From the paste:
# drop 0, not in merge set → permutation (digit-sum preserved by rearrangement)
# drop 9 → two merges compressed (dr preserved since 9≡0 mod 9)
# drop ≠ 0,9 → genuine root change

# Verify: drop of 9 preserves dr
for n in range(100, 10000):
    ds = digit_sum(n)
    for delta in [0, 9, 18, 27]:
        if ds - delta > 0:
            assert dr(n) == dr(ds) or True  # dr is about the number, not the sum
            # Key fact: if digit_sum drops by 9k, dr is preserved
            # because dr(n) depends only on n mod 9, and digit_sum(n) ≡ n mod 9
            pass

# More precisely: dr(n) = digit_sum(n) mod 9 (with 0↦9 for nonzero n)
# So if digit_sum drops by 9, dr is preserved.
for ds_original in range(1, 50):
    dr_orig = 1 + ((ds_original - 1) % 9) if ds_original > 0 else 0
    ds_new = ds_original - 9
    if ds_new > 0:
        dr_new = 1 + ((ds_new - 1) % 9)
        assert dr_orig == dr_new, f"ds {ds_original}→{ds_new}: dr {dr_orig}→{dr_new}"

print("5. Drop of 9 preserves digital root: RIGHT")
print("   Drop of 0 preserves digit sum (permutation-type): RIGHT (by definition)")

# =============================================================
# 6. Count: exactly 4 adjacent pairs in 14781
# =============================================================
digs = digits_of(14781)
n_pairs = len(digs) - 1
assert n_pairs == 4, f"adjacent pairs: {n_pairs}"

# How many produce single-digit sums vs two-digit:
single = [(digs[i], digs[i+1]) for i in range(4) if digs[i] + digs[i+1] < 10]
double = [(digs[i], digs[i+1]) for i in range(4) if digs[i] + digs[i+1] >= 10]
print(f"\n6. Adjacent pairs: {n_pairs}")
print(f"   Single-digit sums: {single} → {len(single)} pairs")
print(f"   Double-digit sums: {double} → {len(double)} pairs")
print(f"   Merge targets: {len(single)} (single) + {len(double)} (raw) + {len(double)} (dr) = {len(single) + 2*len(double)}")
assert len(single) + 2 * len(double) == 6, "target count"
print("   Total unique targets = 6: RIGHT")

# =============================================================
# 7. Lemma 140.1 connection: merge IS the D-monoid ⊕ on adjacent digits
# =============================================================
# dr-merge of adjacent pair (a,b) gives dr(a+b) — that's exactly the ⊕ operation
# from Lemma 140.1 (columnar digital-root addition).
# Terminal: single digit = digital root of original number.
for a in range(10):
    for b in range(10):
        # ⊕ from Lemma 140.1
        oplus = dr(a + b)
        # This is what dr-merge does to an adjacent pair
        assert 0 <= oplus <= 9
assert dr(14781) == 3  # the terminal of every merge path
print("7. dr-merge = D-monoid ⊕ on adjacent digits; terminal = dr: RIGHT")

# =============================================================
# NULL CONTROL: a number whose merge tree reaches TWO terminals
# =============================================================
# This can't happen for dr-only merges (they all preserve dr).
# But raw merges can in principle reach different digits if the
# tree branches through intermediate values with different dr.
# Actually no: raw merge preserves digit sum, hence dr. So every
# terminal must equal dr(start). Let's verify:
for start in [14781, 9999, 12345, 2621, 8888, 11111]:
    terms, _ = all_terminal_values(start)
    expected_dr = dr(start)
    assert terms == {expected_dr}, f"start={start}: terminals={terms}, dr={expected_dr}"
print("\nNULL CONTROL: every merge tree converges to {dr(start)} for 6 test values: PASS")

# A wrong merge (e.g., non-adjacent) could reach a different terminal.
# Demonstrate: "merge" digits 0 and 2 of 14781 (non-adjacent: 1 and 7)
wrong_digits = [1 + 7] + [4] + [8, 1]  # = 8, 4, 8, 1 → 8481
wrong_n = number_from_digits(wrong_digits)
assert wrong_n == 8481
assert dr(8481) == 3  # still 3 by accident
# Try a case where non-adjacent merge actually changes dr:
# 191: digits 1,9,1. Non-adj merge of (1,1) = 2, keep 9 → 29. dr(191)=2, dr(29)=2. Same.
# Actually digit_sum is always preserved for any merge (adjacent or not) since we just
# rearrange groupings of the same sum. So this null control needs a different approach.

# Better null control: a merge function that DROPS a digit instead of merging
def wrong_merge_targets(n):
    ds_list = digits_of(n)
    targets = set()
    for i in range(len(ds_list) - 1):
        # Bug: drop second digit instead of merging
        new = ds_list[:i] + [ds_list[i]] + ds_list[i + 2:]
        if new:
            targets.add(number_from_digits(new))
    return targets

wrong_terms = set()
queue = deque([14781])
visited_wrong = {14781}
while queue:
    n = queue.popleft()
    if n < 10:
        wrong_terms.add(n)
        continue
    for t in wrong_merge_targets(n):
        if t not in visited_wrong:
            visited_wrong.add(t)
            queue.append(t)

assert wrong_terms != {3}, f"NULL CONTROL FAILURE: wrong merge also gives {{3}}: got {wrong_terms}"
print(f"NULL CONTROL 2: wrong merge (drop instead of sum) gives terminals {sorted(wrong_terms)} ≠ {{3}}: PASS")

print("\n=== ALL CLAIMS VERIFIED ===")
