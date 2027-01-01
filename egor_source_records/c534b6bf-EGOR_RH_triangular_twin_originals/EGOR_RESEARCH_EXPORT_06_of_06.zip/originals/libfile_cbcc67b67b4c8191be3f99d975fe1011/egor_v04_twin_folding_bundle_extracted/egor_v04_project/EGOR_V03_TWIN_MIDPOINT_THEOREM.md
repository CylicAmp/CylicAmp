# Egor v0.3 — 99 Twin-Prime Midpoints / Modular Capacity Audit

Status legend: **EXACT** mathematical implication; **FINITE_VERIFIED** independently enumerated up to a stated bound; **OPEN** conjectural; **NOT_ESTABLISHED** analogy rather than a derived relation.

## Original 99-row data

The user-supplied 99 rows, reproduced in `twin_midpoints_user_99.csv`, agree exactly with the first 99 twin-prime pairs independently obtained by trial division, ending `(3767,3769)` with midpoint `3768`.

- Row 1: `(3,5)`, midpoint 4, `4=1*3+1`, exceptional.
- Rows 2–99: midpoint `6k`, hence `6k/3=2k`, exactly even number of three-blocks.
- 98/98 ordinary midpoints divisible by six; 98/98 ordinary prime-pair products have digital root 8.
- 10 neighboring twin-pair midpoints separated by exactly 6; each gives a four-prime pattern `(6k-1,6k+1,6k+5,6k+7)`.
- In the 98 k-indices, k mod 5 counts are {0:32,1:1,2:35,3:30,4:0}; the k=1 exception is `(5,7)`, where the endpoint equal to five must not be eliminated.

## Theorem 1 — Forced 6k center (EXACT)

For primes `p,p+2` with `p>3`, each endpoint is odd; the center `m=p+1` is even. Among `p,p+1,p+2` exactly one is divisible by 3, and neither endpoint can be divisible by 3, so `3 | m`. Thus `m=6k` for a positive integer k. Consequently

```
p=6k-1, m=6k, q=6k+1
m / 3 = 2k   (even number of groups)
m / 6 = k
p+q = 12k
p*q = 36k*k - 1
p*q ≡ -1 (mod 36)
DR(p*q) = 8
```

The middle-product identity also holds when the endpoints are composite, so a digital-root-8 fingerprint alone does not establish primality. Counterexample `k=4`: `(23,25)` with midpoint 24 and product 575, digital root 8, although 25 is composite.

## Theorem 2 — Forced local exclusions (EXACT)

Given an auxiliary prime l>=5, a candidate pair `(6k-1,6k+1)` avoids divisibility by l precisely when

```
k != inv_l(6) (mod l) and k != -inv_l(6) (mod l).
```

Since l is not 2 or 3 and the two forbidden classes are distinct, exactly `l-2` out of `l` residue classes remain. This is a **sieve of candidates**. An endpoint equal to l itself can legitimately be prime even while its residue is zero, creating small initial exceptions such as `(5,7)`, `(11,13)`.

| Auxiliary primes | Residues per period k | Allowed classes | Exact surviving fraction |
| --- | ---: | ---: | ---: |
| 5 | 5 | 3 | 3/5 |
| 5,7 | 35 | 15 | 15/35 = 3/7 |
| 5,7,11 | 385 | 135 | 135/385 = 27/77 |
| 5,7,11,13 | 5005 | 1485 | 1485/5005 = 297/1001 |

The counts follow from the Chinese remainder theorem because all moduli are distinct primes. These are proportions among integer candidate **indices k**, not observed proportions of actual twin primes.

## Theorem 3 — Three digital-root classes (EXACT)

For each positive k, the midpoint and endpoint roots satisfy:

| k mod 3 | DR(6k-1) | DR(6k) | DR(6k+1) | DR(product) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 5 | 6 | 7 | 8 |
| 2 | 2 | 3 | 4 | 8 |
| 0 | 8 | 9 | 1 | 8 |

This follows from `6 ≡ 6 (mod 9)` and `36k²-1 ≡ 8 (mod 9)`.

## Theorem 4 — Adjacent midpoint gaps of 6 (EXACT)

If both midpoint indices k and k+1 generate twin primes, the four numbers

```
6k-1, 6k+1, 6k+5, 6k+7
```

are prime. For these four to avoid factor 5, the index must satisfy `k ≡ 2 (mod 5)`, except for early cases where an endpoint equals 5. There are exactly 10 such adjacent-center cases among the first 99 twin-prime pairs. This filter does not force all four members to be prime.

## Interpretation / proof boundaries

- **EXACT:** Structural midpoint and local modular constraints are valid for arbitrarily large integers.
- **FINITE_VERIFIED:** The first 99 pairs, ten adjacency events, residue counts, full 5005-class wheel and tests have been checked with the included code.
- **OPEN:** Infinitely many twin primes; conjectural prime-pair asymptotics are not established by the finite calculations here.
- **NOT_ESTABLISHED:** Fluid equilibrium, pressure, and cup capacities are analogies to candidate occupancy, not proven mechanisms for prime distribution.
- The mapping from triangular cup capacity `T_n` to midpoint index `k=T_n` remains a *chosen sample* in Egor v0.2, not part of the midpoint theorem.

## Reproduce

From this directory:

```bash
python3 egor_twin_midpoints.py --input twin_midpoints_user_99.csv --output egor_twin_midpoint_audit.json
python3 egor_twin_midpoints.py --input twin_midpoints_user_99.csv --output egor_twin_midpoint_audit.json --verify
python3 egor_v03.py verify --workdir . --out egor_unified_v03_audit.json
python3 -m unittest discover -p 'test_*.py' -q
```
