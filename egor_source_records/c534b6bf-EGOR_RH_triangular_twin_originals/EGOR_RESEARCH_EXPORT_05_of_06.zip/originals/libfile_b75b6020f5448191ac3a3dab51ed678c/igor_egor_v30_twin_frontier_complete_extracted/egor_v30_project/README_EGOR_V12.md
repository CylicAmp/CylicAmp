# Egor v0.12 — Langton Highway Modular Verification

This release extends v0.11.1 without modifying any of its 135 files.

## New files
- `egor_langton_modular_v12.py`: independent finite simulation and modular audit; no third-party dependencies
- `test_egor_langton_modular_v12.py`: 11 additional validation tests
- `egor_langton_200k.py` and `egor_langton_200k_original_audit.json`: prior reference simulations and benchmark
- `egor_langton_modular_v12_audit.json`: 200,000-step verified report
- `egor_langton_modular_v12_audit_26step.csv` and `_mod9.csv`: independently derived data
- `EGOR_V12_LANGTON_MODULAR_THEOREM.md`: mathematical proofs and error classification
- `egor_v12_manifest.json`: per-file SHA-256 hashes and release metadata

## Execution
```bash
python3 egor_langton_modular_v12.py --steps 200000 --output egor_langton_modular_v12_audit.json
python3 -m unittest discover -q
```

## Key corrected claims
- Displacement is (-2,+2); x+y is conserved at aligned cycle boundaries, x-y advances by -4 ≡ 5 mod9.
- The 26-step partitions are not equal dynamical periods.
- Five and seven are *not* inverses modulo nine (5·7≡8).
- A 104-step cycle has 104 flips, 41 distinct visited cells, and 34 net odd-flipped cells.
- Steady gain +12 = 58 gross white-to-black events minus 46 gross black-to-white events; among 34 net-changed cells, 23 finish black and 11 finish white.
- Trajectory and tape simulations through 200,000 steps support the observed plateau; there is no claim of infinite persistence.
