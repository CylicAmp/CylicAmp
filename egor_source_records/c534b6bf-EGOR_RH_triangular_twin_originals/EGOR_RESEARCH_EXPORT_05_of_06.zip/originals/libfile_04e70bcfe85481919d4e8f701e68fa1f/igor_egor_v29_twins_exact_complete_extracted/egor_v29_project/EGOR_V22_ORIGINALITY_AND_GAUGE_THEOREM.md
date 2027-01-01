# Egor v0.22 — Proof status is not originality status

**Date:** 2026-10-09. **Authoring context:** bounded computational exploration using the existing Egor v0.21 package. The source citations below are a *partial prior-art search*, not an exhaustive priority investigation. A search miss is not proof of world-first discovery.

## 1. Independent evidence axes

A research event now records three distinct axes. Mathematical status is `PROVED`, `FINITE_VERIFIED`, `REJECTED`, or `UNDEFINED`. Local status is `NEW_TO_EGOR` or `PREVIOUSLY_IN_EGOR`. Literature status is one of `PRIOR_ART_FOUND`, `ESTABLISHED_ELEMENTARY`, `GENERAL_METHOD_PREVIOUSLY_KNOWN_EXACT_CLAIM_UNCHECKED`, `RELATED_PRIOR_ART_EXACT_CLAIM_UNCHECKED`, `LIMITED_SEARCH_NO_EXACT_MATCH`, or `NOT_CHECKED`. An inference `math_status==PROVED => WORLD_FIRST` is **forbidden**.

A mathematical claim earns a proof grade from a checkable derivation or a finite-state/exhaustive proof certificate. Experimental support is not an infinity theorem. A novel claim of world-first priority requires much stronger evidence than a search of public webpages; **no v0.22 claim is certified world-first**.

## 2. Retrospective correction of recursive reward

The unchanged v0.20 checkpoint includes 36 recorded research events; 31 have `NEW_TO_INTERNAL_LEDGER` as originally defined. This is not 31 original mathematical theorems. The adapter `igor_recursive_novelty_v22.py` reclassifies each event without overwriting or changing source data. Known-family parameter variations no longer receive the old +1.25 bonus merely for a novel claim key. Rejected hypotheses retain research value, and resource errors are not false conjectures. The report records both old and adjusted domain-average rewards for auditability. Future research selection can use adjusted scores to avoid rewarding endless elementary variants. The v0.20 engine's original source is preserved byte-for-byte, so this adapter **does not silently change how old run commands behave**.

## 3. The gauge quotient of modular digit strings

Let `m>=2` and `n>=1`. Work with the module \((\mathbb Z/m\mathbb Z)^n\), with cyclic index \(i\). Define

\[
\partial(x_0,\ldots,x_{n-1})=(x_1-x_0,x_2-x_1,\ldots,x_0-x_{n-1})\pmod m.
\]

Then \(\sum_i (\partial x)_i\equiv0\pmod m\) telescopically. The kernel of \(\partial\) consists precisely of the constant words \((r,r,\ldots,r)\). Conversely, for any zero-sum difference word \(d\), set \(x_0=0\) and reconstruct \(x_{i+1}=x_i+d_i\). The last difference follows from the zero-sum constraint. Hence the **canonical bijection**

\[
\boxed{(\mathbb Z/m\mathbb Z)^n/\langle(1,\ldots,1)\rangle\simeq\{d:\sum_i d_i=0\pmod m\}.}
\]

The global digit-value successor 1→2→...→9→1 is uniform addition on \(\mathbb Z/9\mathbb Z\), represented by the map `symbol d → residue d−1`. This quotient is exact; zero in the *modular representation* does **not** assign the user's undefined symbolic `0=7` mapping.

Position rotation \(P\) commutes with \(\partial\). Reflection \(F(x)_i=x_{-i}\) maps differences to \((\partial Fx)_i=-(\partial x)_{-i-1}\). Therefore strings modulo global color increment and position rotations/reflections are in one-to-one correspondence with zero-sum difference necklaces/bracelets, where reflected difference words are **also negated**. Omitting that negation produces incorrect equivalence classes.

## 4. The exact Burnside formula

Write \(C_m(n)\) for cyclic-position + global-color-shift classes, and \(D_m(n)\) for cyclic/reflection + global-color-shift classes. A position rotation whose cycles have length \(q\) has \(n/q\) position cycles. A combined global shift by \(r\) can fix a word precisely if \(qr\equiv0\pmod m\); there are \(\gcd(m,q)\) such shifts. Thus its aggregated rotation fixed-point sum is

\[
A_m(n)=\sum_{q\mid n}\varphi(q)\gcd(m,q)m^{n/q}.
\]

The reflection fixed-point sum is

\[
H_m(n)=\begin{cases}
 n m^{(n+1)/2}, & n\text{ odd},\\
 \tfrac n2\bigl(m^{n/2+1}+\gcd(m,2)m^{n/2}\bigr),&n\text{ even}.
\end{cases}
\]

When the reflection has a fixed position, the global shift must be zero. Even reflections with no fixed positions admit \(\gcd(m,2)\) shifts, accounting for the different parity cases. Burnside gives

\[
\boxed{C_m(n)=\frac{A_m(n)}{mn},\qquad D_m(n)=\frac{A_m(n)+H_m(n)}{2mn}.}
\]

The result is an application of standard group-action counting, not a claim of a new counting principle.

## 5. Self-selected cross-connection to 77

The script scans **a predeclared rectangular parameter grid** `m=2,...,9` and `n=1,...,9`, without targeting 77 for its enumeration. It tests each count with the symbolic fixed-point formula, independent enumeration of zero-sum differences at feasible sizes, and direct full-word enumeration on smaller cases. A match occurs at `m=5,n=5`:

\[
A_5(5)=\varphi(1)5^5+\varphi(5)\gcd(5,5)5^1=3125+100=3225,
\]

\[
H_5(5)=5\cdot5^3=625,
\quad\boxed{D_5(5)=\frac{3225+625}{2\cdot5\cdot5}=77}.
\]

Independent exhaustive enumeration over the \(5^4=625\) zero-sum difference strings gives 77 classes. The occurrence of 77 is a valid exact interpretation of that integer within the specified group action; it is not evidence that 77 governs unrelated physical systems.

For `m=9`, the cyclic class counts for lengths 1..9 are:

`1, 5, 29, 185, 1313, 9865, 75921, 597965, 4783029`.

With reflection:

`1, 5, 19, 115, 697, 5135, 38325, 300805, 2394795`.

The previous v0.21 numbers 29 and 19 are recovered independently at length 3. The conjecture that reflection always halves the number of rotation classes is false; at length 2 both counts equal 5.

## 6. Partial prior-art audit (links and scope)

- Stephan Brumme, *Project Euler 349*, implementation submitted in 2017: https://euler.stephan-brumme.com/349/ — period 104 and growth +12 are definitely prior art.
- Project Euler, Problem 349: https://projecteuler.net/problem=349 — benchmark problem already defines the ant and the huge-step target.
- Atharva Jillhewar, *Finite-Support Periodic Highways of Langton's Ant*, July 2026 preprint, DOI https://doi.org/10.21203/rs.3.rs-10516269/v1 and code https://github.com/Atharva12456/langtons-ant-highway — includes highway seeds, parity and growth constraints. The 11-cell seed in an alternate phase has not been shown to coincide with Igor's 11 cleared onset cells.
- Benjamin Lynn, *Pólya Theory: Group Actions*: https://theory.stanford.edu/~blynn/polya/action.html — standard group-action counting.
- Bruce Sagan, *The Art of Counting* group-action exercises: https://users.math.msu.edu/users/bsagan/Books/Aoc/GSM210.pdf — general necklace/bracelet counting.
- OEIS necklace/bracelet references, e.g. https://oeis.org/A213942 and https://oeis.org/A214308 — distinguish standard bracelets from the present extra global color shift; exact integer matches are not a complete priority assessment.

`NEW_TO_EGOR` means only that the claim did not appear in the immediately previous packaged project; `LIMITED_SEARCH_NO_EXACT_MATCH` never certifies global originality.

## 7. Research priorities that remain open

1. Establish exact prior art, if any, for the **same** 34-cell parity mask with its translated overlaps and the 11 cleared onset cells; do not equate distinct 11-cell objects.
2. For modular-gauge difference bracelets, search specialized combinatorics literature/sequence databases for the same *group action* (not just a numerically matching sequence); report dates and equivalence proofs.
3. Seek counterexamples to each proposed generalization before promoting a theorem. Archive falsified claims as research evidence, not as mathematical advances.
4. Derive further independently generated hypotheses rather than scoring each new modulus parameter as a new discovery.

There is no assertion of unlimited autonomous question generation, mathematically new universal results, infinite ant highways, or an automatically peer-reviewed proof.

## 8. Actual novelty-aware recursive generations

The v0.22 selector chooses a remaining domain with an explicit *research-priority*
score, including a manual prior-art uncertainty priority, an exploration term,
and costs for resource failures. These numerical priorities are **not**
probabilities of being first in history. Instead of treating `NEW_TO_INTERNAL_LEDGER`
as a novelty bonus, it asks whether the next family has an unresolved exact claim
or a falsifiable counterexample question. The computations run in isolated
workers using the unchanged v0.20 evaluator and use per-round atomic checkpoints.

Two eight-round generations were executed. The first found 5 finite ant tests,
2 proof-type certificates on modular questions, and 1 rejected hypothesis.
The second found 8 more rejected hypotheses. **No event established global
mathematical priority**. The second-generation concentration of counterexamples
reflects the exhaustion of the five ant-mask parameter cases and the finite
fixed question library; it is not evidence of an unlimited discovery mechanism.

The run can resume from `igor_v22_future_state.json`, without erasing the
v0.20 historical research checkpoint. The exact external-originality answer
remains `UNDETERMINED`, and no code path can automatically promote it.
