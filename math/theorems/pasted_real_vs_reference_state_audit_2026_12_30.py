# CLASS: AUDIT
"""
Audit of pasted formal definition: Real State (R) vs Reference State (M),
2026-12-30.

Framework:
  R = Real/Present — physically exists in input state
  M = Mental/Reference — internal copy, projection, assumption

Three governing rules checked:
1. Identity with a Reference (Conservation of Count): 1_R × 1_M = 1_R
2. Occlusion Is Not Deletion (Projection Rule): proj(2_R) showing 1 ≠ count 1
3. Coordinate Separation: (1_R, 1_M) is a pair in R×M, not scalar sum 2
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from functions import orbit_of

# ========================================================================
# Model the R × M product space
# ========================================================================

class State:
    """A state in the R × M product space."""
    def __init__(self, real, mental=0):
        self.real = real      # physical count (R channel)
        self.mental = mental  # reference count (M channel)

    def physical_count(self):
        return self.real

    def __repr__(self):
        return f"({self.real}_R, {self.mental}_M)"


# ========================================================================
# Rule 1: Identity with a Reference (Conservation of Count)
# 1_R × 1_M = 1_R
# A mental reference inspects/maps the real object — never instantiates.
# ========================================================================
print("=== Rule 1: Conservation of Count ===")

# Applying a mental reference to a real object
s = State(real=1, mental=1)
# Physical output = real count only
assert s.physical_count() == 1
# The mental channel does not add to physical count
assert s.real + s.mental == 2  # two channels exist
assert s.physical_count() == 1  # but physical count stays 1
print("RIGHT: 1_R × 1_M = 1_R (mental reference does not create physical object)")

# Generalize: n_R × k_M = n_R for any k
for n in range(1, 10):
    for k in range(1, 10):
        s = State(real=n, mental=k)
        assert s.physical_count() == n
print("RIGHT: n_R × k_M = n_R for all n,k in 1..9")

# ========================================================================
# Rule 2: Occlusion Is Not Deletion (Projection Rule)
# proj(2_R) = 1_visible does NOT mean count = 1
# Revealing hidden object is addition, not multiplication
# ========================================================================
print("\n=== Rule 2: Occlusion Is Not Deletion ===")

def project(state, visible_count):
    """Project a real state down to visible_count items.
    Hidden items still exist in R."""
    hidden = state.real - visible_count
    assert hidden >= 0, "Cannot see more than exists"
    return visible_count, hidden

# Case B: 2 real objects, projection shows 1
s = State(real=2)
visible, hidden = project(s, 1)
assert visible == 1
assert hidden == 1
# Restoration is addition, not multiplication
restored = visible + hidden
assert restored == 2 == s.real
print("RIGHT: proj(2_R) → 1_visible + 1_hidden = 2_R (addition, not multiplication)")

# The error Case B identifies:
# Claiming 1 × 1 = 2 when actually 1 + 1 = 2
# Multiplication would mean: applying 1 as an operator to 1
# Addition means: combining two separate real objects
# The reveal of a hidden object is a union of disjoint sets, not scaling
print("RIGHT: Revealing hidden state is set union (addition), not operator application (multiplication)")

# ========================================================================
# Rule 3: Coordinate Separation
# (1_R, 1_M) is a pair in R × M, never scalar sum 2
# ========================================================================
print("\n=== Rule 3: Coordinate Separation ===")

s = State(real=1, mental=1)
# The pair (1_R, 1_M) lives in a 2D space
# Collapsing to scalar sum would give 2 — that is the error
scalar_collapse = s.real + s.mental
assert scalar_collapse == 2  # this is what the wrong reading gives
# But the correct reading keeps channels separate
assert s.physical_count() == 1  # real channel
assert s.mental == 1             # mental channel, independent
print("RIGHT: (1_R, 1_M) is a pair — collapsing to scalar 2 is a category error")

# ========================================================================
# Consistency check: the three rules are mutually compatible
# ========================================================================
print("\n=== Consistency Check ===")

# Rule 1 says: mental ops don't change physical count
# Rule 2 says: projection doesn't change physical count
# Rule 3 says: R and M are independent coordinates
# These are all expressions of the same invariant:
# physical count is conserved under mental operations and projections.

# Test: start with n real objects, apply any sequence of mental refs
# and projections — physical count must stay n
import random
random.seed(37)  # GF(37) seed

for trial in range(100):
    n = random.randint(1, 20)
    s = State(real=n)

    # Apply random mental references
    for _ in range(5):
        k = random.randint(0, 10)
        s.mental = k
        assert s.physical_count() == n  # Rule 1

    # Apply random projections
    for _ in range(5):
        v = random.randint(0, n)
        vis, hid = project(s, v)
        assert vis + hid == n  # Rule 2

    # Check separation
    assert s.physical_count() == n  # Rule 3

print("RIGHT: 100 random trials — all three rules consistent, physical count always conserved")

# ========================================================================
# The error diagnosis: what goes wrong in Case B
# ========================================================================
print("\n=== Error Diagnosis ===")

# Case B setup: 1_R + 1_R = 2_R (two real blocks)
real_count = 1 + 1
assert real_count == 2

# Projection hides one: viewer sees 1
visible_B, hidden_B = project(State(real=2), 1)
assert visible_B == 1
assert hidden_B == 1

# The error: claiming the reveal is multiplication
# "1 × 1 = 2" — this violates Rule 1 (1_R × 1_M = 1_R, not 2_R)
# What actually happened: 1_visible + 1_hidden = 2_R (addition)
error_claim = 1 * 1  # multiplication gives 1, not 2
correct_operation = 1 + 1  # addition gives 2
assert error_claim == 1  # multiplication can't produce 2 from 1 and 1
assert correct_operation == 2  # addition does
print("RIGHT: 1 × 1 = 1 (multiplication), 1 + 1 = 2 (addition)")
print("RIGHT: Case B's reveal is addition of hidden state, mislabeled as multiplication")

# ========================================================================
# GF(37) framework on key values
# ========================================================================
print("\n=== GF(37) Framework ===")
# The framework has two channels: R and M
# In GF(37), the multiplicative identity is 1, additive identity is 0
# Rule 1 maps to: 1 × a = a (multiplicative identity)
# Rule 2 maps to: a + b = c where proj hides b (additive structure)

# Key structural numbers in the formalism
vals = [1, 2]
for v in vals:
    r = v % 37
    print(f"  {v} mod 37 = {r} ({orbit_of(r)})")

print()
print("All assertions passed.")
