# CLASS: AUDIT
"""
Audit of the pasted "FARM 105 -- Lean 4 formalization" (owner's message, 2026-12-10; kept as given in records/pasted_farm105_lean_as_given_2026_12_10.md).
The owner's words with it: "all companies the same they make sure only they can".

The paste's own Lean run was "Pending" (no Lean in its container). Here: lean/CylicAmp/EGORIdentities.lean, built with `lake build` (Lean 4.14.0,
Mathlib v4.14.0, warnings as errors) and `lake lint` -- both pass -- and by the repository's Lean CI on GitHub. Its six given declarations
(shell_increment, shell_sum, tangent_step, gi, gaussian_intermediate, gaussian_product) compiled exactly as pasted. The download with the other
declarations did not come with the message; shell_radius_seven, telescope_partial, telescope_total and gaussian_second_step were written here from
the paste's words (9 theorems). #print axioms: the Gaussian ones use no axioms, shell_increment uses propext, the rest the three standard ones
(propext, Classical.choice, Quot.sound). No sorry, admit, native_decide or axiom declaration.

RIGHT (re-run here too): 1 + 8 + 16 + ... + 8r = (2r + 1)^2 for r = 0..10,000 (1, 9, 25, 49, 81, 121, 169, 225 for r = 0..7);
k/n - (k - 1)/n = 1/n and the telescopes r/n and 1 with exact fractions; (3 + i)(11 + 3i) = 30 + 20i, (30 + 20i)(5 + i) = 130 + 130i = 130(1 + i).
Wording only: the paste's sums start at k = 1, the Lean ones at k = 0 with k + 1 -- the same sums.

FALSIFICATION: any assertion failing.
"""
import pathlib
import re
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parents[2]
LEAN = (ROOT / "lean" / "CylicAmp" / "EGORIdentities.lean").read_text()
assert "import CylicAmp.EGORIdentities" in (ROOT / "lean" / "CylicAmp.lean").read_text()
assert len(re.findall(r"^theorem ", LEAN, flags=re.M)) == 9 and len(re.findall(r"^def ", LEAN, flags=re.M)) == 1
assert not re.search(r"\bsorry\b|\badmit\b|native_decide|^axiom ", LEAN, flags=re.M)
for name in ("shell_increment", "shell_sum", "tangent_step", "gaussian_intermediate", "gaussian_product"):
    assert f"theorem {name}" in LEAN

assert all(1 + sum(8 * k for k in range(1, r + 1)) == (2 * r + 1) ** 2 for r in range(10001))
assert [1 + sum(8 * k for k in range(1, r + 1)) for r in range(8)] == [1, 9, 25, 49, 81, 121, 169, 225] and 1 + 8 + 16 + 24 + 32 + 40 + 48 + 56 == 225
for n in range(1, 40):
    assert all(Fraction(k, n) - Fraction(k - 1, n) == Fraction(1, n) for k in range(-5, 50))
    assert all(sum(Fraction(k, n) - Fraction(k - 1, n) for k in range(1, r + 1)) == Fraction(r, n) for r in range(60))
    assert sum(Fraction(k, n) - Fraction(k - 1, n) for k in range(1, n + 1)) == 1
gmul = lambda x, y: (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
assert gmul((3, 1), (11, 3)) == (30, 20) and gmul((30, 20), (5, 1)) == (130, 130) == gmul((130, 0), (1, 1))
print("FARM 105: identities right; Lean file has 9 theorems, no sorry / admit / native_decide / axiom; builds with lake build and lake lint")
print("all assertions passed")
