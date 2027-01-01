# Igor / Egor v0.23 — Typed plain-break capture

This release formalizes proposed Axioms 37–40 without changing any source or data bytes from v0.22. It distinguishes flat position rotation, cumulative digit mass, user-defined hierarchy trigger, and typed capture at a particular position.

- Flat orbits `2111,1211,1121,1112` have mass/root five; `211,121,112` have mass/root four.
- The unindexed `1,111(2)` annotation is ambiguous. The only executable grammar for the one-marker family is `1,111(2)@p`, where initial `1` is metadata and `p` identifies the position of the existing 2.
- Two-block level swapping flattens to a variable-length ordinary rotation. It is not a new flat numeric operation.
- The richer state space stores the exact boundary mask; one-marker words of length L have `L*2^(L-1)` distinct tagged contiguous hierarchies.
- `0/9/1` reset/carry and a forced break at 5 are left undefined or explicitly policy-defined, rather than presented as proven consequences.
- Mathematical validity and external originality are kept separate; **no world-first claim** is made.

## Execute

```bash
python3 igor_hierarchy_v23.py --output audit.json --csv captures.csv
python3 egor_v23.py
python3 -m unittest discover -q
```

The project remains standard-library only for the new module. The previous v0.22 project files are verified byte-for-byte against their source ZIP. Repeated research runs do not invent missing hierarchy rules.
