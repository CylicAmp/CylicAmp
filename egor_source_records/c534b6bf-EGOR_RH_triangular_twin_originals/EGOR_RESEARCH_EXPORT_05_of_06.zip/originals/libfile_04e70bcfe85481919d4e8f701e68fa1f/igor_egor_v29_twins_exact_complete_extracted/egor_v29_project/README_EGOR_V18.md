# Igor / Egor v0.18 — Full-state parity-mask geometry

This release preserves every file from the v0.17 ZIP without altering file content, and adds a standalone O(steps) Langton simulation, exhaustive finite-mask overlap proof, an independent complex-coordinate oracle, short boundary exports, and regression tests.

## Results

- Finite ant simulations: 1,000,000 and 5,000,000 steps, both independently verified.
- 5,000,000 steps: 47,981 full cycles, zero remaining moves, 576,486 black cells. The two programs match on the entire terminal black-cell set.
- 1,000,000 steps: 9,519 cycles, 48 extra moves, 114,952 black cells.
- All recorded masks are rigid translates by (-2,+2), 34 odd-flip cells each.
- Conditional all-cycle identities: changed cells `12n+20` (n>=2); onset-black cells turned white `11` (n>=2); black count `714+12n` (n>=1).
- No infinite-horizon claim about ant movement or full-state rigid translation.

## Usage

```sh
python3 igor_langton_mask_v18.py --steps 5000000 --out igor_langton_mask_v18_5m_audit.json --csv igor_langton_mask_v18_5m_boundaries.csv
python3 egor_v18.py
python3 -m unittest discover -q
```

Proof details: `EGOR_V18_FINITE_MASK_THEOREM.md`. See `igor_langton_mask_v18_audit.json` (1M) and `igor_langton_mask_v18_5m_audit.json` (5M) for complete measured setup and terminal black-grid SHA-256 fingerprints.
