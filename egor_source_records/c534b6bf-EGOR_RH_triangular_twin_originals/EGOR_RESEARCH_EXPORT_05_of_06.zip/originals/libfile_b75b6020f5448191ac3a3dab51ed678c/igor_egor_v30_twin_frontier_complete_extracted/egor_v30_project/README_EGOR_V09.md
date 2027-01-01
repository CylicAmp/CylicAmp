# Egor v0.9 — 37-digit alternating word experiment

The new module `egor_alternating37.py` implements the user's six displayed
entry patterns, two canonical growing alternating families, and the
`11->12/21` width-preserving entry transformations.

The previous v0.8 files are copied unchanged (byte-identical). The new
coordinator `egor_v09.py` loads, verifies, and extends prior audit data.

Run:

```bash
python3 egor_alternating37.py run
python3 egor_alternating37.py width --digits 37
python3 egor_v09.py run
python3 egor_v09.py verify
python3 -m unittest discover -q
```

Important outputs: `egor_alternating37_v09_37rows.csv`,
`egor_alternating37_v09_audit.json`, `egor_unified_v09_audit.json`,
`EGOR_V09_ALTERNATING37_THEOREM.md`.
