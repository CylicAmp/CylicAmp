# EGOR RSL — Skill Creation and Evolution v0.1

Design basis: DRAGONSLAYER's requirement for repeated-function optimization and outward-only growth. An external extension to the existing OPTIMA v0.1; the parent source is included unchanged. No live RSL dispatcher or model weights are changed.

## Run and reuse

Standard-library Python. From this directory:

```
python evolve.py --out run_new --seed 20261219
python route_skill.py run_new --calibrate
python route_skill.py run_new --task shell_profile --input '[16,4]'
python route_skill.py run_new --task period_batch --input '[[3,333],[336,333],[0,37],[7,37]]' --objective primitive_calls
```

The included `run_001` is a completed execution. New output directories must not exist. Supply `--core /path/to/existing/egor` to compare file hashes before and after; this check was executed on the nine non-bytecode files in the prior local OPTIMA directory. `route_skill.py` can reuse the existing receipt without recalibration. Calibration writes a new routing receipt exclusively; choose a new run directory to recalibrate. No background monitoring is implied.

## Skill creation and evolution

The finite typed plan grammar composes two new functions from existing operators. Each function receives two distinct demonstration requests to trigger its search. Duplicate request identifiers do not trigger extra growth. The shell-profile skill returns all geometric depth-shell counts. The batch-period skill returns a modular period for each input pair, preserving ordering. All plans have input contracts; arbitrary code generation and execution are not supported.

1. Compose a skill from parent operators.
2. Generate candidate plans by changing the sharing/canonicalization policy.
3. Check results against an oracle on training data and a fixed verification set. Reuse of this verification set across successive generations means it is not an untouched final holdout.
4. Promote a new generation only if its training primitive-operation count strictly decreases and its verification count does not increase. Incorrect plans are quarantined. The first composed version establishes the baseline. This is a finite-search policy, not a guarantee of global optimality.
5. Persist separate hash-linked JSON records without overwriting prior records in this single-writer demonstration. Reopen the ledger and test fresh cases. Check independent small-domain enumeration, malformed input rejection, and tampering of a copied record.
6. Measure runtime separately on another fixed workload with a new seed. Route latency-sensitive requests to a descendant only if it is at least 5% faster than the composed version in all nine measured pairs. Otherwise retain the original. Route primitive-operation-sensitive requests to the accepted count-minimizing version. The calibrated route is empirical and workload-specific, not a universal guarantee. Runtime validation in dispatch rechecks each output; raw timings exclude this independent oracle and file I/O.

## Exact mathematics

For width L>=1, dimension d>=1, depth k in 0..floor((L-1)/2), the shell count is max(L-2k,0)^d - max(L-2k-2,0)^d. The counts telescope to L^d. The composed plan calls OPTIMA's power-difference operator on each remaining subcube; the evolved plan computes each positive power once and differences adjacent values. The stratum formula is an independent oracle, additionally tested against direct enumeration. Declared execution domain: L=1..128, d=1..12.

For q integer and m positive, period p=m/gcd(q,m). Canonicalization follows gcd(q+km,m)=gcd(q,m), so caching by (q mod m,m) preserves every output, while caching by m alone does not. Batches up to 10,000 pairs, |q|<=10^12, 1<=m<=10^9. Small-domain direct residue enumeration independently checks the closed form.

## Results and limits

Two newly composed skills; five total accepted versions (including the two first versions), three descendant promotions, two rejected incorrect variants. 3,268 independent enumeration cases, 51 fresh dispatch cases, six malformed requests rejected, duplicate-request suppression and copied-ledger tamper detection passed. No RATTLE increment or actual shedding. Exact primitive operation counts and empirical timings are in `run_001/receipt.json` and `run_001/routing.json`. The period cache reduces GCD calls but is slower on the measured latency workload; the router retains the composed version for latency. Count savings do not establish memory, energy or total resource savings. No unrestricted skill invention, open-ended optimization, production concurrency, authenticated external ledger, or universal proof checker is provided. Hash chains detect the tested local alteration, not wholesale replacement by an adversary; a trusted external head is needed to authenticate a full archive. Original research identifiers are not reassigned.
