# Egor v0.15 — Complete integrated project

**Addition:** exhaustive balancing of 999 fixed-width three-digit strings, plus proof tests for all 1,000 digit triples; head/tail folding that never conflates `5,10` with the decimal number `510`; new operator and theorem auditing of user-supplied patterns.

Preserves Egor v0.14 without modifying previous source/data files. The new coordinator calls the v0.14 coordinator. The proposed `111–121–212` etc. exclusions are recorded, not imposed, pending a deterministic predicate. `RO|LO` / `LE|RO` remains undefined rather than being interpreted as positions or turns.

```bash
python3 egor_three_slot_v15.py --input 735
python3 egor_three_slot_v15.py --output egor_three_slot_v15_audit.json --csv egor_three_slot_v15_999.csv
python3 egor_v15.py
python3 -m unittest discover -q
```

The 999-input CSV supplies source, sum, root, remainder, optimal target, deterministic transfer count, and exact energy numerator `3E`. The JSON contains full paths for selected examples and source strings of proposed exclusions.
