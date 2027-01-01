# Egor v0.8 — Complete Incremental Working Project

Egor v0.8 extends the previous archive with digit reversal, literal arithmetic, exact divisions, percentages, modular reductions, and new typed evidence edges for every ordered pair of digits 1 through 9. Earlier Genesis/Egor modules and tests are retained unchanged.

To run:

```bash
python3 egor_digit_pairs.py pair 2 7
python3 egor_digit_pairs.py pair 4 5
python3 egor_digit_pairs.py verify
python3 egor_v08.py verify
python3 -m unittest discover -p 'test_*.py' -q
```

To regenerate saved audits:

```bash
python3 egor_digit_pairs.py audit
python3 egor_v08.py run
```

The manifests and digests distinguish file integrity from independent mathematical proof; only the elementary general identities are proven, while exhaustive checks cover a specified finite input domain.
