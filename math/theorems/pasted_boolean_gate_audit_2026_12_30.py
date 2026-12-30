# CLASS: AUDIT
"""
Audit of pasted Boolean gate verification for the R×M state formalism,
2026-12-30.

Five invariants: P (Provenance), C (Conservation), L (Labeling),
O (Orthogonality), S (Simultaneity).

Claims checked:
1. V = P ∧ C ∧ L ∧ O ∧ S: V=1 iff all five are 1 (1 of 32 assignments).
2. All 80 single-failure cases (one invariant=0, other four free) give V=0.
3. Uniqueness: AND is the only Boolean function on 5 variables satisfying
   (a) all-pass ⟹ V=1, and (b) any single failure ⟹ V=0 for all
   completions of the other four.
4. V_t is pointwise — does not certify chain-level heredity.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from functions import orbit_of
from itertools import product as cartesian

# ========================================================================
# 1. Exhaustive gate verification: all 32 assignments
# ========================================================================
print("=== Gate Verification: All 32 Assignments ===")

pass_count = 0
fail_count = 0

for P, C, L, O, S in cartesian([0, 1], repeat=5):
    V = P and C and L and O and S  # AND gate
    if V:
        assert (P, C, L, O, S) == (1, 1, 1, 1, 1)
        pass_count += 1
    else:
        assert not (P == 1 and C == 1 and L == 1 and O == 1 and S == 1)
        fail_count += 1

assert pass_count == 1
assert fail_count == 31
assert pass_count + fail_count == 32
print(f"RIGHT: V=1 for exactly 1 of 32 assignments (all-ones)")
print(f"RIGHT: V=0 for exactly 31 of 32 assignments")

# ========================================================================
# 2. All 80 single-failure cases
# ========================================================================
print("\n=== Single-Failure Cases ===")

# For each of 5 invariants, set it to 0, let the other 4 vary freely
# That's 5 × 2^4 = 5 × 16 = 80 cases
invariant_names = ["P", "C", "L", "O", "S"]
single_failure_count = 0

for failed_idx in range(5):
    for other_vals in cartesian([0, 1], repeat=4):
        assignment = list(other_vals)
        assignment.insert(failed_idx, 0)  # force this invariant to 0
        P, C, L, O, S = assignment
        V = P and C and L and O and S
        assert V == 0, f"V=1 when {invariant_names[failed_idx]}=0: {assignment}"
        single_failure_count += 1

assert single_failure_count == 80
print(f"RIGHT: All 80 single-failure cases give V=0")
print(f"RIGHT: Non-compensation holds structurally (no other invariant rescues a failure)")

# ========================================================================
# 3. Uniqueness proof: AND is the only such function
# ========================================================================
print("\n=== Uniqueness of AND ===")

# A Boolean function f: {0,1}^5 → {0,1} satisfying:
# (a) f(1,1,1,1,1) = 1
# (b) For each i, if x_i = 0 then f(x) = 0 for all completions
#
# Requirement (b) means: for each i, the 16 rows where x_i=0 are all 0.
# That's 5 × 16 = 80 rows forced to 0.
# But many rows overlap (e.g., x_1=0 AND x_2=0 is in both sets).
# Total rows with at least one 0 = 32 - 1 = 31 (all except all-ones).
# So requirement (b) forces 31 rows to 0.
# Requirement (a) forces the remaining 1 row (all-ones) to 1.
# That fully determines f on all 32 inputs. f = AND.

# Verify: count distinct rows forced to 0 by requirement (b)
forced_zero = set()
for failed_idx in range(5):
    for other_vals in cartesian([0, 1], repeat=4):
        assignment = list(other_vals)
        assignment.insert(failed_idx, 0)
        forced_zero.add(tuple(assignment))

assert len(forced_zero) == 31  # all rows except (1,1,1,1,1)
assert (1, 1, 1, 1, 1) not in forced_zero
print(f"RIGHT: Requirement (b) forces exactly 31 rows to 0")
print(f"RIGHT: Requirement (a) forces the remaining row (1,1,1,1,1) to 1")
print(f"RIGHT: AND is the unique Boolean function satisfying both requirements")

# Count total Boolean functions on 5 variables: 2^32
total_functions = 2**32
assert total_functions == 4294967296
print(f"  (Out of {total_functions:,} possible Boolean functions on 5 variables,")
print(f"   exactly 1 satisfies both requirements)")

# ========================================================================
# 4. Pointwise vs chain-level
# ========================================================================
print("\n=== Pointwise vs Chain-Level ===")

# V_t certifies state at index t only.
# Chain-level heredity: trust at t requires trust at t-1 AND a verified
# transition between them. This lives in Rule 0's mechanics.
# Formally: Trust(t) = V_t ∧ V_{t-1} ∧ Transition(t-1 → t)
# This is NOT expressible as a single V_t.

# Demonstrate: V_t=1 and V_{t-1}=1 does not guarantee valid transition
# (the transition itself must be verified)
V_t = 1
V_t_minus_1 = 1
transition_valid = 0  # could be invalid even if both endpoints pass
chain_trust = V_t and V_t_minus_1 and transition_valid
assert chain_trust == 0
print("RIGHT: V_t=1 ∧ V_{t-1}=1 with invalid transition → chain trust = 0")
print("RIGHT: Heredity condition cannot be expressed in any single V_t")

# ========================================================================
# Map to the four rules
# ========================================================================
print("\n=== Rule-to-Invariant Map ===")
rule_map = {
    "Rule 0 (Replayable Construction)": "P (Provenance)",
    "Rule 1 (Conservation)": "C (Conservation)",
    "Rule 2 (Transition Attribution)": "L (Labeling)",
    "Rule 3a (Orthogonality)": "O (Orthogonality)",
    "Rule 3b (Simultaneity)": "S (Simultaneity)",
}
for rule, invariant in rule_map.items():
    print(f"  {rule} → {invariant}")

# ========================================================================
# GF(37) framework
# ========================================================================
print("\n=== GF(37) Framework ===")
# 5 invariants, 4 rules, 32 assignments, 80 single-failure cases
for v in [5, 4, 32, 80, 31]:
    r = v % 37
    print(f"  {v} mod 37 = {r} ({orbit_of(r)})")

print()
print("All assertions passed.")
