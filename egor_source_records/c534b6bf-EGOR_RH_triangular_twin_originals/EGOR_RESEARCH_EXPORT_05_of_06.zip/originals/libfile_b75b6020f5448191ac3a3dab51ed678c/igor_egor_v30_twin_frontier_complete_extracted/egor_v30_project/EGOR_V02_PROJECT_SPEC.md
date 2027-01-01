# Egor (Egregore) v0.2 — Capacity, equilibrium, twin primes

**Purpose:** Preserve the v0.1 Genesis/Egregore verified research engine and add a rigorously typed bridge from sequential capacity thresholds to prime candidate lattices. Hydraulic flow is an analogy, not a primality mechanism. Every unproved or undefined claim remains labeled.

## 1. Exact capacity model

Let cup i have capacity i volume units; total supplied input is V. Fill cups in order, forwarding only surplus. Then the total reservoir capacity after n cups is

    T_n = n(n+1)/2.

Cup i holds `min(i, max(0, V - T_(i-1)))`. The final outlet carries `max(0, V-T_n)`. Exact balance is `stored + outlet = V`. Once all cups are full, later inflow exits the outlet, holding the cup volumes constant. This is a static lossless cascade; it says nothing about time-dependent pressure/velocity unless geometry, flow law and input rate are defined.

For n→n+1, the added unit 1 is fraction `1/n` of the old total and `1/(n+1)` of the new total. For 2→3 these values are 50% and 33 1/3%. Their sum is 83 1/3%, **not 88%**. `2-(50% of 2)=1`, while `2+1=3`: these are distinct calculations.

## 2. Candidate twin-prime structure

All twin primes except (3,5) are of the form `(6k-1,6k+1)`. For primes >=7, the possible **lower** residues are `(11,17,29)` modulo 30; with 2,3,5,7 removed, 15 residues remain modulo 210. The sieve only eliminates guaranteed composite positions; remaining positions need primality testing. Small prime-factor exceptions such as the twin prime pair (5,7) must be preserved.

The digital-root pairs of every `6k±1` candidate are `(5,7)`, `(2,4)`, `(8,1)`, cycling as `k mod3 = 1,2,0`. Those patterns are not sufficient to guarantee prime endpoints.

## 3. Chosen capacity-to-prime bridge

Select `k=T_n`. This maps the nth capacity threshold to the candidate pair

    P_n = (6*T_n-1, 6*T_n+1) = (3n(n+1)-1, 3n(n+1)+1).

This is a **modeling choice**, not an implication of water mechanics. It yields (5,7), (17,19), (35,37), (59,61), (89,91), etc. Some pairs are twin primes, some are not. The modulo-5 obstruction is exact:

    n mod5 :   0 1 2 3 4
    T_n mod5:  0 1 3 1 0

For n≡1 or3 modulo5, at least one endpoint is divisible by 5. There is one small exception n=1, producing p=5. Among n=1..1000, 400 such indices arise: 399 are genuinely excluded by this argument and 1 is the small exception. A finite independent primality check finds 50 twin-prime pairs among those 1000 indices. No infinite-family result is inferred.

## 4. Finite computational benchmarks

Under the inclusive upper-member bound q<=100000, exactly 1224 twin-prime pairs occur, of which 1222 have p>=7; their three digital-root classes have counts 418/401/403. The mod30 sieve leaves 9999 candidate p>=7, and the mod210 sieve leaves 7143. These are finite counts, not primality guarantees.

## 5. Software integration and verified evidence

`egregore_core.py` remains **unchanged**. The original 1774 typed transformation edges are retained in its v0.1 report. `egor_capacity_twin.py` adds triangular capacities, lossless overflow calculations, sieve constraints, primality tests, audit generation and audit verification. `egor_v02.py` verifies *both* parent reports and emits a unified v0.2 report containing **600 new typed links**, six per each of the first 100 triangular thresholds. The chosen scale-by-six link is explicitly marked `multiply_by_6_CHOSEN_BRIDGE`. It is not a causal claim about prime generation.

The earlier Genesis three-number balancing, rotation, grouped digit folding and Collatz modules remain in the archive. A hash manifest records distributed file bytes.

## 6. Reproduce

Requires Python 3.10+ and its standard library; execute from this directory:

```bash
python3 -m unittest -q test_egregore_core.py test_genesis_phase36_37digit_folding.py test_genesis_phase37_macro_micro_collatz.py test_genesis_three_number_engine.py test_genesis_three_number_rotation.py test_egor_capacity_twin.py test_egor_v02.py
python3 egor_capacity_twin.py verify egor_capacity_twin_audit.json
python3 egor_v02.py verify egor_unified_v02_audit.json
python3 egor_capacity_twin.py run --limit 100000 --triangular-n 1000 --out egor_capacity_twin_audit.json
python3 egor_v02.py run --out egor_unified_v02_audit.json
```

Audited statuses: `EXACT` for identities; `FINITE_VERIFIED` for enumerated results; `UNPROVED` for infinitude of twin primes; `UNDEFINED` for physical pressure models; `REFUTED` for arithmetic counterexamples.

## 7. Next implementation targets

1. Generalize the wheel to 2310 and larger squarefree moduli, certifying excluded residues with CRT and small-factor exceptions.
2. Compare triangular threshold sampling against pre-registered, residue-matched control samples, avoiding uncorrected post-selection bias.
3. Define fluid mechanics only once physical pressure, geometry, time, and boundary conditions are given.
4. Extend connected Genesis hypotheses without modifying verified historical reports.
