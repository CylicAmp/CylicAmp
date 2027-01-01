# Egor v0.28 — Wheel boundary and ZEOM spectral verification

This release adds **synthetic**, fully reproducible verification fixtures to
the intact Egor v0.27 project. It does not claim to analyze the missing
actual ZEOM 36x36 matrix or to reproduce FoSeRL's algorithms.

```
python3 igor_wheel_zeom_v28.py --out igor_wheel_zeom_v28_audit.json --csv igor_wheel_zeom_v28_geometry.csv
python3 egor_v28.py
python3 -m unittest discover -q
```

The wheel experiment compares four precise observables, and discovers the
practical difference between O(N^-2) and O(N^-1) apparent convergence. The
spectral fixture retains two exact null modes and adds a third at parameter
zero, verifying the finite-dimension analog of rank-dependent generic
pseudoinverse specialization. The proof gate requires an actual specified
synthetic loss model and rejects a zero-error finite sample as worst-case
proof. See `EGOR_V28_WHEEL_SPECTRAL_BOUNDARIES.md`.

The old v0.27 files are unmodified; the source archive's complete 302-file
content hash comparison is recorded in the validation receipt.
