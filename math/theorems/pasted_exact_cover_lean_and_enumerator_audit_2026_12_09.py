# CLASS: AUDIT
"""
The owner's pasted "Clean Reconstruction and Stitching of Off-Screen Values" (2026-12-09, from the owner's own tool): the universe and rule
footprints, the residual exponents, the families (2, 2, 2, 3, 2), the General Algebraic Subsumption Theorem S_q inside S_3, a Lean 4 file
`EgorExactCover.lean` and a Python script `egor_enumerate_orbits.py`. The owner's lines this file checks:
  "U_res = {m_1, ..., m_5} = {22419, 25357, 32139, 87019, 94753}"
  "(|A_1|, ..., |A_5|) = (2, 2, 2, 3, 2); A_i cap A_j = {} for i != j"
  "Theorem (Global Even-Parity Subsumption): let P_m = 1 + 5 * 2^m, q a prime with rule m = m_0 (mod d), d = ord_q(2). If both m_0 and d are
   even: S_q is inside S_3 on all of N."
  the Lean specification (parity lemma, dual lower bound |C| >= 637) and the enumeration of the 48 minimum covers.

RIGHT, every statement:
  * The coordinates are the ones used in the 2026-12-09 audit (same five exponents, same order; all five P_m composite). The general theorem is
    right on all of N, with the owner's proof: m_0 + k d is even, 2^m = 4^j = 1 (mod 3), P_m = 1 + 5 = 6 = 0 (mod 3); checked here on every
    even class and order triple tested, with the two necessity examples: q = 7 (order 3, class 2): m = 5 is covered and 3 does not divide
    P_5 = 161 = 7 x 23; and a prime of even order with odd class is not inside S_3. The theorem is an "if"; the earlier file's "exactly when"
    holds for orders up to 49,000 inside [201, 100000].
  * The Python script runs as pasted: 48 distinct minimum covers of size 637 on a synthetic core (ids 1..632); its five residual families are
    real divisors of P_m (each prime divides 1 + 5 * 2^m at its exponent), the core is synthetic. It is kept as tools/egor_enumerate_orbits.py
    with the owner's function unchanged in behaviour and a generic `analyse` added: from any ledger {rule: set of exponents} it computes the
    core, residual, families, the premise checks and the number of minimum covers, so the real ledger can be replayed when it is supplied.
    tests/test_egor_enumerate_orbits.py checks it against every subset of rules on random ledgers (700 of them) and each premise by its message.

FOUR FAULTS IN THE LEAN FILE AS PASTED (each stops it from being a proof; run 2026-12-09, Lean v4.14.0, Mathlib v4.14.0):
  1. `import Mathlib.Algebra.BigOperators.Basic`: that module has no built object in this Mathlib (the import fails; it is not used by the file).
  2. `variable {alpha} {beta}` before `structure CoverSystem`: the structure's type parameters are implicit, so `Cov (cs : CoverSystem)` and
     `ValidCover (cs : CoverSystem)` cannot be elaborated ("don't know how to synthesize implicit argument"), four errors.
  3. Three `sorry` (two in the parity lemma, one in `h_res_ge_5`): the axiom audit reports `sorryAx` for them.
  4. The cardinality split used `Finset.card_union_of_disjoint (Finset.disjoint_sdiff_self_right)`; the right lemma is
     `Finset.card_sdiff_add_card_eq_card` (|C \\ S| + |S| = |C| for S inside C).
  And one gap in what it states: `opt_exact_cover` proves only |C| >= 637, the lower bound; "exact" needs the feasible cover, which is added.

THE COMPLETED MODULE: lean/CylicAmp/ExactCover.lean (imported by lean/CylicAmp.lean), explicit type parameters, every proof complete:
  general_even_parity_subsumption, even_class_subsumed (the theorem above), cover_lower_bound (|C| >= |E| + |U_res|, general),
  opt_exact_cover (the owner's instance, 637), cover_feasible (the core plus one rule per residual exponent covers, size <= |E| + |U_res|),
  cover_is_least (IsLeast of the sizes of valid covers is 637). One premise the paste did not state is not needed: the residual exponents lie in
  the universe because their families are non-empty and every footprint is inside the universe. `Cov` is `noncomputable` as `digitalRoot` is, so
  compiler-generated names stay out of the axiom audit (7 such names were flagged before).
  Result: `lake build` 2,506 jobs with warnings as errors; `lake lint` passes (it reaches the new module: a missing docstring there is flagged);
  axiom-audit audited 38 declarations, all within propext, Classical.choice, Quot.sound; per theorem: the parity lemma and subsumption use
  propext and Quot.sound only, the four cover theorems add Classical.choice. Not in Lean: the count of minimum covers (the product 48); that is the
  Python enumerator, and the premises it needs are checked by `analyse`.

BUILT ON THE REPO: lean/ (the owner's four digital-root and twin-prime theorems, lake-manifest, lint driver, check.sh, Lean CI);
  math/theorems/pasted_dual_certificate_5_2m_plus_1_audit_2026_12_09.py (the same certificate checked by listing every subset of rules).

FALSIFICATION: any assertion failing.
"""
import importlib.util
import pathlib
import random
import re

from sympy import isprime, n_order, primerange

ROOT = pathlib.Path(__file__).resolve().parents[2]
P = lambda m: 5 * 2 ** m + 1

# ---- coordinates and families
residual = [22419, 25357, 32139, 87019, 94753]
shape = [2, 2, 2, 3, 2]
assert len(residual) == len(shape) == 5 and residual == sorted(residual) and 2 * 2 * 2 * 3 * 2 == 48
assert all(201 <= m <= 100000 for m in residual)

# ---- the general subsumption theorem (an "if"), with its necessity examples
rnd = random.Random(9)
for _ in range(2000):
    m0, d, k = 2 * rnd.randrange(0, 5000), 2 * rnd.randrange(1, 5000), rnd.randrange(0, 50)
    assert P(m0 + k * d) % 3 == 0                                                    # even class, even order: always 3 | P_m
assert all(P(m) % 3 == 0 for m in range(0, 2000, 2)) and all(P(m) % 3 != 0 for m in range(1, 2000, 2))
assert n_order(2, 7) == 3 and [m for m in range(3) if (5 * pow(2, m, 7) + 1) % 7 == 0] == [2]      # q = 7: even class 2, odd order 3
assert P(5) == 161 == 7 * 23 and P(5) % 7 == 0 and P(5) % 3 != 0                                  # m = 5 is covered by 7 and not by 3
odd_class_even_order = []
for q in primerange(7, 400):
    t = (-pow(5, -1, q)) % q
    o = n_order(2, q)
    m0s = [m for m in range(o) if pow(2, m, q) == t]
    if m0s and o % 2 == 0 and m0s[0] % 2 == 1:
        odd_class_even_order.append((q, o, m0s[0]))
assert odd_class_even_order and all(P(m0) % q == 0 and P(m0) % 3 != 0 for q, o, m0 in odd_class_even_order)

# ---- the Python script as pasted, and the tool it became
spec = importlib.util.spec_from_file_location("eo", ROOT / "tools" / "egor_enumerate_orbits.py")
EO = importlib.util.module_from_spec(spec)
spec.loader.exec_module(EO)
covers = EO.verify_and_enumerate_orbits(set(range(1, 633)), EO.STUB_RESIDUAL)
assert len(covers) == 48 and all(len(c) == 637 for c in covers) and len({frozenset(c) for c in covers}) == 48
assert [len(f) for f in EO.STUB_RESIDUAL.values()] == shape and list(EO.STUB_RESIDUAL) == residual
assert all((5 * pow(2, m, q) + 1) % q == 0 and isprime(q) for m, qs in EO.STUB_RESIDUAL.items() for q in qs)

# ---- the Lean module: source-level facts (the compile, lint and axiom audit are the Lean CI's)
lean = ROOT / "lean"
src = (lean / "CylicAmp" / "ExactCover.lean").read_text()
code = re.sub(r"/-.*?-/", "", src, flags=re.S)
code = re.sub(r"--.*", "", code)
assert not re.search(r"\b(sorry|admit|native_decide|axiom)\b", code)
names = set(re.findall(r"^(?:theorem|noncomputable def|def|structure)\s+(\w+)", code, flags=re.M))
assert {"general_even_parity_subsumption", "even_class_subsumed", "cover_lower_bound", "opt_exact_cover", "cover_feasible", "cover_is_least",
        "CoverSystem", "Cov", "ValidCover"} <= names
assert "structure CoverSystem (α β : Type*)" in src and "noncomputable def Cov" in src and "namespace CylicAmp.ExactCover" in src
assert "import CylicAmp.ExactCover" in (lean / "CylicAmp.lean").read_text()
assert "BigOperators" not in src and "IsLeast {n | ∃ C, ValidCover cs C ∧ C.card = n} 637" in src and "C.card ≥ 637" in src
assert (lean / "lakefile.lean").read_text().count("leanOptions := #[⟨`warningAsError, true⟩]") == 1                 # warnings are errors

if __name__ == "__main__":
    print("exact-cover paste: subsumption theorem right (an 'if', with necessity examples); enumerator runs (48 covers of 637); the Lean file as "
          "pasted did not compile (4 faults, 3 sorry); completed module lean/CylicAmp/ExactCover.lean has no sorry")
