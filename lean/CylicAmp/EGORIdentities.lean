/-
FARM 105 (owner's paste, 2026-12-10): the three EGOR identities in Lean 4.
The theorems `shell_increment`, `shell_sum`, `tangent_step`, `gi`, `gaussian_intermediate` and `gaussian_product` are as the paste gives them.
The paste's download (EGORIdentities.lean) did not come with the message; `shell_radius_seven`, `telescope_partial`, `telescope_total` and
`gaussian_second_step` state what the paste describes in words (1 + 8 + 16 + ... + 56 = 225, the partial and total telescoping sums,
(30 + 20i)(5 + i) = 130 + 130i) and are written here.
-/
import Mathlib.Tactic
import Mathlib.NumberTheory.Zsqrtd.Basic

namespace EGOR

/-- One shell: the square of side 2(r+1)+1 is the square of side 2r+1 plus the 8(r+1) cells of the next ring. -/
theorem shell_increment (r : ℕ) :
    (2 * (r + 1) + 1)^2 =
    (2 * r + 1)^2 + 8 * (r + 1) := by
  ring

/-- The square-shell identity: 1 + sum_{k=1}^{r} 8k = (2r+1)^2. -/
theorem shell_sum (r : ℕ) :
    1 + (∑ k ∈ Finset.range r, 8 * (k + 1)) =
      (2 * r + 1)^2 := by
  induction r with
  | zero => simp
  | succ r ih =>
      change
        1 + (∑ k ∈ Finset.range (r + 1),
          8 * (k + 1)) = (2 * (r + 1) + 1)^2
      rw [Finset.sum_range_succ, ← add_assoc, ih]
      exact (shell_increment r).symm

/-- Radius 7: 1 + 8 + 16 + 24 + 32 + 40 + 48 + 56 = 225 = 15^2. -/
theorem shell_radius_seven :
    1 + (∑ k ∈ Finset.range 7, 8 * (k + 1)) = 225 := by
  rw [shell_sum]; norm_num

/-- One step of the telescope: k/n - (k-1)/n = 1/n. -/
theorem tangent_step (k n : ℚ) :
    k / n - (k - 1) / n = 1 / n := by
  rw [← sub_div, show k - (k - 1) = 1 by ring]

/-- The partial telescope: sum_{k=1}^{r} (k/n - (k-1)/n) = r/n. -/
theorem telescope_partial (r : ℕ) (n : ℚ) :
    ∑ k ∈ Finset.range r, (((k : ℚ) + 1) / n - (k : ℚ) / n) = (r : ℚ) / n := by
  have h := Finset.sum_range_sub (fun k : ℕ => (k : ℚ) / n) r
  simpa using h

/-- The total telescope: for n ≠ 0, sum_{k=1}^{n} (k/n - (k-1)/n) = 1. -/
theorem telescope_total (n : ℕ) (hn : n ≠ 0) :
    ∑ k ∈ Finset.range n, (((k : ℚ) + 1) / n - (k : ℚ) / n) = 1 := by
  rw [telescope_partial]
  exact div_self (Nat.cast_ne_zero.mpr hn)

/-- The Gaussian integer a + b i, in Mathlib's ring Z[sqrt(-1)]. -/
def gi (a b : ℤ) : Zsqrtd (-1) := ⟨a, b⟩

/-- (3 + i)(11 + 3i) = 30 + 20i. -/
theorem gaussian_intermediate :
    gi 3 1 * gi 11 3 = gi 30 20 := by
  decide

/-- (30 + 20i)(5 + i) = 130 + 130i. -/
theorem gaussian_second_step :
    gi 30 20 * gi 5 1 = gi 130 130 := by
  decide

/-- (3 + i)(11 + 3i)(5 + i) = 130(1 + i). -/
theorem gaussian_product :
    gi 3 1 * gi 11 3 * gi 5 1 =
      gi 130 0 * gi 1 1 := by
  decide

end EGOR

#print axioms EGOR.shell_increment
#print axioms EGOR.shell_sum
#print axioms EGOR.shell_radius_seven
#print axioms EGOR.tangent_step
#print axioms EGOR.telescope_partial
#print axioms EGOR.telescope_total
#print axioms EGOR.gaussian_intermediate
#print axioms EGOR.gaussian_second_step
#print axioms EGOR.gaussian_product
