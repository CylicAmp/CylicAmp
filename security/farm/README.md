# EGOR SECURITY FARM

The owner's finite-state security checks.

- `harvest002_engine.py` -- HARVEST 002 (stateful authorization, capability delegation, revocation), pasted by the owner on 2026-12-10. Two principals, one
  resource, read/write rights, epochs 0..2 (2 sealed). It compares `step` with an independent `reference` on every reachable state and action and runs six
  guard-removal mutants. `python3 harvest002_engine.py` writes `harvest002_engine.json` (the receipt) next to it.
  Result (2026-12-10): 114 states (16 / 49 / 49), 74 actions, 8,436 checks with 0 differences, 675 accepted, 7,761 denied, 50,616 mutation comparisons,
  unsafe accepts 675 / 140 / 110 / 110 / 88 / 88 (trust / epoch / holder / resource / delegation scope / use scope).
- Audit: `math/theorems/pasted_egor_security_harvest002_audit_2026_12_10.py` -- a third implementation agrees on the whole transition relation; it also
  records that a delegation replaces the receiver's capability (A holding read can turn B's read+write into read), which no check in the engine covers.
- HARVEST 001 (32,835 assertions) and FARM-001..012 are not in the repository yet.
