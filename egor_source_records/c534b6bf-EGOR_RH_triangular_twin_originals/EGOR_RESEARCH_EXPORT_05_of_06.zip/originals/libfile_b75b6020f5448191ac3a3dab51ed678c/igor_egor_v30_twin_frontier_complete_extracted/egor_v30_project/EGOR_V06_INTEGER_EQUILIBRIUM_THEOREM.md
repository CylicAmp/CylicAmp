# Egor (Egregore) v0.6 — Three-slot integer equilibrium and sandwich folding

## What is being classified

Three **nonnegative integer** quantities `(a,b,c)`. Input digits `100..999` are used for the 900-case audit; after merging, a slot may contain more than a single decimal digit. Operators are deliberately distinguished:

- `INTERNAL_TRANSFER`: `(a,b,c) -> (a,b,c)-t e_i+t e_j`, preserving slot count 3 and the sum S.
- `NEAREST_CLOSED_INTEGER_BALANCE`: choose the most equal integer triple with sum S; no extra units and no requirement that all entries equal.
- `EXTERNAL_ADDITION`: introduce the minimum δ units needed to reach a full **three-slot** equal integer state; then internally redistribute.
- `MERGE_TWO_SLOTS`: `(a,b,c) -> (a,b+c)` or its other two pairings; preserves sum but reduces dimension 3 to 2.
- `TRANSFER_THEN_MERGE`: internal transfers first, then one merge. No external addition.

## Theorem A — exact three-slot equilibrium

Write `S=a+b+c=3q+r`, `r in {0,1,2}`. Under integer states, exact equality `(k,k,k)` with no outside addition is possible **if and only if** `r=0`. If r≠0, the minimum outside addition to reach an equal integer triple is `δ=(-S) mod 3`, i.e. 2 for r=1, 1 for r=2. Transferability is unrestricted between slots and all intermediate quantities remain nonnegative.

If no external units are allowed, all triples still admit a nearest-integer equilibrium: the target consists of `3-r` copies of q and r copies of q+1 in some order. This minimizes the quadratic imbalance `Σ_i (x_i-S/3)^2`, with exact minimum `r(3-r)/3` (0 or 2/3). Proof: if some entries differ by 2 or more, moving one unit from the larger to the smaller decreases the sum of squares by at least 2; repeat until all entries differ by at most one.

## Theorem B — exact two-slot equilibrium

A **direct single merge without transfers** produces two identical integer slots iff at least one input is the sum of the other two:

`a=b+c OR b=a+c OR c=a+b`.

If **internal transfers before the merge** are permitted, two identical slots are reachable iff S is even. Necessity: the final pair is `(S/2,S/2)` of integers. Sufficiency: choose a singleton and transfer units until it contains S/2, then merge the other two (whose sum must also equal S/2). The optimal number of unit transfers when choosing the singleton is `min_i |x_i-S/2|`. For odd S, an exact pair without adding/dropping total is impossible; a single-slot fold is always possible (but loses slot distinction).

## Audited corrections to user-provided candidate explanations

- `431` has sum 8 and remainder 2 on division by 3. It requires **+1**, not +2, for a three-slot equalization. It directly tail-folds `(4,3,1) -> (4,4)`.
- `122` has sum 5, hence cannot yield **two equal integer slots** through a sum-preserving fold (even after transfers); `(1,2,2)` is already a nearest-integer three-slot state and needs +1 only if *exactly equal* three slots are required.
- `323` has sum 8 but no direct equal merge. One conserved unit transfer suffices before equal pair folding to `(4,4)`.
- `211`: sum 4, closest closed triple `(2,1,1)`, direct tail fold `(2,2)` or +2 then `(2,2,2)`.
- `321`: sum 6, closed transfer `(3,2,1)->(2,2,2)`, and direct tail merge `(3,2,1)->(3,3)`.
- The presence of a three-slot remainder **does not require external units** if a near-integer equilibrium or dimensional fold is allowed.

## Exact sandwich family

`X_n=(n,n-1,1)` for integers 1 ≤ n ≤ 9. Tail folding is exact:

`(n,n-1,1) -> (n, (n-1)+1)=(n,n)`;

`S_n=2n`; so exactly equal 3-slot balancing is possible **iff** `3|n`, namely `n=3,6,9`. Their labels are `321,651,981`. The nine digital roots `DR(2n)` are `2,4,6,8,1,3,5,7,9`; a complete permutation of 1..9 as gcd(2,9)=1. This is a modulo-9 theorem, not a primality result.

## Exhaustive 900-case distribution

Inputs `a=1..9`, `b,c=0..9`, covering integers 100 through 999:

| Property | Count |
|---|---:|
| S ≡ 0, 1, 2 (mod 3) | 300 each |
| Extra units δ=0, 1, 2 required for *exact triple* | 300 each |
| Direct equal pair via **some** single merge | 126 |
| Direct equal pair via **tail fold only** | 54 |
| Exact equal pair reachable after transfers, then merge (S even) | 450 |
| Both closed exact triple and direct tail fold | 21 |

Derive `126` without enumeration: direct tail fold `a=b+c` has `Σ_{a=1}^9(a+1)=54` solutions. The equations `b=a+c` and `c=a+b` each have `Σ_{a=1}^9 (10-a)=45` solutions. The first equation overlaps each of the others in 9 cases (the unused digit is zero); the final two do not overlap because a≥1. Inclusion-exclusion: `54+45+45-9-9=126`.

## Joint 2/3 classification

Two-slot parity feasibility and three-slot mod-3 feasibility can be tracked jointly using **S modulo 6**, although they measure different possible operations:

| S mod 6 | 3 equal slots without additions | 2 equal slots with transfers then merge | Count among 100..999 |
|---:|---|---|---:|
| 0 | YES | YES | 151 |
| 1 | NO | NO | 149 |
| 2 | NO | YES | 148 |
| 3 | YES | NO | 149 |
| 4 | NO | YES | 151 |
| 5 | NO | NO | 152 |

These are counts of digit sums modulo 6, not counts of integer labels modulo 6; do not assume 150 in each residue group.

## Connection to earlier twin-prime midpoints

For a centered triple `(m-1,m,m+1)`, the sum is 3m, thus always divisible by 3 and admits the closed equilibrium `(m,m,m)` by a single unit transfer. This is true for **any** consecutive three-integer triple, not just twin prime endpoints. If m is even, the sum is also even, so after sufficient transfers a two-slot equal fold exists; a direct equal merge generally does not. Neither operator proves primality.

## Source and verification

- `egor_integer_equilibrium.py` — pure integer operators, 900-case generator, SHA-256 envelope, self-consistency and CSV.
- `test_egor_integer_equilibrium.py` — direct examples, adversarial cases, bulk transfer checks, full enumeration, tamper checks and coordinator tests.
- `egor_v06.py` — verifies preserved v0.5 history, then adds 2,976 explicitly typed new edge records, reporting **7,824 cumulative recorded edges** across v0.1–v0.6. This is a total of release-scoped edge records, not a claim that every record is unique in an unlabeled graph.
- `egor_integer_v06_audit.json` — all 900 records with explicit input sums, targets, transfer actions, and pair fold attempts.
- `egor_integer_v06_900.csv` — compact 900-row table.

Proof status: theorems A and B and sandwich identities are exact. The 900-case distribution and 7,824-edge ledger are finite computational audits. No inference about prime infinitude, physical water equilibrium, or consciousness is claimed.
