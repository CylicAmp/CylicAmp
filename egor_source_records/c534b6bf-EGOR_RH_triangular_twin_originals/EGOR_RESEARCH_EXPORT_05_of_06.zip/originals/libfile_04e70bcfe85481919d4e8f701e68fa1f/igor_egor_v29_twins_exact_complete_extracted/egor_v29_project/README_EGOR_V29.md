# Egor v0.29 — Twin-prime decimal complements and run-length 246

The archive preserves the v0.28 project and adds pure-integer mathematical analysis, falsifiable controls, a prime-index verification program using one bit per odd candidate, tests, and the proof report.

From the project directory:

```bash
python3 igor_twins_v29.py --max-k 120 --out igor_twins_v29_audit.json
python3 egor_v29.py
python3 -m unittest discover -q
# Optional large prime-index verification (~14 MB sieve plus runtime overhead)
g++ -O3 -std=c++17 igor_prime_index_verify_v29.cpp -o verify_prime
./verify_prime
```

The 18-step factor theorem is exact, as is the paired 3-digit complement identity for denominators dividing 1001. The externally published originality of the combined observation is not established. The prime-gap 246 is a historical sieve-theoretic upper bound, not a discovered member of the repeated-digit sequence.

Everything in `igor_twins_v29_audit.json` is derived from integer operations; no FP32/FP64 conversion or threshold-based comparisons are used for the number-theory calculations.
