# Master framework — corrected record (2026-11-28)

One place for the framework as the two pasted master handoffs of 2026-11-28 lay it out, with every value checked and
every correction applied. Each line points to the file that checks it. Nothing here is new mathematics; it is the
handoffs, corrected, in one document.

Checks: `math/theorems/pasted_master_framework_handoff_audit_2026_11_28.py` (version 1) and
`math/theorems/pasted_master_framework_handoff_v2_audit_2026_11_28.py` (version 2). Both run in CI.

**Notation.** τ(n) in the handoffs is the **digit sum** (the "gate"), not the number of divisors. D₉ is the digital
root. F₀ = {3, 6, 9}, F₁ = {1, 4, 7}, F₂ = {2, 5, 8}. D₉ takes the values 1..9, with 9 standing for remainder 0; as a
map to Z/9 it is n → n mod 9, and the digit sum S is a separate step (S(75) = 12, S(12) = 3, D₉(75) = 3). Added
2026-11-30: `math/theorems/pasted_dr_repdigit_crt_corrections_audit_2026_11_30.py` (also 49 × 11…1 = 5 4…4 39 for k ≥ 2).

---

## I. Operators and principles

| Item | Status |
|---|---|
| Keep the intermediate digit sum: 797 → 23 → 5 | right |
| X and its flip share the digit sum; X − flip divides by 9 | right (forced) |
| ~~X + flip always lands in F₂~~ → **the root of X + flip is twice the root of X** (12 + 21 = 33 → 6, 14 + 41 = 55 → 1) | corrected |
| Carry-free column add ⊕: 2357 ⊕ 2481 → 4748 → 23 | right |
| Triangle layer 0 1 3 6 between: 4875 → 24 → 6, shift +1, shift vector [0, +1, +3, −3] | right |
| Comma oscillator ψ(n) = ((n − 1) mod 3) + 1: on 1..15, five triplets of 6, total 30 → 3 | right |
| 432 = 2⁴ × 3³ | right; **how the 4 × 3 hand register gives 432 is missing** |
| ~~Four-cell diagonal 7372 → 29 → 11 → 2~~ → **7 + 3 + 7 + 2 = 19 → 10 → 1** | corrected |
| The owner's column stack (lines laid under each other, each column's root kept) | `owner_5151_1515_column_stack_2026_11_17.py` |
| Cut in half, add up, mirror (9240.5 → 94801 \| 10849) | `owner_12_1_21_and_9240_5_build_out_2026_11_28.py` |

## II. Targets

- **Target 1** [41, 127]: the 17 primes between add their digits to **167 = 2⁻¹ by 333** (2 × 167 = 334); with 41 → 5
  and 127 → 10 the total is **182 = 2 × 7 × 13 → 11 → 2**. Right.
- **Target 2** [13, 31] = [p₆, p₁₁]: primes add to 132 = 4 × 33; 31 − 13 = 18 (the number of squares by 37); 17, 19,
  23, 29 → 34; total 42 → 6. Right. (Six primes lie between 13 and 31 inclusive; 19 counts the 13th to 31st primes.)
- **Target 3**, stack 42 / 75 / 48 / 24 → 6 / 3 / 3 / 6: 75 + 48 = 123, columns (11, 13) → (2, 4) → 6; sums 66 and
  123, differences 18 and 27; 75 − 42 = 33 = π(137). Right. **Where 75 and 48 come from is missing.**
- **Target 4**, 182 ↔ 281: 182 ⊕ 281 → 373 (prime) → 13 → 4; with 013 between → 386 → 17 → 8; digraphs 18, 82, 28, 81
  stacked → 19, 19 → 1, 1 → 2; 281 − 182 = 99. Right.
- **Target 5**, t981: N = 1,210,112,021 = 12|10|11|20|21 (74 = 2 × 37), root 2, leaves 11 by 37 (order 6),
  N = 73 × 557 × 29761; flip R = 179 × 6715699 leaves 27 = 11⁻¹; N|R = 11 × 163 × 6469 × 1043297422613. Collatz:
  170 and 245 standard steps; **116 and 162 are steps of the shortcut map n → (3n + 1)/2** (peaks 1,815,168,032 and
  38,992,346,540); the odd-to-odd map takes 54 and 83. Right with that label.

## III. EGOR / Φ-engine

- 797 − 524 = 273; 797 = 585 + 212; 797 → 5, 524 → 2, 273 → 3. Right.
- **123 → 222 is the proved equilibrium map** (n − 1, n, n + 1) → (n, n, n) of `theorem_435_equilibrium_projection_grid.py`,
  not an observation. A number whose digit sum does not divide by 3 (143 → 8) has no equal split.
- 16665 = 3 × 5 × 11 × 101, /4 = 4166.25. Right. **The 4,812 orbit and where 401 comes from are missing.**
  ~~401 → 185 by rotation~~: the turns of 401 are 014 and 140.
- 3,773,137 is prime, digit sum 31 → 4. Prime set A (p₃₈..p₇₂, 35 primes) adds to 9015; set B (41 .. 71, 8 primes) to
  442 = 26 × 17. Right.
- Index pairs: p₄₃ = 191, p₁₅₇ = 919 right; ~~p₁₇₉ = 1061~~ → **1063** (191 + 1063 = **1254**); ~~p₃₆₇ = 2503~~ →
  **2477** (919 + 2477 = **3396**).

## IV. Vector V, reverse shells, the 7-operator

- V = [6, 10, 12, 12, 99]: 139 = p₃₄, digits 31 = p₁₁, by 9: 13; each → 4 (forced). 34 − 11 = 23 = p₉ = I AM.
  Product 216000 = 216 × 1000 → 31 by 37. φ(31), φ(139) → 3 (forced by root 4). Right.
- 94801 = 7 × 29 × 467 (→ 7 by 37), 10849 = 19 × 571 (→ 8); 94801 − 10849 = 83952 → 9. Right.
- ~~7 × (2, 3) → (12, 21)~~ → **7 × 2 = 14, 7 × 3 = 21**; 12 is the flip of 21.
- 7 × 5 = 35 → 8; 7 × 7 = 49 → 13 → 4; times 7 on roots: 1 → 7 → 4 → 1, 2 → 5 → 8 → 2, 3, 6, 9 fixed. Right.
  (Times 7 is doubling with the sign flipped; the inverse of doubling is times 5.)
- ord₃₇(7) = 9: 7, 12, 10, 33, 9, 26, 34, 16, 1; ⟨7³⟩ = {10, 26, 1}. Right.

## V. The 18-line matrix and the 101-map

All 18 rows right (808, 2548, 4848, 10192, 5656, 17836, 29896, 94276, 3356, 1740, 1616, 784, 208, 707, 1313, 3737,
1911, 64337). 101x doubles the digit sum of a two-digit x, doubles the root, swaps F₁ and F₂, and is never prime.

## VI. Lemmas

| Lemma | Status |
|---|---|
| 1 Z/333 = Z/9 × F₃₇ | right (definition) |
| 2 carry-free ⊕ | **text missing** |
| 3 73 the only Sheldon prime (p₁₂ = 37, p₂₁ = 73) | right — Pomerance & Spicer, *Proof of the Sheldon Conjecture*, Amer. Math. Monthly 2019 (verified) |
| 4 triangle-layer shift +1 | **text missing** (the example is right) |
| 5 the 12-phalanx count | **text missing**; the repo's earlier Lemma 5 is 7 + 10 = 17 (`pasted_v6_ledger_lemmas_audit_2026_11_17.py`) |
| 6, 7, 8 flip keeps the remainder by 9, the digit sum, the middle digit | right (proved) |
| 9 ord₃₇(7) = 9 | right |
| Cor. 9.1 3333 → 12, 66, 39 | right — the owner's lines (`owner_3333_cuts_and_repeats_2026_11_17.py`) |
| 10 10⁴ + 1 = 73 × 137; 10-B 10³ leaves 1 by 9 | right |
| 11 19191919 = 19 × 73 × 101 × 137 | right |
| 12 7 + 1 = 8 | right (arithmetic) |
| 13 9x² = x by 37 at 0 and 33; 9a² = 144 at a = 4, 33; 4 × 33 → 21 = π(73) | right |
| 14 4² + 3² = 25 → 7; 37 × 11 = 407 → 2 | arithmetic right (407 is not this ellipse's directrix) |
| ~~15 unique solution (4, 1)~~ | **five solutions** (0,13), (1,10), (2,7), (3,4), (4,1); three with a₃ a single digit |

## VII. Rings and CRT

- Only the identity is a unital ring map of Z/333 to itself; |Aut(Z/333, +)| = 216 = 6 × 36; no additive automorphism
  of order 27 (largest order 36). Right.
- e₉ = 37, e₃₇ = 297 (both idempotent, 37 + 297 = 334 → 1, product 10989 = 33 × 333); Ψ(S, R) = 37S + 297R by 333;
  Ψ(5, 29) = 140. Right.
- **Missing:** the Gaussian-bridge map and its 259 states (259 = 7 × 37 = 333 − 74); F_C and F_E of the word
  F_C⁹ ∘ F_E¹⁸; the 8-station cycle.

## VIII. Gematria

I AM = 23 = p₉; AM I THAT I AM = 95 → 5; WHO = CIVIC = 46 → 1. Right
(`pasted_unified_handoff_ledger_audit_2026_11_17.py`).

## IX. Shaders and code

- The "production shader" is not `shaders/pasted_crt333_raymarch_2026_11_28.glsl` (that is the torus shader, which
  renders blank — fixed in `crt333_raymarch_fixed_2026_11_28.glsl`). The production shader is saved as
  `shaders/handoff_production_crt333_2026_11_28.glsl`: compiles, runs, draws sparse dim specks (colours only on a hit),
  alpha left 0.
- Collatz "every branch gap divides by 6": false — proved in `math/theorems/collatz_inverse_gaps.py`
  (6 divides a gap exactly when 6 divides k₂ − k₁; consecutive gaps never).
- 23³ = 12167 → 17 → 8. Right.
- ORBITS is defined in **161** files on this branch (not 146); one shared module is still open.
- Not on any of the 18 branches: the FastAPI canary code, `verify_dual_modular_field`, `verify_langton_tmc.py`.

## XI. Exact algebra vs random-matrix statistics (added 2026-11-29)

| | Exact modular algebra (Z/333, F₃₇) | Random-matrix statistics |
|---|---|---|
| ground | finite ring or field | probability on matrix spaces |
| verdict | exact congruence, checked by computation | limits as the size grows |
| repeated eigenvalues | a positive share: 37³ of the 37⁴ 2 × 2 matrices over F₃₇ | measure zero: codimension β + 1 = 2, 3, 5 |
| spacing | differences of exact numbers | after unfolding: GUE P(s) ~ s² (repulsion), Poisson P(0) = 1 |

One eigenvalue of one fixed matrix (the EGOR tree's 14.13444 beside the first zero 14.13473) is the left column; it
says nothing about spacing statistics. Check: `math/theorems/pasted_rmt_vs_modular_boundary_audit_2026_11_29.py`.

## X. Still missing (each blocks a check)

The text of Lemmas 2, 4, 5 · how the 4 × 3 hand register gives 432 · where 75 and 48 come from · the 4,812 orbit and
401 · the Gaussian-bridge map · F_C and F_E · the n with φ(n) = 9792 · the t983 matrix · the Galperin text past 314 ·
the hands-and-feet series · the chat "M Tree With Numbers And Exodus 3:14".
