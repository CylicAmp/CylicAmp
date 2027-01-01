# Igor / Egor v0.24 — Two-level swap and mirror operator

This update preserves the entire v0.23 release and integrates an independently tested treatment of the user's three two-channel `2111` examples.

Run in this folder:

```bash
python3 igor_dual_reflection_v24.py --max-length 15 --output audit.json --csv counts.csv
python3 egor_v24.py
python3 -m unittest discover -q
```

`igor_dual_reflection_v24.py` specifies a two-block state `A|B`, whole-block exchange S and reflection R (which reverses both block order and character order). The user rows' right-hand operator sequence is S, R, S, not S, S, S. The two output words for every row are reflections of each other.

For words of length L with exactly one 2, the other positions 1, and one nonempty contiguous cut, Igor proves that S and R have `floor(L*L/4)` orbits, including `floor(L/2)` two-state orbits. The algorithm verifies cases through L=15; the symbolic proof is independent. These are new results for the Egor ledger, **not priority claims in the mathematics literature**.

Outputs: `igor_dual_reflection_v24_audit.json`, `igor_dual_reflection_v24_orbits.csv`, proof `EGOR_V24_DUAL_REFLECTION_THEOREM.md`, and `egor_v24_manifest.json` with content hashes. The version retains all historical v0.23 files unchanged.
