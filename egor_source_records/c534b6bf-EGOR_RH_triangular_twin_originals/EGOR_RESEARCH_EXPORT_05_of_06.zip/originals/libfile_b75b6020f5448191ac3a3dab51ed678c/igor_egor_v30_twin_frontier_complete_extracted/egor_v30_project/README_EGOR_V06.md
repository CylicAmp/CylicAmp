# Egor v0.6 — Audited integer folding

Unifies the original `123 -> 222` closed 3-slot transfer, `211 -> 22` exact 2-slot merge,
`321 -> 222` and `321 -> 33` dual paths, and the nine `101..981` sandwiches. Preserves all previous files and verification modules from Egor v0.5.

```sh
python3 egor_integer_equilibrium.py run
python3 egor_integer_equilibrium.py verify
python3 egor_integer_equilibrium.py triple --values 4 3 1
python3 egor_v06.py run
python3 egor_v06.py verify
python3 -m unittest discover -p 'test_*.py' -q
```

The 900-row JSON audit covers every three-digit integer 100..999. See `EGOR_V06_INTEGER_EQUILIBRIUM_THEOREM.md` for proofs, classification, correction of the 431 remainder, and the two-slot folding criterion. Subtasks use standard library only.
