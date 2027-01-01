# Egor v0.7 — Fold Mixing

Extends Egor v0.6 without overwriting the previous operators and ledgers. All v0.6 modules and output files are retained.

Core addition: `egor_fold_mixing.py` records three-slot digit folds, the paired mixing process, 36 cyclic orientation combinations, and direct six-to-three equilibrium paths.

Integrated coordinator: `egor_v07.py` verifies v0.6 and v0.7 arithmetic before emitting a cumulative audit. This is a deterministic, auditable Python engine, not an independently running software agent.

Use `egor_fold_mixing.py pair --left 122 --right 112 --left-side tail --right-side head` for the exact 14+22 example. For all calculations and limitations see `EGOR_V07_FOLD_MIXING_THEOREM.md`.
