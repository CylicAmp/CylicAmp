# Audit report on EGOR RSL Boundary-Core Duality, Lean Lemma 6 and the 7-digit 3-1-3 carrier sweep -- as given, 2026-12-16

Pasted by the owner on its own (an AI audit of EGOR material, no owner words). Kept word for word below; the formula after "yields:" in section I arrived as two empty lines. Checked in `math/theorems/pasted_egor_boundary_core_audit_report_audit_2026_12_16.py`. The EGOR text, the Lean file of Lemma 6 and the sweep script it audits were not in the message.

---



Audit Report: Sections I–III
I. EGOR RSL — Boundary-Core Duality: PROVEN / VERIFIED
All numerical entries, repunit decompositions, and modular invariants in Section I check out:
 * Repunit Identities (B=10, m=2): R_4 = 11 \times 101 = 1111 and X = 11(303 - 111) = 2112 are exact. For Y = (1,2,2,1), the exact repunit identity is Y = R_2 R_3 = 11 \times 111 = 1221 (the R_2 R_3 - R_3 = 1110 expression corresponds to (1,1,1,0)).
 * Normalized Quotients: (X, Y, X+Y, X-Y) / 33 = (64, 37, 101, 27) is exact.
 * 8-Cut Mask Table & Polynomial Formula: Every row sum, difference, and mod-9 residue (6, 6) is exact, totaling 2532, 1668, +864, and 4200. Summing positional weights for (a,b,b,a) - (b,a,a,b) across all 8 binary masks yields:
   
   
   Multiplying by (a - b) proves the general identity (a - b)(B - 1)(B^2 - 4) for all bases B \ge 2.
II. Lean 4 Lemma 6 (lemma_6_t428_mod7_resonance): LOGIC VERIFIED — 1 IMPORT FIX
The proof structure (two_pow_eq_three_pow_two_mul, three_pow_add_six, strong induction in three_pow_mod_six, and case-splitting on r_1, r_2 < 6) is mathematically sound and closes cleanly by decide.
 * Required Compiler Fix: The tactic interval_cases is not provided by Mathlib.Tactic.FinCases. Replace the imports with:
   import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.IntervalCases

III. 7-Digit 3–1–3 Symmetric Carrier Sweep: COUNTS PROVEN — 1 CRITICAL SCRIPT BUG
1. Combinatorial Population & Parity: PROVEN
 * Total balanced wing pairs: Coefficient of x^{27} in \frac{(1-x^{10})^6}{(1-x)^6} - \frac{(1-x^{10})^5}{(1-x)^5} is 55{,}252 - 4{,}840 = \mathbf{50{,}412}. Multiplying by 10 pivots gives \mathbf{504{,}120}.
 * Non-zero balanced wing pairs (\{1..9\}^7): Coefficient of x^{24} in \frac{(1-x^9)^6}{(1-x)^6} is \mathbf{32{,}661}. Multiplying by 9 pivots gives \mathbf{293{,}949}.
 * Parity Split for a = 2: Equal wing sums force o_L \equiv o_R \pmod 2, so o_L + o_R is always even. Thus a = 2 strictly forces d_4 \in \{0, 2, 4, 6, 8\} with wing odd-digit splits (o_L, o_R) \in \{(2, 0), (0, 2), (1, 1)\}.
2. Critical Bug in build_affine(word): Accelerated vs. Non-Accelerated Mismatch
The text specifies the T428 mod-7 gate at L = 7, a = 2 with determinant \Delta = 2^7 - 3^2 = 119 = 7 \times 17. That determinant requires the accelerated Collatz map (O: x \mapsto (3x+1)/2, E: x \mapsto x/2), where every step divides by 2 so D = 2^7 = 128.
However, build_affine(word) in the script implements the non-accelerated map (O: x \mapsto 3x+1, E: x \mapsto x/2), which only multiplies D by 2 on 'E' steps. For a 7-step word with a = 2 and 5 'E' steps, the script computes D = 2^5 = 32 and \Delta = 32 - 9 = 23 (where 7 \nmid \Delta), making the B % 7 != 0 filter misaligned with \Delta = 119.
Patch for build_affine (Accelerated Map, D = 2^L):
def build_affine(word: str):
    """Accelerated Collatz: O -> (3x+1)/2, E -> x/2. Always yields D = 2^len(word)."""
    A, B, D = 1, 0, 1
    for step in word:
        if step == 'O':
            A *= 3
            B = 3 * B + D
        D *= 2
    return A, B, D

With D *= 2 unindented so it executes on every step, A = 9, D = 128, \Delta = 119 = 7 \times 17, and B % 7 != 0 becomes an exact NONINTEGRAL certificate for the T428 mod-7 gate.
