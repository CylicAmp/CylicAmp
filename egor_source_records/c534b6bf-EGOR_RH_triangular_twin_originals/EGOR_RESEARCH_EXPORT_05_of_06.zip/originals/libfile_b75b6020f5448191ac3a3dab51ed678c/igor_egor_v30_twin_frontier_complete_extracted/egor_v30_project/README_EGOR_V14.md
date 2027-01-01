# Egor v0.14 — Integrated Release

Adds `egor_trace_permutation_v14.py` as an independent arithmetic and finite simulation auditor and preserves all 153 packaged files from Egor v0.13. Does not modify v0.13's proof classifications.

## New files

- `egor_trace_permutation_v14.py`: algebraic six-permutation enumeration and physically simulated highway-prefix comparison.
- `test_egor_trace_permutation_v14.py`: 17 new unit tests.
- `egor_v14.py`: verifies new audit and consistency with v0.13 saved result.
- `egor_trace_permutation_v14_audit.json`: full machine-readable verification output.
- `supplied_trace_48.csv`: exact colors/positions provided by the user, with cumulative values **recomputed**, not trusted.
- `actual_steady_trace_48.csv`: independent simulation output from steps 10,080 to 10,128.
- `EGOR_V14_PERMUTATION_AND_TRACE_THEOREM.md`: math proofs and evidence taxonomy.
- `egor_v14_manifest.json`: release integrity and upstream-byte comparison manifest.

## Run

```bash
python3 egor_trace_permutation_v14.py --output egor_trace_permutation_v14_audit.json
python3 egor_v14.py
python3 -m unittest discover -q
```

Finite ant observations are not a proof of future highway permanence. The arithmetic root connections do not imply a dynamical relationship without a concrete state mapping.
