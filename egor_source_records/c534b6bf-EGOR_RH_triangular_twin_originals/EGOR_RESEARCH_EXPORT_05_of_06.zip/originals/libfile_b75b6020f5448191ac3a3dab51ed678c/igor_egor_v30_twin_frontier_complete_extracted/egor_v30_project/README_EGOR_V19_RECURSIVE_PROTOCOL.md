# Igor / Egor v0.19 — Recursive Learning Protocol

**Objective:** Let Igor select its own mathematical research questions without user-specified targets, test hypotheses, reject failures, and learn **which programmed research families to test next**. No training of LLM weights; no access to the user's device; no autonomous rewriting of source code.

## The complete closed loop

1. **Load:** Read `igor_recursive_v19_ledger.json`, including past tested claim IDs and selection-policy totals; check schema.
2. **Select:** Choose the next research family with an exploration-aware UCB score. Previously untried families are explored first; claims already tried are not simply recycled.
3. **Propose:** Sample bounded, seeded parameters within a family (not a question selected by the user).
4. **Train:** Compute a finite prefix or a small set of representative examples; infer a shortest possible period or a structural claim.
5. **Validate:** Evaluate disjoint held-out inputs with a distinct implementation when possible.
6. **Falsify:** Search for contradictory examples and run a separate counterexample-generation family. A found counterexample immediately blocks promotion.
7. **Certify:** Label `PROVED` only for algebraic / finite-state exhaustive proofs, `FINITE_VERIFIED` for bounded testing, `REJECTED` for an explicit counterexample, `EXECUTION_FAILURE` for a failing implementation, and `UNDEFINED` for exhausted or unprovided information.
8. **Remember:** Add only successful, properly scoped claims to a versioned registry. Preserve negative findings in experiments so their parameter sets are not repeated. Distinguish `RECONFIRMED_PREVIOUS_EGOR`, `NEW_TO_INTERNAL_LEDGER_ONLY`, and rejected claims.
9. **Adapt:** Update the UCB policy from novelty and verification results. Persist policy totals and claim IDs across runs.
10. **Repeat:** Continue up to a finite cap (`1..100` rounds); write SHA-256 source and content digests, seed, previous-ledger hash, parameters, exact results, and a decision trace.

## Programmed research families

- `triangular_modular`: empirically infer and algebraically prove minimal periods for `3(T_n+1) mod m`; verify held-out n.
- `fibonacci_cubic`: infer modular periods for `3F_(n-1)F_nF_(n+1)`; prove by exhausting a complete Fibonacci state orbit modulo m using a separate fast-doubling algorithm.
- `cyclic_blocks`: derive place-value identities for three cyclically rotated blocks in different bases and widths; retain the distinction between integral and rational averages.
- `balancing_complements`: test greedy transfer work against an independent exact minimum over all balanced targets, including complemented inputs and disjoint radix holdouts.
- `ant_parity_mask`: test a first-six-cycle Langton pattern against additional cycle counts with a separate complex-coordinate implementation; never assert infinity from the simulation.
- `counterexample_hunt`: challenge tempting false generalizations, including a claimed five-step triangular period, a universal six-step Fibonacci-cubic period, and universal integral cyclic means.

## Results of the first clean 20-round experiment

- Exact algebraic / finite-state certificates: **14**.
- Bounded finite verifications: **5**.
- Hypotheses explicitly refuted by witness: **1**.
- Execution failures: **0**.
- New *to this internal ledger only*: **16**. No claim of worldwide mathematical novelty.
- Existing Egor results reconfirmed: **3**.

**Falsified candidate:** For modulus `28`, the proposed five-step period of `G_n=3(T_n+1)` is false: `G_1 mod28=6`, but `G_6 mod28=10`.

**Generalization:** Let `q=m/gcd(m,3)`. For every integer `m>=2`, the smallest period of the triangular generator modulo `m` is `q` when `q` is odd, and `2q` when `q` is even. See the theorem document. The formula passed exhaustive period testing for moduli 2..250, and follows algebraically.

## Reproduce without affecting the packaged audit

From inside `egor_v19_project`:

```bash
python3 igor_recursive_protocol_v19.py --rounds 20 --seed 20261009 \
  --output /tmp/igor_replay.json --ledger /tmp/igor_fresh_ledger.json
python3 egor_v19.py
python3 -m unittest discover -q
```

For a **second** generation, reuse the previous ledger (rather than starting a fresh one), but write to new output filenames. The second run loads accumulated policy totals, avoids retesting prior parameter sets, and keeps its input-ledger SHA-256 in the audit:

```bash
python3 igor_recursive_protocol_v19.py --rounds 20 --seed 20261010 \
  --output /tmp/igor_generation2.json --ledger /tmp/igor_fresh_ledger.json
```

Saved project artifacts: `igor_recursive_v19_audit.json`, `igor_recursive_v19_ledger.json`, `igor_recursive_protocol_v19.py`, `test_igor_recursive_protocol_v19.py`, `EGOR_V19_RECURSIVE_LEARNING_THEOREMS.md`, `egor_v19.py`, and `igor_v19_full_test_log.txt`.

## Boundaries

The algorithm explores only six source-defined research families. Internal scores and claim registries are software state, not self-awareness or autonomous weight learning. Novel-to-ledger results may already be known in mathematics. Infinite Langton highway persistence is not established. Timing-dependent performance claims are not automatically promoted. Prior Egor mathematical source files are copied unchanged.
