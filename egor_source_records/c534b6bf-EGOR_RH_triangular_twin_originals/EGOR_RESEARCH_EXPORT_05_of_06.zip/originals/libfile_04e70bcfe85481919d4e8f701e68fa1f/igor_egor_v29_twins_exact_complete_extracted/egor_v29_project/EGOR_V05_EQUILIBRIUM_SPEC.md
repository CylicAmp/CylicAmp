# Egor v0.5 — Exact Three-Point Equilibrium Orbit

## Source observation

Cyclic slot rotations of `(1,2,3)` are `(1,2,3) -> (3,1,2) -> (2,3,1) -> (1,2,3)`.
The corresponding inwards one-unit transfers are `(+1,0,-1)`, `(-1,+1,0)`, `(0,-1,+1)`.
They all reach `(2,2,2)` and their vector sum is `(0,0,0)`.

## Formulas

Let `m` be any integer and `x=(m-1,m,m+1)`.
Let `C(a,b,c)=(c,a,b)`, the cyclic slot-permutation operator. Then `C^3=I`.
Let `e=(m,m,m)`. A single right-to-left one-unit transfer `v=e-x=(+1,0,-1)` gives `x+v=e`.
Rotated vectors `Cv`, `C^2v` balance the other two orientations. Their sum is zero.

For all cyclic states, the centroid is
`(x+Cx+C^2x)/3 = e`, as an identity over rational vector space.
The averaging matrix `B=(I+C+C^2)/3 = J/3` is a rank-1 orthogonal projector:
`B^2=B`, eigenvalues `1,0,0`.

`||v||^2 = 2`; `v·Cv = v·C^2v = Cv·C^2v = -1`, giving 120-degree angles.
The three cyclic states form an equilateral triangle. Including the three reflected states yields all six permutations, vertices of a regular hexagon in `a+b+c=3m`.

The equilibrium squared distance `E(x)=Σ(x_i-m)^2` decreases from `2` to `0` by the single unit transfer.
This energy is exact for this one-step move, NOT a theorem that an unspecified water-flow dynamics always relaxes.

## Twin-prime link

For every pair `(p,p+2)`, append its midpoint: `(p,p+1,p+2)`. It balances to `(p+1,p+1,p+1)` by one unit from `p+2` to `p`.
When `p,p+2` are both primes greater than `(3,5)`, `p+1=6k`; all three entries at equilibrium are multiples of 6, and their sum is `18k`, digital root `9`.
The exceptional pair `(3,5)` balances to `(4,4,4)` whose sum is 12 and digital root 3.
The same folding algebra works for non-prime pairs, so it cannot prove primality or infinite twin primes.

For row 81:
`(2969,2970,2971) -> (2970,2970,2970)`; sum `8910` on both sides and digit-root `9`. This is **three-number** folding and differs from the endpoint-only addition `2969+2971=5940`, digit-root `9` by a coincidence of residue in this row; in general the endpoint-only sum `2m` has root `3,6,9` while triple sum `3m` has root `9` for ordinary twin prime centers `m=6k`.

## Operator ambiguity resolved

`C(a,b,c)=(c,a,b)` (positional permutation) is NOT the same as digit advancement `R(a,b,c)=(1+a%9,1+b%9,1+c%9)` defined on digits 1..9.
`C(1,2,3)=(3,1,2)` while `R(1,2,3)=(2,3,4)`.
Value advancement and balancing may commute when no digit crosses 9, but not in general when wrap occurs (e.g. `789 -> 891`).

## Status

- EXACT: cyclic orbit, hexagonal permutation structure, single-unit transfers, zero vector sum, orbit centroid projection, geometry, energy decrement.
- FINITE_VERIFIED: original 99 user-provided twin-prime pairs and 1,188 new typed edges.
- NOT ESTABLISHED: physical water pressure mechanism, general primality criterion, twin-prime infinitude.
