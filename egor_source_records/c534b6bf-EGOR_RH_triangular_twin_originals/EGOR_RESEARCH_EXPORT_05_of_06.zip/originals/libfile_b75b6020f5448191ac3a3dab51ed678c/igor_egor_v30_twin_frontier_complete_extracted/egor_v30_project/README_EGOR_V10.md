# Egor v0.10 — Matrix / Orbit / 37-Digit Integration

Preserved v0.9 files: **97**, byte-for-byte identical to the contents of `egor_v09_alternating37_complete.zip`. New modules and audits are additive, not replacements.

| Artifact | Contents |
|---|---|
| `egor_orbit_matrix_v10.py` | Pure-stdlib exact matrix, cyclic-number, decimal and 37-digit arithmetic |
| `egor_v10.py` | Unified audit coordinator; verifies v0.9 first |
| `egor_orbit_matrix_v10_audit.json` | Recomputed and SHA-256 checked current mathematical data |
| `egor_unified_v10_audit.json` | v0.9+v0.10 typed transformation graph ledger |
| `egor_v10_growth_37.csv` | All 37 complementary word pairs with roots and integer sums |
| `egor_v10_orbit_pairs.csv` | Three pairwise arithmetic and percent/cent results |
| `EGOR_V10_MATRIX_ORBIT_37_THEOREM.md` | Full statements, derivations, corrections and proof limits |
| `test_egor_orbit_matrix_v10.py`, `test_egor_v10.py` | Exact tests, exhaustive enumeration, upstream verification and tamper rejection |
| `egor_v10_provenance.json` | File hashes, preservation and test status |

Run `python3 -m unittest discover -q` from the extracted directory. No external packages are required for the new module.

Important distinction: numerical equality/digital-root equivalence is a modular arithmetic result, not a demonstration of any unproven number-theory conjecture.
