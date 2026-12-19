# EGOR RSL — OPTIMA v0.1

Design basis: DRAGONSLAYER's requirement to optimize recurrent functions, generate alternative skills and configurations, and grow outward without changing the existing core. OPTIMA is an optional local extension, not a modification of the authoritative RSL dispatcher.

## Execute

Python 3.13 was used; standard library only. Run `python optima.py --out run_new` to create a fresh output directory (an existing directory is rejected). Optionally supply `--core /path/to/existing/egor` to hash every existing file except Python bytecode cache files before and after. The optimizer does not import or modify that core. Run `python use_skill.py run_002` to replay three fresh dispatch checks using the included registry. The receipt records the seed; all case sets and candidate methods can be reconstructed from the source. Wall time depends on hardware and load.

## Procedure

1. Count distinct logical requests, independently of internal benchmark repetitions. The second distinct request for a registered function triggers a bounded optimization run. The demonstration submits two requests per function; it does not observe real RSL traffic.
2. Freeze the baseline, input contract, training and holdout workloads and objective. Correctness is a hard constraint; median batch wall time is the optimization metric. Memory/energy are not measured in this version.
3. Compare alternative algorithms and automatically generate the Cartesian product of lazy/precomputed adjacency and full/early-stop reverse flooding. These are new combinations of known methods, not unrestricted automatic code invention.
4. Reject any method with a mismatched training output or exception; do not award it performance credit. Three deliberately wrong methods are included as negative controls.
5. Select the fastest observed training median, then freeze selection. Check the selected method and baseline independently on holdout cases. Promote only when correctness matches and the candidate takes at most 95% of baseline time in every one of nine interleaved measurement pairs. This is a conservative empirical threshold, not a confidence interval or a guarantee of future speed.
6. Emit a skill record and hash-linked receipts; use the registered method on new requests through the demonstration dispatcher, which independently rechecks its output. Timings in the receipt benchmark raw methods, not the overhead of independent checking or the dispatcher. The dispatcher provides finite verification of each new output, not an arbitrary mathematical proof checker.
7. Stop when the finite candidate library is exhausted. This certifies exhaustion of the declared candidate set, not a global optimum or even a deterministic ordering of runtime on every machine.

## Mathematical basis

- Transfer period: the least positive p satisfying m | qp is m/gcd(m,q), for integer q and positive m. This follows by dividing by the gcd and applying coprimality. The baseline enumerates shifts; the oracle counts distinct residues.
- Boundary census: for integer L>=2 and d>=1, exactly (L-2)^d grid cells lie strictly inside an L^d grid; hence B=L^d-(L-2)^d. Independently partition by the number of boundary coordinates, yielding sum_{k=1}^d binom(d,k)2^k(L-2)^(d-k). The baseline enumerates cells. The user's 64-wide six-dimensional example is 11,919,241,152 boundary cells out of 68,719,476,736 total cells.
- Flood: unit-weight undirected orthogonal lattice, blocked cells excluded. Distances are symmetric; one BFS from the goal finds distances to every reachable start, and the first discovery of a vertex gives its minimum distance. Stop only after all requested starts are found or the queue empties. Unreachable starts return -1. Directed or weighted graphs require a different implementation.

## Growth counters

Six demonstration requests, three recurrence triggers, sixteen candidate entries (including three negative controls), three accepted skill extensions, zero actual shedding events, zero measured requirements for a larger operational skin. RATTLE does not increase for routine benchmarking. SCALE measures per-function raw throughput growth for the fixed workload, not the overall intelligence or storage capacity of EGOR. All receipts are retained in a fresh directory; the content hashes are integrity checks, not adversarial signatures. The historical report is not a durable external ledger unless the user saves the package.

## Prior research

V19 used independent recurrence and fast-doubling holdouts; V20 used bounded productive research, deterministic replay, and honest finite exhaustion. V29 used adaptive Physarum path scheduling. The recovered integrated-test README explains the limited typed immune registry. OPTIMA adds method/configuration comparison and a bounded skill-reuse demonstration. This does not change the previously recovered research or assign new historical lemma numbers.

## Remaining engineering requirements

General registration of production tasks, persistent request counting across sessions, independently validated generated code, resource constraints and worker isolation, multiobjective benchmarks, a full append-only external archive, and connection to the live RSL dispatcher. New domains require explicit input contracts and independent oracles. Re-optimization should be triggered by changed workloads, a new candidate family, or measured regression, not repeated benchmark loops alone. No background execution in ChatGPT is implied.
