# Igor / Egor v0.20 — Productive Recursion

## Purpose

Convert the v0.19 recursive **research policy** into a stack-safe, stoppable and resumable
research service. New learning means changed research priorities, not model-weight updates.

A simple infinite recursive call is not productive learning. Every v0.20 iteration must
return a checkable hypothesis evaluation, a counterexample, or a recorded execution error.
A `--forever` run **does not run after the chat ends**, cannot exceed the resources of
its host, and stops when its finite programmed candidate pools are exhausted.

## Commands (run from extracted project directory)

```sh
# Twenty finite rounds, with atomic checkpoint after each one
python3 igor_productive_recursive_v20.py --rounds 20 --state research.json --seed 20261009

# Resume exactly the remaining candidates (don't change seed or pool options)
python3 igor_productive_recursive_v20.py --rounds 20 --state research.json --seed 20261009

# Keep running until stopped or until the programmed candidate pools are exhausted
python3 igor_productive_recursive_v20.py --forever --state research.json --seed 20261009

# Alter the searched space only when explicitly resetting prior state
python3 igor_productive_recursive_v20.py --reset --rounds 20 \
  --max-modulus 60 --max-base 12 --state new_ledger.json

# Reproduce the integrated verification receipt
python3 egor_v20.py
python3 -m unittest discover -q
```

`--forever` is an explicit command to execute **on your own running computer**. This chat
will not continue it in the background. `Ctrl+C` or `SIGTERM` requests a clean checkpoint
at the next worker boundary. A crash or power loss is recovered from the most recent
completed atomic checkpoint.

## Implementation details

- **Constant call-stack depth:** the generation loop uses `while`, not recursion.
- **Sandbox workers:** every candidate evaluation runs in its own spawned Python process;
  default deadline 8 seconds. On POSIX, worker virtual address space is capped at 768 MiB.
  On platforms without POSIX resource limits, that address-space cap is not enforced.
- **Bounded saved state:** at most 40 recent events and 64 admitted claims by default,
  with 6 small policy counters, 6 deterministic parameter-pool cursors and a hash chain.
  Defaults can be adjusted up to explicitly specified maximums.
- **Deterministic replay:** trial parameters and selection are based on the master seed
  and round/cursor index. Runtime durations are diagnostic and excluded from history hash.
- **Honest saturation:** a permanently finite parameter pool is exhausted in a finite
  number of evaluations. Igor stops instead of generating repeated empty results.
- **Evidence grades:** `PROVED` means the v0.19 evaluator supplied a certificate;
  `FINITE_VERIFIED` is a finite test, `REJECTED` requires an explicit witness,
  `EXECUTION_FAILURE` never counts as a mathematical disproof.
- **Storage tradeoff:** old detailed events are evicted from the bounded checkpoint.
  Their rolling digest is retained, but evicted records are not recoverable. Full archival
  retention would eventually consume unbounded storage without an external retention policy.

## Executed two-generation example

The first run used 24 rounds, and the second resumed the same checkpoint for 12 more.
Total: **36 executed experiments** across six research families.

- 29 evaluator-supplied algebraic/finite-state proof certificates.
- 4 finite verifications.
- 2 rejected hypotheses with explicit counterexamples.
- 1 **execution error**: a `MemoryError` in the independent ant holdout, originally
  limited to a 384 MiB worker virtual-memory budget. The same holdout succeeded under
  the corrected 768 MiB cap. Its first failure is intentionally preserved.
- 31 claims new only to the bounded v0.20 internal ledger; no claim of literature novelty.

The actual checkpoint, both reports and the resource-retest receipt are included.
See `EGOR_V20_PRODUCTIVE_RECURSION_THEOREM.md` for precise mathematical status.
