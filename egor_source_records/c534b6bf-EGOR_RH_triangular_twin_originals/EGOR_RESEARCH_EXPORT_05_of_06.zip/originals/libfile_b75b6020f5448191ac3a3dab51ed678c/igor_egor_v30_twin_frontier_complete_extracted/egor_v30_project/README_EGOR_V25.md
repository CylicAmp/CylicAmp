# Igor / Egor v0.25 — Apex recursion + scheduler-stress gate + optional Fibonacci lift

This release preserves the complete v0.24 ZIP contents byte-for-byte and appends a typed-pyramid math module, POSIX serialized checkpoint writer, executable interleaving model, actual concurrent stress test, proof, audit, and regression tests. All earlier results retain their prior evidence status.

## Operations

```bash
python3 igor_apex_recursion_v25.py --output igor_apex_recursion_v25_audit.json
python3 igor_fibonacci_apex_lift_v25.py --levels 12 --output igor_fibonacci_apex_lift_v25_audit.json
python3 igor_scheduler_stress_v25.py --seed 20261009 --trials 10 --ops 25 --output igor_scheduler_v25_audit.json
python3 egor_v25.py
python3 -m unittest discover -q
```

Axioms 48–50 distinguish base mass from total mass and separate a tagged 'rotor-marker' from an actually implemented operator. The proposed level lift is defined for the one user-supplied input/output pair only.

`igor_checkpoint_v25.py` provides a locking transaction API. For a real research claim, use `record_research_event(path, family, claim, grade, novelty, evidence_sha256)`. The inherited v20/v22 engines have not been rewritten to use this checkpoint API; do not run multiple old engines against one unguarded checkpoint.

See `EGOR_V25_APEX_RECURSION_AND_SCHEDULE_THEOREM.md` for exact derivations, the bounded scheduler test, its negative control, and limitations.

An optional, independently justified Fibonacci candidate realizes the one-step connection `211 -> 112 -> 123`; its general rule is *not entailed* by the supplied examples and is explicitly labeled prior-known arithmetic.
