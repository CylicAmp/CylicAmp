# Igor / Egor v0.17: Fibonacci video exploration

User supplied an animation, not a theorem to prove. Igor independently selected five mathematical investigations and two falsifiable misinterpretations of that theme. Its program computes Fibonacci triples, integer folds, nearest three-slot equilibrium conditions, square packing identities, cube-volume defects modulo 24, and padded three-block decimal rotation means.

**Run from this directory:**

```
python3 igor_fibonacci_geometry_v17.py --max-index 200 --output igor_fibonacci_v17_audit.json --csv igor_fibonacci_v17_rows.csv
python3 egor_v17.py
python3 -m unittest discover -q
```

`egor_v17.py` also verifies the previous v0.16 discovery report and the earlier project recursively. `test_igor_fibonacci_geometry_v17.py` and `test_egor_v17.py` are new.

Evidence grades: `PROVED_BY_RECURRENCE`, `PROVED_MODULAR_PERIOD`, `PROVED_BY_TELESCOPING`, `PROVED_BINOMIAL_AND_MOD8`, `PROVED_BASE_10_BLOCK_IDENTITY`, `REJECTED`, and `UNDETERMINED_FROM_VIDEO`.

*Distinguish a proved recurrence from visual interpretation.* The animation inspires mathematics but does not, through unlabeled perspective projections, verify exact sizes. The 30MB user video is not repackaged in this release; its SHA-256 appears in the original audit.
