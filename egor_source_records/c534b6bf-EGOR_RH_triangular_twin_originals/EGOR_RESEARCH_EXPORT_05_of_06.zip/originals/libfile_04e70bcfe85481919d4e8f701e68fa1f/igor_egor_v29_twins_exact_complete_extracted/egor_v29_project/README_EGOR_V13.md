# Egor v0.13 — exact 77/24/104 arithmetic and conditional 10^18 ant extrapolation

Extends Egor v0.12 by preserving all previous files and adding:
- `egor_77_104_v13.py` independent complex-coordinate Langton simulation, triad theorems, CRT, and guarded 10^18 extrapolation
- `test_egor_77_104_v13.py` regression cases
- `EGOR_V13_77_24_104_THEOREM.md` arithmetic proofs, falsifications, evidence grades
- `egor_77_104_v13_audit.json` full machine-readable finite results; `..._triads.csv` and `..._13segments.csv` portable exports
- `egor_v13_manifest.json` full per-file SHA-256 inventory

Execute:
```
python3 egor_77_104_v13.py --steps 200000 --output egor_77_104_v13_audit.json
python3 -m unittest discover -q
```

**Important:** The 10^18 black count is explicitly conditional on continuation of the observed highway. No claimed proof of indefinite permanence. Reversal, integer digit-root and decimal-text digit sums are separate operations.
