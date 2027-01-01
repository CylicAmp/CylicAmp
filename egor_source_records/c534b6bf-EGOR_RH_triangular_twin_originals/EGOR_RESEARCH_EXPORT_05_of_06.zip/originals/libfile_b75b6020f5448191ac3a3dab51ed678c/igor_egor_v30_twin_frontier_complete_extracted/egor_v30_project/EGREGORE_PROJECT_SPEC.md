# Project Egregore — technical foundation v0.1

**Project purpose:** a user-directed computational research graph above the existing Genesis modules. It collects *mathematical inputs and proposed relationships*, runs authorized transforms, compares paths, produces reproducible evidence and presents possible next tests for human approval. **No independent consciousness, unsupervised external actions, or universal conjecture proof is claimed.**

## 1. Architectural layers

1. **Input and provenance:** canonical decimal input strings, labels, timestamp on the generated audit, deterministic SHA-256 of the evidence body and source provenance manifest.
2. **Rule registry:** typed, domain-restricted exact operators (Collatz odd/even branches, decimal group fold, user-confirmed triple transfer/aggregate examples and micro sums).
3. **Execution graph:** every edge records original integer, next integer, operation, originating experiment, and evidence status. The same integer can occur on multiple mathematical paths without erasing the path provenance.
4. **Independent audit:** regenerate trajectories from sources, verify each Collatz successor, recompute the whole JSON body and verify a SHA-256-linked JSONL edge log. This catches accidental alteration, but is not a cryptographically authenticated public certificate against a malicious party who can rewrite the program.
5. **Hypothesis tracker:** `EXACT`, `FINITE_VERIFIED`, `UNPROVED`, `UNDEFINED`, `REFUTED`, `BLOCKED_...`. A matched decimal suffix is not identical to a trajectory intersection.
6. **Governed feedback:** a human can append a response to a claim using `review` without changing any evidence. No permission is implied to change the rule registry or perform online actions autonomously.

### Genesis modules reused directly

- `genesis_phase36_37digit_folding.py`: sum-preserving adjacent pair merges and the 1–9 digit rotation, **zero rotation undefined**.
- `genesis_phase37_macro_micro_collatz.py`: Collatz step and digital-root graph.
- `genesis_three_number_engine.py`: reversible unit transfer on triples.
- `genesis_three_number_rotation.py`: simultaneous digit rotation.

This is a coordinated working-set subset, **not a claim that the entire historical Genesis project is already imported into Egregore**. Additional Genesis modules must pass interface-specific verification before registration.

## 2. Exact facts recovered from the supplied numbers

| Start | Digits | Digital root | Collatz steps to 1 | Peak / step | First intersection with 704 |
|---|---:|---:|---:|---|---|
| `27` | 2 | 9 | 111 | 9,232 / 77 | 40, after 103 steps |
| `704` | 3 | 2 | 20 | 704 / 0 | start |
| `104332181960013890838637940265423511` | 36 | 1 | 737 | 704242228230093763160806096791608704 / 5 | 88, after 720 steps |
| `1043321819600133890838637940265423511` | 37 | 4 | 823 | 7042422282300903763160806096791608704 / 5 | 88, after 806 steps |

The two large-number Collatz trajectories first coincide at **58**, after 718 and 804 transitions respectively. Then `58→29→88`, and the 704 trajectory reaches 88 via `704→352→176→88`. All three subsequently merge with the 27 path at **40**.

The two peak numbers at step 5 end in the **same last nine decimal digits, `791608704`**, so they are both congruent to 704 modulo 1000. Neither trajectory contains **the integer 704** as a node. The origin numbers also share nine final digits `265423511`. A suffix-match is weaker than a numerical state match.

The source claim that the 37-digit input's first Collatz update necessarily has 38 digits is false: its first update is still 37 digits.

### Grouped decimal folding is a different operation

For nonnegative `n`, `F(n) = floor(n/10) + (n mod 10)` satisfies:

`n - F(n) = 9 floor(n/10)` and therefore `n ≡ F(n) (mod 9)`.

`704→74→11→2` uses `F`; the Collatz path from 704 begins `704→352`. Both share the nodes 11 and 2 later, but this does **not** make the transforms interchangeable.

## 3. Immediate research loop

```
USER INPUT / CONJECTURE
  -> RULE SELECTOR (domain, preconditions)
  -> BOUNDED EXECUTOR
  -> TYPED TRANSFORMATION GRAPH
  -> INDEPENDENT VERIFIER
  -> STATUS + COUNTEREXAMPLES
  -> HUMAN REVIEW / NEW RULE (explicitly approved)
  -> NEXT BOUNDED RUN
```

The only currently automatic proposal templates are explicit finite path intersections, operator mismatch tests, and boundary/proof limitations. A future hypothesis-discovery model can propose hypotheses, but must not self-certify mathematical proofs or silently change input data.

## 4. Commands

Use Python 3.10+ standard library. Extract the zip and run in its directory.

```sh
python3 -m unittest -v test_egregore_core.py
python3 egregore_core.py run --out egregore_audit.json --events egregore_events.jsonl --edges egregore_edges.csv
python3 egregore_core.py verify egregore_audit.json --events egregore_events.jsonl
python3 egregore_core.py run --extra 143650000 --out extra_audit.json --events extra_events.jsonl --edges extra_edges.csv
python3 egregore_core.py review egregore_audit.json --claim E005 --decision needs_evidence --note 'General convergence remains unproved' --log egregore_reviews.jsonl
```

`--extra` adds another positive integer for exact, bounded Collatz and decimal-fold computations. `review` changes no claim's mathematical proof status. The saved example audit contains **four starting values**, full paths, evidence, and the computation graph. If a trajectory cannot finish within bounds, its status is `BLOCKED_STEP_LIMIT` or `BLOCKED_BIT_LIMIT` rather than `FINITE_REACHED_ONE`.

## 5. Proposed implementation milestones

| Milestone | Objective | Status |
|---|---|---|
| E01 | Typed arithmetic operators, evidence graph, review queue, independent verifier | IMPLEMENTED |
| E02 | Load historical Genesis datasets as versioned named snapshots; verify existing source hashes | INCOMPLETE |
| E03 | Automated hypothesis proposals on graph joins, modulo-9 and multi-residue equivalence classes | TEMPLATE_ONLY |
| E04 | Controlled finite experiments against matched null distributions | INCOMPLETE |
| E05 | Integrate certified numerical backends for zeta/interval proofs without promoting heuristic tests | BLOCKED_PENDING_BACKEND |
| E06 | Multi-contributor governance, authenticated signatures, conflict-resolution policies | UNDEFINED_PENDING_REQUIREMENTS |

**No independent ongoing monitoring or background autonomy is activated by this project.**
