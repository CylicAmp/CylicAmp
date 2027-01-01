# EG v0.38: visible recursive inputs

All v0.37 archive files are preserved. This release adds a new bounded, counterexample-guided symbolic learning domain; it does not claim additional neural training or world-first novelty.

## Coverage gap

The v0.37 neural dataset covered only triangular periods, cyclic integrality, twin divisibility obstructions, and binary16 stagnation. Its symbolic queue was exhausted. Programs and conversation text are not automatically converted into research domains. Source refresh queries are plans, not an autonomous crawler. The original user-specified ZEOM matrix entries remain unavailable; synthetic fixtures cannot replace them.

## Actual recursive run

Round 1 fits residue hypotheses to 6 and 28. Round 2 adds 496. Round 3 computes all proper-divisor sums through 200,000 and adds 8128. Each round tests its hypotheses against four frozen larger positive inputs, independently verified by exact divisor sums. Failed hypotheses remain visible. Only the mod36 rule has a separate mathematical justification; other passing finite rules remain hypotheses.

Euclid–Euler gives an even perfect number N=2^(p−1)(2^p−1), where p is prime. p=2 gives 6; p=3 gives 28. For p>3, p mod6 is 1 or5; powers of 2 modulo9 have period6, and both cases give N=1 mod9. For p>=3, N=0 mod4. CRT gives N=28 mod36. The trace checks both mod9 cases and every CRT residue explicitly. This is a mathematical argument with executable arithmetic obligations, not an external proof-kernel certificate.

The range contains 99,998 even inputs. Digital-root screening quarantines 88,886; mod36 quarantines 94,442: 5,556 additional claims. No exact perfect positive in the range is rejected. 64 and 100 pass screening but fail sigma(N)=2N. Passing is never trusted acceptance. Odd-perfect claims return UNKNOWN_SCOPE; invalid inputs including bool return INVALID_INPUT. Quarantine concerns claimed even-perfect status, not general execution.

## Run

```bash
python research_v38/recursive_inputs.py
python -m pytest theorem_tests/test_recursive_inputs_v38.py -q
```

Inspect `research_v38/results/input_trace.json` for the actual inputs, three rounds, failed rules, exact divisor sums, proof obligations and counts. Existing neural weights are unchanged.

Further breakthroughs require new candidate generators and proof obligations for each programmed domain, counterexample feedback, independent validation and exact certificates. More epochs on the existing four families do not supply these missing components.
