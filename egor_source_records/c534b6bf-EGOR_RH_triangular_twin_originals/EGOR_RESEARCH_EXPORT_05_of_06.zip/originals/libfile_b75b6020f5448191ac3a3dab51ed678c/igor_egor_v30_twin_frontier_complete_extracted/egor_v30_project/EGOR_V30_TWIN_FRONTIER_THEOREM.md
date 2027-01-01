# Egor v0.30 — autonomous twin-prime frontier (12 October 2026)

## Scope and provenance
Builds on the supplied 99 midpoint rows and the previous Egor twin-center, mod-9, mod-37, Eisenstein, χ₋₃, Fourier, and local-wheel research. The discovery question was **not** to reclassify `6k±1`; it was whether the **relation between different midpoint indices** exposes new constraints.

This report presents a new-to-Egor search direction, not a verified new-to-world theorem. Prime k-tuple admissibility and local residue sieves are prior mathematical concepts. A finite scan cannot establish infinitude of twin primes or of doubling chains.

## State and operators
For `k≥1`, let `T(k)=1` if both `6k−1` and `6k+1` are prime, otherwise zero. Define the doubling-depth `L` condition

    D_L(k) = product_{j=0}^{L-1} T(2^j k) = 1.

This is an affine **prime-tuple of 2L linear forms**. It differs from the usual additive prime constellation because its offsets grow multiplicatively with k.

## Theorem A: exact divisibility cascades
For an odd prime ℓ≥5, the forbidden residues of k for the level-j pair are

    k ≡ ± (6·2^j)^{-1}  (mod ℓ).

Let `E_ℓ(L)` be the union of these residues for `0≤j<L`. If `|E_ℓ(L)|=ℓ−1`, then `D_L(k)=1` forces `ℓ|k`, **provided each of the 2L tested prime endpoints is strictly greater than ℓ**. If an endpoint equals ℓ itself, a finite exceptional solution can survive.

The residue enumeration produces the exact implications for k≥20:

| Level count L | Guaranteed prime factors of k |
|---:|---|
| 2 | 5 |
| 3 | 5,7 |
| 4 | 5,7 |
| 5 | 5,7,11 |
| 6 | 5,7,11,13 |

The first two conditions are even valid for **k≥2**:

    D₂(k)=1 → 5|k.
    D₃(k)=1 → 35|k.

Proof mod 5: first pair excludes k≡1,4; second excludes k≡2,3. Nonzero k always hits an exclusion. Proof mod 7: three levels exclude k≡±1, ±2, ±3, exhausting all six nonzero classes.

The k=1 chain `(5,7),(11,13)` is a real exception to the first conclusion because the endpoint 5 is itself prime. This exception must not be discarded by the sieve.

## Theorem B: exact two-point candidate-wheel autocorrelation
For k and k+h to each avoid small-prime divisibility ℓ≥5, the forbidden residues are

    ±6⁻¹, −h±6⁻¹ (mod ℓ).

There are ℓ−4 allowed residues generically, ℓ−3 if `3h≡±1 (mod ℓ)`, and ℓ−2 if `h≡0 (mod ℓ)`. The exact formula (conditions mutually exclusive for ℓ≥5) is:

    c_ℓ(h) = ℓ−4 + 2·1[ℓ|h] + 1[ℓ|(3h−1)] + 1[ℓ|(3h+1)].

For independent small-prime moduli `W=∏ℓ`, CRT gives the **exact number** of candidate residue classes:

    C_W(h) = ∏_{ℓ|W} c_ℓ(h).

This is an exact finite-wheel autocorrelation, not an assumption that primality events are independent. The source code rechecks product counts by enumerating all k modulo W for representative h values, separately from the product formula.

A Fourier analysis can be built on these exact period counts by taking a discrete Fourier transform; this release does not claim a new closed form for the Fourier transform or the twin-prime conjecture.

## Experiment: all prime endpoints ≤3,000,000
Uses an exact byte-per-integer sieve and Python arbitrarily large integer bitsets for correlation. The `(3,5)` twin pair is exceptional and outside `6k±1`; it is excluded. Numbers as integers are exact: no FP32/FP64 assumption, floating point is not used for primality.

| Doubling chain length | Observed chains |
|---:|---:|
| 1 | 20,931 |
| 2 | 185 |
| 3 | 6 |
| 4 | 1 |
| 5 | 0 |
| 6 | 0 |

**Eight-prime witness**: `k=42280` and midpoint centers `253680,507360,1014720,2029440`. All eight endpoints were independently trial-divided:

    (253679,253681)
    (507359,507361)
    (1014719,1014721)
    (2029439,2029441)

This is a **finite verified example**, not a universal theorem, and not a claim of a new record. The 0 count for five levels is bounded by the declared endpoint ceiling.

## Autocorrelation example
Small-prime wheel W=5·7·11·13·17=85,085, all prime endpoints ≤3,000,000; correlation domain k≥18 to avoid false exclusions from endpoints equal to the small primes.

| h | midpoint separation 6h | actual two-twin-pair occurrences | wheel-compatible candidate occurrences | exact residues per full wheel period |
|---:|---:|---:|---:|---:|
| 1 | 6 | 394 | 14437 | 2457 |
| 5 | 30 | 1370 | 57751 | 9828 |
| 35 | 210 | 2059 | 80200 | 13650 |
| 70 | 420 | 2187 | 82494 | 14040 |

Larger observations reflect modular constraints and finite range, not a proven universal distribution. Unlike simple digital-root comparisons, `C_W(h)` is a quantitative prediction for the **candidate lattice** that can be falsified exactly.

## Next recursive hypothesis probes
1. Calculate the exact Fourier spectrum of `C_W(h)`; test factorization into local trigonometric polynomials.
2. Extend the doubling relation to general multipliers a≥2; derive the minimum level where ℓ forces a prime divisor of k, and classify non-generating subgroups.
3. Compare centered twin-pair conditional gap counts against corresponding full-period CRT candidate counts on multiple disjoint ranges, with prospective validation instead of cherry-picked h.
4. Search independent intervals for five-level witnesses; every unobserved interval remains `NOT_FOUND_WITHIN_BOUND`.
5. Consider a three-form link `(6k−1,6k+1,12k−1)` to the Sophie Germain condition `q=2p+1`, then test whether the full four-form constraint creates a different admissibility profile.

## Novelty gate
* `THEOREM`: two exact modular divisibility facts, general forced-root criterion, and exact CRT correlation.
* `FINITE_VERIFIED`: 20,931 / 185 / 6 / 1 / 0 / 0 counted cases, exact witness, all stated bounded by 3M.
* `NEW_TO_EGOR`: scale-doubling relation and conditional midpoint autocorrelation compared with its earlier isolated pair classifications.
* `EXTERNALLY_NEW`: **NOT_ESTABLISHED**.
* `OPEN`: infinitude of twin primes, four/tier chain infinitude, and a full asymptotic for correlated twin occurrences.

## Unscripted expansion: compare scale multipliers 2–12

After the doubling experiment, Igor expanded the multiplier from `2` to every integer `a=2,…,12` and checked simultaneous pair primality at `k,a*k,a²*k,a³*k`, each with the **same prime-endpoint cap of 3,000,000**. The number of admissible starting k differs with a: each multiplier has a different root ceiling and different local residue obstructions. Counts must therefore **not** be compared as equal-sized random samples.

| Multiplier a | Two-level | Three-level | Four-level |
|---:|---:|---:|---:|
| 2 | 185 | 6 | 1 |
| 3 | 132 | 3 | 0 |
| 4 | 336 | 2 | 0 |
| 5 | 263 | 3 | 0 |
| 6 | 398 | 12 | 2 |
| 7 | 122 | 5 | 0 |
| 8 | 113 | 4 | 0 |
| 9 | 183 | 2 | 0 |
| 10 | 197 | 2 | 0 |
| 11 | 186 | 0 | 0 |
| 12 | 74 | 0 | 0 |

For general multiplier a, the level-j forbidden residues modulo ℓ are

    k ≡ ±(6a^j)⁻¹ (mod ℓ), provided ℓ does not divide a.

If `ℓ | a`, that level introduces **no** forbidden residue because `6a^j*k ± 1 ≡ ±1 (mod ℓ)` for `j≥1`.

A distinctive exact mechanism occurs for multiplier **6**:

    6 ≡ +1 (mod 5); 6 ≡ −1 (mod 7).

Therefore the forbidden residue sets for `k,6k,36k,…` are identical modulo **5** and modulo **7**, at every depth. Those two small primes introduce **no extra exclusions beyond the first level**. By contrast, doubling exhausts the nonzero residue classes modulo 5 in two levels and modulo 7 in three levels. That modular mechanism is a verified explanation for why these filters behave differently; it is **not** sufficient to predict the number of actual primes.

Multiplier-6 four-level witnesses include `k=2` and `k=703`. Their sixteen endpoints were checked by an independent trial-division oracle. The executable computes the full table for every run and verifies forced local divisibility whenever k is safely beyond the small-prime endpoint exceptions.

**New active research direction:** optimize the multiplier by a provable per-prime *residue reuse score* instead of looking only at prime counts. Then compare normalized held-out prime counts against that score. The first step is an exact finite group action on residues (existing number theory), while a validated predictive performance claim remains open.
