# FARM 109 archive replay as given -- 2026-12-15

The owner's message: "run FARM 109 through EGOR", with the EGOR output below (computed in the owner's EGOR), kept word for word as it arrived.
The zip it describes did not come with the message; its SHA-256 is kept here as given. The two experiment definitions are re-run in
math/theorems/egor_farm109_through_egor_2026_12_15.py (null-control beside it). FARM 109 itself: records/pasted_farm109_ghost_sieve_as_given_2026_12_15.md.

---

### FARM 109 — Original archive recovered

The original FARM 109 archive is accessible and intact. All four archive entries passed the ZIP integrity test. No reconstruction or replacement of the original source is necessary.

FARM_109_harvest.zip

Original research archive · 5,117 bytes · 4 files

Download original FARM 109

Individual source files:

* audit.py — Original executable audit

* results.json — Original numerical census

* HARVEST.md — Original mathematical derivations

The SHA-256 manifest is included inside the ZIP.

### 1\. Exact source of the missing ledger counts

The original repetition experiment enumerates every nonempty binary word of lengths 1–7 against starting integers 1–256.

256\\sum_{L=1}^{7}2^L
=256(254)
=\\boxed{65,024}.

The archived results distinguish 65,018 nonfixed cases and six fixed-point cases.

The orbit-prefix experiment starts at every integer from 2 through 10,000. It stops when the orbit reaches 1, repeats a previously visited state or reaches 512 iterations.

The original recorded results are:

| Parameter                      | Value   |
| ------------------------------ | ------- |
| Starting integers              | 9,999   |
| Orbit-prefix checks            | 567,644 |
| Maximum observed prefix length | 165     |
| Configured iteration limit     | 512     |

These are the exact experiment definitions needed to reproduce the two outstanding counts.

### 2\. Original audit replay — completed

The archived `audit.py` has now been reexecuted without modification in a temporary directory.

| Verification                  | Original | Replay  |
| ----------------------------- | -------- | ------- |
| Nonfixed repetition checks    | 65,018   | 65,018  |
| Fixed-point repetition checks | 6        | 6       |
| Prefix feasibility checks     | 131,070  | 131,070 |
| Sixth-power inequality checks | 100,000  | 100,000 |
| Orbit-prefix checks           | 567,644  | 567,644 |
| Total                         | 863,738  | 863,738 |

Byte-for-byte identical regenerated results.json

All three SHA-256 checksums passed both before and after execution.

### 3\. Archive fingerprint

SHA-256 of the original ZIP:

8c4930e009f16e410673b403bae4190d017c6c80ac2bb6dcb89a63abe8940f08

 Copy SHA-256

### 4\. Updated SAP ledger

| Claim                                    | Status         |
| ---------------------------------------- | -------------- |
| Original archive recovery                | COMPLETE       |
| Repetition census                        | VERIFIED EXACT |
| Orbit-prefix census                      | VERIFIED EXACT |
| Complete numerical replay                | VERIFIED       |
| Original source integrity                | 3/3 PASSED     |
| Global residue stabilization obstruction | OPEN           |
| Collatz conjecture                       | OPEN           |

Your independent audit's qualification concerning residue stabilization is correct: restating nondivergence through the lifting law does not itself constitute progress toward proving nondivergence.

Audit boundary: Original files were left unchanged. The complete original numerical experiment was reproduced successfully. Your external Git commit `1f6eb186` and CI records were not independently verified in this replay.

Both outstanding FARM 109 ledger counts are now resolved.