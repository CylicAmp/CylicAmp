import Mathlib.Data.Finset.Card
import Mathlib.Tactic

/-!
# The exact-cover certificate for P_m = 1 + 5 * 2^m, and the rule-of-3 subsumption

The owner's specification `EgorExactCover.lean` (2026-12-09), completed: it had three `sorry`, and its
`CoverSystem` took the exponent and rule types as implicit parameters so `Cov` and `ValidCover` did not
elaborate. Here the types are explicit and every proof is complete.

* `general_even_parity_subsumption`, `even_class_subsumed`: if both the class `m₀` and the order `d` of a
  rule are even, every exponent it covers is even, so `3 ∣ P_m`: the rule is inside the rule of 3.
* `cover_lower_bound`: forced rules (one per exponent covered by exactly one rule, injectively) plus one
  rule per residual exponent (families pairwise disjoint) are all needed: `|C| ≥ |E| + |U_res|`.
* `cover_feasible`, `cover_is_least`: the core plus one rule from each family covers, so the bound is exact.
-/

namespace CylicAmp.ExactCover

open Finset

/-- A covering system: exponents `U`, rules `R`, and the exponents `S r` each rule certifies. -/
structure CoverSystem (α β : Type*) [DecidableEq α] [DecidableEq β] where
  /-- the exponents to be covered -/
  U : Finset α
  /-- the rules -/
  R : Finset β
  /-- the exponents a rule certifies composite -/
  S : β → Finset α
  /-- a rule certifies only exponents of the universe -/
  h_cov : ∀ r ∈ R, S r ⊆ U

variable {α β : Type*} [DecidableEq α] [DecidableEq β]

/-- The rules covering the exponent `m`. (`noncomputable`: a specification, not a program; as for
`digitalRoot`, this keeps compiler-generated auxiliary names out of the axiom audit.) -/
noncomputable def Cov (cs : CoverSystem α β) (m : α) : Finset β :=
  cs.R.filter (fun r => m ∈ cs.S r)

/-- A valid cover: rules of the system whose footprints cover the whole universe. -/
def ValidCover (cs : CoverSystem α β) (C : Finset β) : Prop :=
  C ⊆ cs.R ∧ cs.U ⊆ C.biUnion cs.S

/-- For even `m`, `3 ∣ 1 + 5 * 2^m`: `2^m = 4^k ≡ 1 (mod 3)`. -/
theorem general_even_parity_subsumption (m : ℕ) (h_even : Even m) :
    (1 + 5 * 2 ^ m) % 3 = 0 := by
  obtain ⟨k, rfl⟩ := h_even
  have h : 2 ^ (k + k) % 3 = 1 := by
    rw [← two_mul, pow_mul, Nat.pow_mod]
    norm_num
  generalize 2 ^ (k + k) = x at h ⊢
  omega

/-- A rule with even class `m₀` and even order `d` covers only exponents `m₀ + k d` with `3 ∣ P_m`. -/
theorem even_class_subsumed (m₀ d k : ℕ) (h₀ : Even m₀) (hd : Even d) :
    3 ∣ 1 + 5 * 2 ^ (m₀ + k * d) :=
  Nat.dvd_of_mod_eq_zero (general_even_parity_subsumption _ (h₀.add (hd.mul_left k)))

/-- Dual lower bound: with `E` the private witnesses (each covered by exactly one rule, `phi` injective)
and `U_res` the residual exponents (no core rule covers them, their families are pairwise disjoint),
every valid cover has at least `|E| + |U_res|` rules. -/
theorem cover_lower_bound
    (cs : CoverSystem α β)
    (E : Finset α)
    (hE_sub : E ⊆ cs.U)
    (phi : α → β)
    (h_phi_inj : ∀ e₁ ∈ E, ∀ e₂ ∈ E, phi e₁ = phi e₂ → e₁ = e₂)
    (h_phi_unique : ∀ e ∈ E, Cov cs e = {phi e})
    (U_res : Finset α)
    (h_res_disjoint : ∀ e ∈ E, ∀ u ∈ U_res, phi e ∉ Cov cs u)
    (A : α → Finset β)
    (hA_def : ∀ u ∈ U_res, A u = Cov cs u)
    (hA_card : ∀ u ∈ U_res, (A u).card ≥ 1)
    (hA_pairwise_disjoint :
      ∀ u₁ ∈ U_res, ∀ u₂ ∈ U_res, u₁ ≠ u₂ → Disjoint (A u₁) (A u₂)) :
    ∀ C, ValidCover cs C → C.card ≥ E.card + U_res.card := by
  intro C hC
  have h_core_sub : E.image phi ⊆ C := by
    intro r hr
    obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp hr
    obtain ⟨r', hr'C, hr'S⟩ := Finset.mem_biUnion.mp (hC.2 (hE_sub he))
    have hr'_in_cov : r' ∈ Cov cs e := by
      rw [Cov, Finset.mem_filter]
      exact ⟨hC.1 hr'C, hr'S⟩
    rw [h_phi_unique e he, Finset.mem_singleton] at hr'_in_cov
    rw [← hr'_in_cov]
    exact hr'C
  have h_core_card : (E.image phi).card = E.card := by
    apply Finset.card_image_of_injOn
    intro e₁ he₁ e₂ he₂ h
    exact h_phi_inj e₁ he₁ e₂ he₂ h
  have h_res_mem : ∀ u ∈ U_res, ∃ r ∈ C, r ∈ Cov cs u := by
    intro u hu
    obtain ⟨r0, hr0⟩ := Finset.card_pos.mp (Nat.lt_of_lt_of_le Nat.zero_lt_one (hA_card u hu))
    rw [hA_def u hu, Cov, Finset.mem_filter] at hr0
    have hu_U : u ∈ cs.U := cs.h_cov r0 hr0.1 hr0.2
    obtain ⟨r, hrC, hrS⟩ := Finset.mem_biUnion.mp (hC.2 hu_U)
    refine ⟨r, hrC, ?_⟩
    rw [Cov, Finset.mem_filter]
    exact ⟨hC.1 hrC, hrS⟩
  choose g hgC hgCov using h_res_mem
  have h_inj : Function.Injective (fun u : U_res => g u.1 u.2) := by
    intro u₁ u₂ hg
    by_contra hne
    have hne' : u₁.1 ≠ u₂.1 := fun h => hne (Subtype.ext h)
    have hd := hA_pairwise_disjoint u₁.1 u₁.2 u₂.1 u₂.2 hne'
    rw [hA_def u₁.1 u₁.2, hA_def u₂.1 u₂.2] at hd
    refine Finset.disjoint_left.mp hd (hgCov u₁.1 u₁.2) ?_
    have hg' : g u₁.1 u₁.2 = g u₂.1 u₂.2 := hg
    rw [hg']
    exact hgCov u₂.1 u₂.2
  have h_img_sub : U_res.attach.image (fun u => g u.1 u.2) ⊆ C \ E.image phi := by
    intro r hr
    obtain ⟨u, _, rfl⟩ := Finset.mem_image.mp hr
    refine Finset.mem_sdiff.mpr ⟨hgC u.1 u.2, ?_⟩
    intro hmem
    obtain ⟨e, he, hphi⟩ := Finset.mem_image.mp hmem
    refine h_res_disjoint e he u.1 u.2 ?_
    rw [hphi]
    exact hgCov u.1 u.2
  have h_img_card : (U_res.attach.image (fun u => g u.1 u.2)).card = U_res.card := by
    rw [Finset.card_image_of_injective _ h_inj, Finset.card_attach]
  have h_res_ge : U_res.card ≤ (C \ E.image phi).card := by
    rw [← h_img_card]
    exact Finset.card_le_card h_img_sub
  have h_split := Finset.card_sdiff_add_card_eq_card h_core_sub
  omega

/-- The owner's instance: `|E| = 632` and `|U_res| = 5` give `|C| ≥ 637` for every valid cover. -/
theorem opt_exact_cover
    (cs : CoverSystem α β)
    (E : Finset α)
    (hE_sub : E ⊆ cs.U)
    (hE_card : E.card = 632)
    (phi : α → β)
    (h_phi_inj : ∀ e₁ ∈ E, ∀ e₂ ∈ E, phi e₁ = phi e₂ → e₁ = e₂)
    (h_phi_unique : ∀ e ∈ E, Cov cs e = {phi e})
    (U_res : Finset α)
    (h_res_card : U_res.card = 5)
    (h_res_disjoint : ∀ e ∈ E, ∀ u ∈ U_res, phi e ∉ Cov cs u)
    (A : α → Finset β)
    (hA_def : ∀ u ∈ U_res, A u = Cov cs u)
    (hA_card : ∀ u ∈ U_res, (A u).card ≥ 1)
    (hA_pairwise_disjoint :
      ∀ u₁ ∈ U_res, ∀ u₂ ∈ U_res, u₁ ≠ u₂ → Disjoint (A u₁) (A u₂)) :
    ∀ C, ValidCover cs C → C.card ≥ 637 := by
  intro C hC
  have := cover_lower_bound cs E hE_sub phi h_phi_inj h_phi_unique U_res h_res_disjoint A hA_def
    hA_card hA_pairwise_disjoint C hC
  omega

/-- Feasibility: the core plus one rule for each residual exponent is a valid cover of size at most
`|E| + |U_res|`, when the core covers everything outside `U_res`. -/
theorem cover_feasible
    (cs : CoverSystem α β)
    (E : Finset α)
    (phi : α → β)
    (h_phi_unique : ∀ e ∈ E, Cov cs e = {phi e})
    (U_res : Finset α)
    (h_core_cover : ∀ e ∈ cs.U, e ∉ U_res → ∃ e' ∈ E, e ∈ cs.S (phi e'))
    (hA_nonempty : ∀ u ∈ U_res, (Cov cs u).Nonempty) :
    ∃ C, ValidCover cs C ∧ C.card ≤ E.card + U_res.card := by
  have h_ex : ∀ u, u ∈ U_res → ∃ r, r ∈ Cov cs u := fun u hu => hA_nonempty u hu
  choose g hg using h_ex
  have h_phi_mem : ∀ e ∈ E, phi e ∈ Cov cs e := by
    intro e he
    rw [h_phi_unique e he]
    exact Finset.mem_singleton_self _
  refine ⟨E.image phi ∪ U_res.attach.image (fun u => g u.1 u.2), ⟨?_, ?_⟩, ?_⟩
  · intro r hr
    rcases Finset.mem_union.mp hr with h | h
    · obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp h
      exact (Finset.mem_filter.mp (h_phi_mem e he)).1
    · obtain ⟨u, _, rfl⟩ := Finset.mem_image.mp h
      exact (Finset.mem_filter.mp (hg u.1 u.2)).1
  · intro e he
    by_cases hres : e ∈ U_res
    · refine Finset.mem_biUnion.mpr ⟨g e hres, Finset.mem_union_right _ ?_, ?_⟩
      · exact Finset.mem_image.mpr ⟨⟨e, hres⟩, Finset.mem_attach _ _, rfl⟩
      · exact (Finset.mem_filter.mp (hg e hres)).2
    · obtain ⟨e', he', hS⟩ := h_core_cover e he hres
      exact Finset.mem_biUnion.mpr ⟨phi e', Finset.mem_union_left _ (Finset.mem_image_of_mem phi he'), hS⟩
  · calc (E.image phi ∪ U_res.attach.image (fun u => g u.1 u.2)).card
        ≤ (E.image phi).card + (U_res.attach.image (fun u => g u.1 u.2)).card :=
          Finset.card_union_le _ _
      _ ≤ E.card + U_res.card := by
          refine Nat.add_le_add Finset.card_image_le ?_
          calc (U_res.attach.image (fun u => g u.1 u.2)).card ≤ U_res.attach.card :=
                Finset.card_image_le
            _ = U_res.card := Finset.card_attach

/-- The exact optimum: under the premises of both bounds, 637 is the least size of a valid cover. -/
theorem cover_is_least
    (cs : CoverSystem α β)
    (E : Finset α)
    (hE_sub : E ⊆ cs.U)
    (hE_card : E.card = 632)
    (phi : α → β)
    (h_phi_inj : ∀ e₁ ∈ E, ∀ e₂ ∈ E, phi e₁ = phi e₂ → e₁ = e₂)
    (h_phi_unique : ∀ e ∈ E, Cov cs e = {phi e})
    (U_res : Finset α)
    (h_res_card : U_res.card = 5)
    (h_res_disjoint : ∀ e ∈ E, ∀ u ∈ U_res, phi e ∉ Cov cs u)
    (h_core_cover : ∀ e ∈ cs.U, e ∉ U_res → ∃ e' ∈ E, e ∈ cs.S (phi e'))
    (A : α → Finset β)
    (hA_def : ∀ u ∈ U_res, A u = Cov cs u)
    (hA_card : ∀ u ∈ U_res, (A u).card ≥ 1)
    (hA_pairwise_disjoint :
      ∀ u₁ ∈ U_res, ∀ u₂ ∈ U_res, u₁ ≠ u₂ → Disjoint (A u₁) (A u₂)) :
    IsLeast {n | ∃ C, ValidCover cs C ∧ C.card = n} 637 := by
  have hlow := opt_exact_cover cs E hE_sub hE_card phi h_phi_inj h_phi_unique U_res h_res_card
    h_res_disjoint A hA_def hA_card hA_pairwise_disjoint
  have hne : ∀ u ∈ U_res, (Cov cs u).Nonempty := by
    intro u hu
    have h1 := hA_card u hu
    rw [hA_def u hu] at h1
    exact Finset.card_pos.mp (Nat.lt_of_lt_of_le Nat.zero_lt_one h1)
  obtain ⟨C, hC, hcard⟩ := cover_feasible cs E phi h_phi_unique U_res h_core_cover hne
  refine ⟨⟨C, hC, ?_⟩, ?_⟩
  · have := hlow C hC
    omega
  · rintro n ⟨C', hC', rfl⟩
    exact hlow C' hC'

end CylicAmp.ExactCover
