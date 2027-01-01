# Igor v0.18: finite-support update-mask theorem (Langton's Ant)

## Status

- **Unconditional theorem about specified finite sets and translates**: rigorously checkable by finite coordinate enumeration and elementary set algebra.
- **Finite verification of ant dynamics**: 5,000,000 steps and 47,981 complete highway cycles; two independent simulations agree on the *full* terminal black-cell set.
- **Unproved**: that Langton's Ant continues following the same translated update mask forever, from every initial state, or even this one initial state.

## Precise definitions

Start with a white plane; ant at (0,0), facing north. On white turn right; on black turn left; flip the current cell, then move one unit. Let `B0` be the set of black cells immediately before step `s=9,976`. Let `P=104`, drift `D=(-2,+2)` and `M` the 34 lattice cells toggled an odd number of times during steps `s..s+P-1`.

If the future parity masks are *assumed* to be `M+jD` for j=0,1,..., define

`X_n = (M) Δ (M+D) Δ ... Δ (M+(n-1)D)` and `B_n = B0 Δ X_n`, where `Δ` is symmetric difference.

## Computable, exact finite facts

- `|B0|=716`, `|M|=34`.
- `|M ∩ (M+D)|=12`.
- `|M ∩ (M+2D)|=3`.
- `|M ∩ (M+D) ∩ (M+2D)|=2`.
- `M ∩ (M+jD)=∅` whenever `|j|>=3`. Proof: x-width of `M` equals 5; shifting by three copies of `D` changes x by 6, so x-spans are disjoint. No empirical threshold is used here.
- `|B0∩M|=12`, `|B0∩(M+D)|=3`, `|B0∩M∩(M+D)|=2`.
- **For all integers `j>=2`**, `B0∩(M+jD)=∅`. This is checked *exhaustively for all possible j*, not merely j below some threshold: every possible intersection requires `b-m=jD` for a pair `(b,m)` in finite `B0×M`. Enumerating all 716×34 pairs finds only `j=0,1`, with respectively 12 and 3 matches.

## Closed formulas derived from those finite facts

The first cumulative parity mask contains `34` cells. The second contains `2×34-2×12=44` cells. For every addition of a subsequent translated mask, only the previous two masks can intersect it; the parity of their overlap is

`12+3-2×2=11`.

Therefore adding each later mask changes the cumulative symmetric-difference cardinality by `34−2×11=12`.

**Theorem under the mask-recurrence assumption**:

`|X_n|=12n+20` for all integers `n>=2`.

The number of formerly black onset cells that are now white is exactly

`|B0∩X_n|=12+3−2×2=11` for `n>=2`, since later masks are disjoint from `B0`.

Thus

`|B_n|=|B0|+|X_n|−2|B0∩X_n| =716+(12n+20)-22 = 714+12n`

for `n>=2`. The same expression holds for `n=1` because `716+34−2×12=726=714+12`.

For `n=0`, `|B0|=716` (so do not apply `714+12n` at zero).

`|B_n\B0|=12n+9` for all `n>=2`.

This theorem does not assume a separately specified +12 black gain: it derives it from mask recurrence and the initial finite geometry.

## Direct simulation verification

| Exact step | Complete cycles after 9,976 | Partial moves | Full-grid black count | Expected boundary black count |
|---:|---:|---:|---:|---:|
| 200,000 | 1,827 | 16 | 22,640 | 22,638 |
| 1,000,000 | 9,519 | 48 | 114,952 | 114,942 |
| 5,000,000 | 47,981 | 0 | 576,486 | 576,486 |

The final 16 moves at 200,000 add +2 black cells and the last 48 moves at 1,000,000 add +10, each calculated from the simulator—not from an assumption about complete cycles. At 5,000,000 there are no remaining partial moves.

Independent simulator uses complex coordinates and complex 90-degree rotations; the main implementation uses integer pairs and four directional indices. **Complete terminal black sets**, not just counts, are identical.

## Error in an earlier print expression

`len(B0)+(10 if k==1 else 12)+12*(k-1)-(10 if k==1 else 12)` cancels the first-cycle correction and reduces to `716+12(k-1)`. This is wrong at k=1 (716 instead of 726). The corrected full-boundary formula is `714+12*k` for every integer k>=1, with separate `716` for k=0.

## Run

```sh
python3 igor_langton_mask_v18.py --steps 5000000 --out igor_langton_mask_v18_5m_audit.json --csv igor_langton_mask_v18_5m_boundaries.csv
python3 -m unittest discover -q
```
