# Egor v0.11: Scale / Learn / Discover

This release preserves Egor v0.10 and adds four runnable modules:

- `skill_orchestrator.py`: independently implemented reference and fast implementations for twin-prime midpoint searches and sum-of-squared-first-k-divisors searches.
- `self_learning_loop.py`: repeated finite workloads; verifies exact results against the reference on training/holdout sets, then compares median runtime; configuration proposals, **never source editing**.
- `discovery_process.py`: builds candidates for local modular obstructions in `6k±1` twin-prime searches; algebraically proves or rejects each candidate, with explicit endpoint-equals-filter-prime exceptions.
- `parallel_orchestrator.py`: runs bounded scale, learn, discover processes in parallel, each with distinct output files.

## Run

```bash
cd egor_v11_project
python3 parallel_orchestrator.py run --run-dir ./egor_run_v11 --limit 2500 --iterations 3 --duration 2 --max-candidates 55
python3 parallel_orchestrator.py verify --run-dir ./egor_run_v11
python3 -m unittest discover -q
```

## Scientific / safety commitments

- The words 'discovery' and 'learning' refer to **automated hypothesis checking and measured search-strategy changes**, not autonomous beliefs or model-weight training.
- A frequent pattern is not a proof. Only algebraically certified modular identities are tagged `EXACT_MODULAR_THEOREM`.
- `twin_prime_midpoints` means pairs of form `6k±1` that are both prime. It is not a prime-gap detector for arbitrary `gap` values.
- No universal twin-prime or RH result is claimed. All prime enumerations are finite.
- A local sieve exclusion handles the exception when an endpoint equals the sieve prime (example k=1, prime=5 or 7).
- `divisor_sum` is the explicit condition `n = sum(d_i^2)` where `d_i` are the k smallest positive divisors. No unwarranted odd-number pruning is added.
- No source files are rewritten by the learning loop. Acceptance is *per workload* and requires output equality and observed >=10% speed gain. Runtime improvements measured on this platform are not universal guarantees.
- The supplied `scale_up.sh` is not present in this runtime; the scale worker instead performs a finite independent twin-prime wheel benchmark. No arbitrary shell script is executed.
- Child processes have hard input-work limits. Their outputs are separate and checksummed; no network access is requested.

## Legacy integration

All earlier Egor v0.10 modules and audit artifacts are copied unchanged into this release. The new worker modules import no dynamically generated source code, and the prior project can still be independently verified with:

```bash
python3 egor_v10.py verify
```

## Reversal percentage-root grid (interrupted v0.11 audit, now completed)

`egor_reversal_grid_v11.py` enumerates all 45 unordered distinct pairs of digits 0..9 with exact `N*rev(N)/100` arithmetic and a documented root convention based on integer hundredths.

```bash
python3 egor_reversal_grid_v11.py --out-dir .
```

The earlier 54-pair table mistakenly labeled the 45 distinct-digit pairs; 54 is instead the size of a different population formed by adding the nine **nonzero repeated-digit pairs**. The excluded `00` pair has product root zero, so it is not included in the root-1/4/7/9 distribution.
