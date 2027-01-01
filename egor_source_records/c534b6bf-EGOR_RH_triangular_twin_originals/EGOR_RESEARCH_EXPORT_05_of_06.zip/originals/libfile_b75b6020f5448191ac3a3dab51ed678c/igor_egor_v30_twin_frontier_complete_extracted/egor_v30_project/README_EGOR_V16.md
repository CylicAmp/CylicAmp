# Igor / Egor v0.16 — Autonomous hypothesis explorer (bounded)

Run without specifying a mathematical hypothesis:

```bash
python3 igor_autonomous_explorer_v16.py --steps 200000 --seed 20261009 --output exploration.json --csv boundaries.csv
python3 egor_v16.py
python3 -m unittest discover -q
```

The explorer shuffles three existing research areas (three-slot unit transfers, spatial Langton dynamics, digit reversals), searches for stable formulas or refutations, then validates them against the remaining held-out data or independent mathematical reference implementations. This is an honest bounded experiment, not unlimited autonomous discovery.

The central new result is the translated 34-cell update motif and its XOR overlap formula, yielding exactly 11 original-black holes across every tested complete highway boundary after the first. See `EGOR_V16_UNDIRECTED_DISCOVERY_THEOREM.md` for derivation and evidence limitations.

Outputs: `igor_autonomous_v16_audit.json`, `igor_autonomous_v16_boundaries.csv`, original project modules, tests and manifest.
