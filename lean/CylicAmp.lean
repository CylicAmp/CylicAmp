-- CylicAmp.lean
-- Lean 4 formalization of the core CylicAmp theorems.
-- Depends on Mathlib4 for ZMod, Nat.Prime, and digit-sum infrastructure.
--
-- Theorems formalized:
--   1. DR_ADDITIVITY      : digitalRoot (a+b) = digitalRoot (digitalRoot a + digitalRoot b)
--   2. DR_PRIME_FILTER    : ∀ p prime > 3, digitalRoot p ∈ {1,2,4,5,7,8}
--   3. TWIN_TRIPARTITE    : ∀ twin prime pair (p,p+2) with p>3,
--                           (DR p, DR (p+2)) ∈ {(2,4),(5,7),(8,1)}
--   4. TWIN_CENTER_DIV6   : ∀ twin prime pair (p,p+2) with p>3, 6 ∣ (p+1)
--
-- Build: requires Mathlib4. Add to lakefile.lean:
--   require mathlib from git "https://github.com/leanprover-community/mathlib4"

import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Nat.Digits
import Mathlib.Tactic
import CylicAmp.ExactCover
import CylicAmp.EGORIdentities
import CylicAmp.Harvest37

-- ---------------------------------------------------------------------------
-- Digital Root definition
-- ---------------------------------------------------------------------------

/-- The digital root of n in base 9: the iterated digit sum that
    stabilizes. Equivalently, DR(n) = if n = 0 then 0 else
    the unique r ∈ {1,...,9} with n ≡ r (mod 9). -/
noncomputable def digitalRoot (n : ℕ) : ℕ :=
  if n = 0 then 0
  else
    let r := n % 9
    if r = 0 then 9 else r

-- Basic lemmas about digitalRoot

/-- Closed form for n ≠ 0: DR(n) = (n - 1) % 9 + 1. Every later proof goes through this. -/
lemma digitalRoot_eq (n : ℕ) (hn : n ≠ 0) :
    digitalRoot n = (n - 1) % 9 + 1 := by
  simp only [digitalRoot, hn, if_false]
  split_ifs with h <;> omega

lemma digitalRoot_mod9 (n : ℕ) (hn : n ≠ 0) :
    (digitalRoot n : ZMod 9) = (n : ZMod 9) := by
  simp only [digitalRoot, hn, if_false]
  by_cases h : n % 9 = 0
  · simp only [h, if_true]
    have h0 : (n : ZMod 9) = 0 :=
      (ZMod.natCast_zmod_eq_zero_iff_dvd n 9).mpr (Nat.dvd_of_mod_eq_zero h)
    rw [h0]
    decide
  · simp only [h, if_false]
    exact ZMod.natCast_mod n 9

-- ---------------------------------------------------------------------------
-- Theorem 1: DR additivity
-- ---------------------------------------------------------------------------

/-- DR is additive: DR(a+b) = DR(DR(a) + DR(b)).
    This follows because DR(n) ≡ n (mod 9) for all n > 0. -/
theorem DR_ADDITIVITY (a b : ℕ) (ha : a ≠ 0) (hb : b ≠ 0) :
    digitalRoot (a + b) = digitalRoot (digitalRoot a + digitalRoot b) := by
  have ea := digitalRoot_eq a ha
  have eb := digitalRoot_eq b hb
  have hab : a + b ≠ 0 := by omega
  have hsum : digitalRoot a + digitalRoot b ≠ 0 := by omega
  rw [digitalRoot_eq (a + b) hab, digitalRoot_eq _ hsum, ea, eb]
  omega

-- ---------------------------------------------------------------------------
-- Theorem 2: DR prime filter
-- ---------------------------------------------------------------------------

/-- For any prime p > 3, p is not divisible by 3.
    Follows from Nat.Prime.coprime_iff_not_dvd and 3 ∣ p → p = 3. -/
lemma prime_gt3_not_dvd3 (p : ℕ) (hp : Nat.Prime p) (hgt : p > 3) :
    ¬ 3 ∣ p := by
  intro h3
  have := hp.eq_one_or_self_of_dvd 3 h3
  omega

/-- For any prime p > 3, p % 9 ∈ {1,2,4,5,7,8}.
    (The values {3,6,9} are all divisible by 3.) -/
theorem DR_PRIME_FILTER (p : ℕ) (hp : Nat.Prime p) (hgt : p > 3) :
    digitalRoot p ∈ ({1, 2, 4, 5, 7, 8} : Finset ℕ) := by
  have hne : p ≠ 0 := Nat.Prime.ne_zero hp
  have hndvd3 : ¬ 3 ∣ p := prime_gt3_not_dvd3 p hp hgt
  rw [digitalRoot_eq p hne]
  simp only [Finset.mem_insert, Finset.mem_singleton]
  omega

-- ---------------------------------------------------------------------------
-- Theorem 3: Twin prime tripartite
-- ---------------------------------------------------------------------------

/-- DR(p + 2) = DR(DR(p) + 2) for p ≠ 0. -/
lemma twin_dr_step (p : ℕ) (hp : p ≠ 0) :
    digitalRoot (p + 2) = digitalRoot (digitalRoot p + 2) := by
  exact DR_ADDITIVITY p 2 hp (by norm_num)

/-- The three valid DR pairs for twin primes p > 3. Both p and p + 2 are prime, so both digital roots
    lie in {1,2,4,5,7,8} (DR_PRIME_FILTER applied twice); DR(p+2) = DR(p) + 2 reduced, which leaves three pairs. -/
theorem TWIN_TRIPARTITE (p : ℕ) (hp : Nat.Prime p) (hp2 : Nat.Prime (p + 2))
    (hgt : p > 3) :
    (digitalRoot p, digitalRoot (p + 2)) ∈
      ({(2, 4), (5, 7), (8, 1)} : Finset (ℕ × ℕ)) := by
  have h1 := DR_PRIME_FILTER p hp hgt
  have h2 := DR_PRIME_FILTER (p + 2) hp2 (by omega)
  have e1 := digitalRoot_eq p (by omega)
  have e2 := digitalRoot_eq (p + 2) (by omega)
  simp only [Finset.mem_insert, Finset.mem_singleton, Prod.mk.injEq] at h1 h2 ⊢
  omega

-- ---------------------------------------------------------------------------
-- Theorem 4: Twin prime center divisible by 6
-- ---------------------------------------------------------------------------

/-- For any prime p > 3, p ≡ 1 or 5 (mod 6). -/
lemma prime_gt3_mod6 (p : ℕ) (hp : Nat.Prime p) (hgt : p > 3) :
    p % 6 = 1 ∨ p % 6 = 5 := by
  have h2 : ¬ 2 ∣ p := by
    intro h
    have := hp.eq_one_or_self_of_dvd 2 h
    omega
  have h3 : ¬ 3 ∣ p := prime_gt3_not_dvd3 p hp hgt
  omega

/-- For any twin prime pair (p, p+2) with p > 3, 6 ∣ (p+1). -/
theorem TWIN_CENTER_DIV6 (p : ℕ) (hp : Nat.Prime p) (hp2 : Nat.Prime (p + 2))
    (hgt : p > 3) : 6 ∣ (p + 1) := by
  -- p ≡ 1 or 5 (mod 6)
  -- If p ≡ 1 (mod 6): p+2 ≡ 3 (mod 6) → 3 | p+2 → p+2 = 3 (prime) → p=1, not prime. Contradiction.
  -- So p ≡ 5 (mod 6) ≡ -1 (mod 6), hence p+1 ≡ 0 (mod 6).
  have hmod := prime_gt3_mod6 p hp hgt
  rcases hmod with h | h
  · -- p ≡ 1 (mod 6): then p+2 ≡ 3 (mod 6), so 3 | p+2
    exfalso
    have h3 : 3 ∣ p + 2 := by omega
    have := hp2.eq_one_or_self_of_dvd 3 h3
    omega
  · -- p ≡ 5 (mod 6): then p+1 ≡ 0 (mod 6)
    exact Nat.dvd_of_mod_eq_zero (by omega)

-- ---------------------------------------------------------------------------
-- Theorem 5: the owner's walk -- a twin pair only at place 3 (added 2026-12-21)
-- ---------------------------------------------------------------------------

/-- The owner's walk (owner_work #403, #410; tools/owner_engine.py): at n, behind + yourself = 2n - 1 and
    yourself + right = 2n + 1. From n = 3 on both can be prime only at place 3 of 1 2 3, that is when 3 ∣ n:
    at place 1 the multiple of 3 is 2n + 1, at place 2 it is 2n - 1, and either is larger than 3. -/
theorem WALK_PLACE_THREE (n : ℕ) (hn : 3 ≤ n) (h1 : Nat.Prime (2 * n - 1)) (h2 : Nat.Prime (2 * n + 1)) :
    3 ∣ n := by
  have hmod : n % 3 = 0 ∨ n % 3 = 1 ∨ n % 3 = 2 := by omega
  rcases hmod with h | h | h
  · exact Nat.dvd_of_mod_eq_zero h
  · -- place 1: 3 ∣ 2n + 1 and 2n + 1 ≥ 7
    exfalso
    have h3 : 3 ∣ 2 * n + 1 := by omega
    have := h2.eq_one_or_self_of_dvd 3 h3
    omega
  · -- place 2: 3 ∣ 2n - 1 and 2n - 1 ≥ 5
    exfalso
    have h3 : 3 ∣ 2 * n - 1 := by omega
    have := h1.eq_one_or_self_of_dvd 3 h3
    omega

#print axioms DR_ADDITIVITY
#print axioms DR_PRIME_FILTER
#print axioms TWIN_TRIPARTITE
#print axioms TWIN_CENTER_DIV6
#print axioms WALK_PLACE_THREE

-- ---------------------------------------------------------------------------
-- Summary comment
-- ---------------------------------------------------------------------------

/-
  Theorems proven:
    DR_ADDITIVITY     : DR(a+b) = DR(DR(a)+DR(b))     [Z/9Z congruence]
    DR_PRIME_FILTER   : prime p>3 → DR(p)∈{1,2,4,5,7,8}  [3∤p for p>3 prime]
    TWIN_TRIPARTITE   : twin pair (p,p+2), p>3 → DR pair ∈{(2,4),(5,7),(8,1)}
    TWIN_CENTER_DIV6  : twin pair (p,p+2), p>3 → 6∣(p+1)
    WALK_PLACE_THREE  : n ≥ 3, 2n-1 and 2n+1 prime → 3∣n   [the owner's walk: a twin pair only at place 3; 2026-12-21]

  On every push the Lean CI audits all declarations under CylicAmp (52 on 2026-12-20, Lean CI #159; 53 with
  WALK_PLACE_THREE, local `lake build`, `lake lint` and axiom-audit 2026-12-21), all within
  propext, Classical.choice, Quot.sound; the #print axioms lines above put each core theorem's axioms in the build log.

  Machine-checked 2026-12-05 with Lean v4.14.0 / Mathlib v4.14.0: `lake build` (warnings are errors), `lake lint`
  and axiom-audit (axioms used: propext, Classical.choice, Quot.sound; 13 declarations audited). The helper
  digitalRoot_eq (DR n = (n - 1) % 9 + 1 for n ≠ 0) carries every proof; omega closes the arithmetic.
  TWIN_TRIPARTITE needs BOTH primes: DR(p) = 1 would give DR(p + 2) = 3, which only a multiple of 3 can have.
  Run the same checks locally with lean/check.sh.

  Next target for Lean 4:
    CONSTELLATION_DR_THEOREM: if {c±1,c±11,c±13} all prime,
    then the three DR pairs cover exactly {(2,4),(5,7),(8,1)}.
    Proof: DR(12)=3, the +3 map cycles {2,5,8}→{5,8,2}→{8,2,5}.
    This follows from DR_ADDITIVITY + TWIN_TRIPARTITE.
-/
