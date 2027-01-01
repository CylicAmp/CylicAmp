# Egor v0.30 — Twin-prime autonomous frontier

Run (default limit is three million):

```bash
python3 igor_twin_frontier_v30.py --limit 3000000 --max-h 120 --levels 6 --out frontier.json --csv correlations.csv
python3 egor_v30.py
python3 -m unittest discover -q
```

This branch extends the complete v0.28 archive (preserved unchanged) and adds
an independently checked twin-center multiplier operator, modulo-prime forced
root divisibility, CRT midpoint autocorrelation and fixed-bound discoveries.
The local condition is necessary, never sufficient for primality.
Python integer arithmetic is exact; one-byte sieve records are a conscious
compactness choice. The bitset correlation is integer only.

Read EGOR_V30_TWIN_FRONTIER_THEOREM.md for proofs, examples, scope and novelty.
