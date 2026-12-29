import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

namespace EGOR.Harvest37.Verified

/-- The finite field with 37 elements. -/
abbrev F37 := ZMod 37

/-- The quadratic form Q(x,y) = x² - y² over F37. -/
noncomputable def Q37 (x y : F37) : F37 :=
  x * x - y * y

/-- The linear operator T = [[35,22],[22,35]] acting on F37 × F37. -/
noncomputable def actT (v : F37 × F37) : F37 × F37 :=
  (35 * v.1 + 22 * v.2,
   22 * v.1 + 35 * v.2)

/-- RRE-001: determinant-one certificate. -/
theorem det_T37 :
    (35 * 35 - 22 * 22 : F37) = 1 := by
  decide

/-- Reciprocal eigenvalue certificate. -/
theorem eigenvalues_T37 :
    (35 + 22 : F37) = 20 ∧
    (35 - 22 : F37) = 13 ∧
    (20 * 13 : F37) = 1 := by
  decide

/-- RRE-002: exact-order witnesses for 20. -/
theorem ord_eigenvalue_20 :
    (20 ^ 36 : F37) = 1 ∧
    (20 ^ 18 : F37) ≠ 1 ∧
    (20 ^ 12 : F37) ≠ 1 := by
  decide

/-- RRE-002: exact-order witnesses for 13. -/
theorem ord_eigenvalue_13 :
    (13 ^ 36 : F37) = 1 ∧
    (13 ^ 18 : F37) ≠ 1 ∧
    (13 ^ 12 : F37) ≠ 1 := by
  decide

/-- Diagonal coordinate transformation. -/
noncomputable def diag (v : F37 × F37) : F37 × F37 :=
  (v.1 + v.2, v.1 - v.2)

/-- Inverse diagonal coordinate transformation. -/
noncomputable def undiag (v : F37 × F37) : F37 × F37 :=
  (19 * (v.1 + v.2),
   19 * (v.1 - v.2))

theorem inverse_two :
    (2 * 19 : F37) = 1 := by
  decide

/-- Diagonal coordinates preserve all information. -/
theorem undiag_diag (v : F37 × F37) :
    undiag (diag v) = v := by
  apply Prod.ext
  · change
      19 * ((v.1 + v.2) + (v.1 - v.2)) = v.1
    calc
      _ = (2 * 19 : F37) * v.1 := by ring
      _ = v.1 := by rw [inverse_two, one_mul]
  · change
      19 * ((v.1 + v.2) - (v.1 - v.2)) = v.2
    calc
      _ = (2 * 19 : F37) * v.2 := by ring
      _ = v.2 := by rw [inverse_two, one_mul]

theorem diag_injective :
    Function.Injective diag := by
  intro v w h
  calc
    v = undiag (diag v) := (undiag_diag v).symm
    _ = undiag (diag w) := congrArg undiag h
    _ = w := undiag_diag w

/-- Explicit diagonalization bridge. -/
theorem actT_diag_step (v : F37 × F37) :
    diag (actT v) =
      (20 * (diag v).1, 13 * (diag v).2) := by
  have h1 : (35 + 22 : F37) = 20 := by decide
  have h2 : (35 - 22 : F37) = 13 := by decide
  apply Prod.ext
  · change
      (35 * v.1 + 22 * v.2) +
      (22 * v.1 + 35 * v.2) =
      20 * (v.1 + v.2)
    calc
      _ = (35 + 22) * (v.1 + v.2) := by ring
      _ = _ := by rw [h1]
  · change
      (35 * v.1 + 22 * v.2) -
      (22 * v.1 + 35 * v.2) =
      13 * (v.1 - v.2)
    calc
      _ = (35 - 22) * (v.1 - v.2) := by ring
      _ = _ := by rw [h2]

/-- Diagonal action at every iteration. -/
theorem actT_iter_diag
    (k : ℕ) (v : F37 × F37) :
    diag (actT^[k] v) =
      (20 ^ k * (diag v).1,
       13 ^ k * (diag v).2) := by
  induction k with
  | zero =>
    simp
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    rw [actT_diag_step, ih]
    apply Prod.ext
    · simp only [pow_succ]
      ring
    · simp only [pow_succ]
      ring

/-- Pointwise full-period closure. -/
theorem actT_pow36 (v : F37 × F37) :
    actT^[36] v = v := by
  apply diag_injective
  rw [actT_iter_diag]
  rw [ord_eigenvalue_20.1]
  rw [ord_eigenvalue_13.1]
  simp

/-- Function-level full-period closure. -/
theorem actT_pow36_id :
    actT^[36] = id := by
  funext v
  exact actT_pow36 v

/-- Maximal proper divisor witnesses (via eigenbasis, not full evaluation). -/
theorem actT_exact_order_witness :
    actT^[18] (1, 1) ≠ (1, 1) ∧
    actT^[12] (1, 1) ≠ (1, 1) := by
  have neg1_ne : (-(1 : F37)) ≠ 1 := by decide
  constructor
  · intro h
    rw [actT_pow18_neg] at h
    exact neg1_ne (congr_arg Prod.fst h)
  · intro h
    have hd := congr_arg diag h
    rw [actT_iter_diag] at hd
    have h12_20 : (20 ^ 12 : F37) = 26 := by decide
    have h12_13 : (13 ^ 12 : F37) = 10 := by decide
    have : diag ((1 : F37), 1) = ((1 : F37) + 1, (1 : F37) - 1) := rfl
    rw [this, h12_20, h12_13] at hd
    have h1 := congr_arg Prod.fst hd
    simp only at h1
    have : (26 : F37) * ((1 : F37) + 1) = (1 : F37) + 1 := h1
    have : (25 : F37) * ((1 : F37) + 1) = 0 := by linarith
    exact absurd this (by decide)

/-- Function-level nonidentity at exponent 18. -/
theorem actT_pow18_ne_id :
    actT^[18] ≠ id := by
  intro h
  apply actT_exact_order_witness.1
  exact congrFun h (1, 1)

/-- Function-level nonidentity at exponent 12. -/
theorem actT_pow12_ne_id :
    actT^[12] ≠ id := by
  intro h
  apply actT_exact_order_witness.2
  exact congrFun h (1, 1)

/-- Combined exact-order certificate. -/
theorem actT_order36_certificate :
    actT^[36] = id ∧
    actT^[18] ≠ id ∧
    actT^[12] ≠ id := by
  exact ⟨actT_pow36_id,
         actT_pow18_ne_id,
         actT_pow12_ne_id⟩

/-- RRE-006: quadratic-form invariance. -/
theorem Q37_invariant (x y : F37) :
    Q37 (actT (x, y)).1
        (actT (x, y)).2 = Q37 x y := by
  dsimp [Q37, actT]
  calc
    (35 * x + 22 * y) * (35 * x + 22 * y) -
    (22 * x + 35 * y) * (22 * x + 35 * y)
        =
    (35 * 35 - 22 * 22) * (x * x - y * y) := by
      ring
    _ = 1 * (x * x - y * y) := by
      rw [det_T37]
    _ = x * x - y * y := by ring

/-- Quadratic invariance under arbitrary iteration. -/
theorem Q37_iter_invariant
    (k : ℕ) (v : F37 × F37) :
    Q37 (actT^[k] v).1 (actT^[k] v).2 =
    Q37 v.1 v.2 := by
  induction k with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    have h :=
      Q37_invariant
        (actT^[n] v).1
        (actT^[n] v).2
    exact h.trans ih

/-- RRE-010: input-specific repunit correspondence. -/
theorem repunit_seed_37 :
    (3 * 37 = 111) ∧
    (2 * 111 = 3 * 74) ∧
    (74 = 2 * 37) := by
  omega

/-- General natural-number partition identity. -/
theorem sector_partition_algebra (p : ℕ) :
    p ^ 2 = (2 * p - 1) + (p - 1) ^ 2 := by
  cases p with
  | zero => rfl
  | succ n =>
    have h1 :
        2 * (n + 1) - 1 = 2 * n + 1 := by
      omega
    have h2 :
        n + 1 - 1 = n := by
      omega
    change
      (n + 1) ^ 2 =
      (2 * (n + 1) - 1) + (n + 1 - 1) ^ 2
    rw [h1, h2]
    ring

/-- Order-three scalar subgroup certificate. -/
theorem cubic_subgroup_certificate :
    (20 ^ 12 : F37) = 26 ∧
    (13 ^ 12 : F37) = 10 ∧
    (26 ^ 3 : F37) = 1 ∧
    (10 ^ 3 : F37) = 1 := by
  decide

/-- Order-four scalar subgroup certificate. -/
theorem quartic_subgroup_certificate :
    (20 ^ 9 : F37) = 31 ∧
    (13 ^ 9 : F37) = 6 ∧
    (31 ^ 2 : F37) = -1 ∧
    (6 ^ 2 : F37) = -1 := by
  decide

/-- Half-return on the entire state space. -/
theorem actT_pow18_neg (v : F37 × F37) :
    actT^[18] v = (-v.1, -v.2) := by
  have h20 : (20 ^ 18 : F37) = -1 := by decide
  have h13 : (13 ^ 18 : F37) = -1 := by decide
  apply diag_injective
  rw [actT_iter_diag, h20, h13]
  apply Prod.ext
  · dsimp [diag]
    ring
  · dsimp [diag]
    ring

end EGOR.Harvest37.Verified
