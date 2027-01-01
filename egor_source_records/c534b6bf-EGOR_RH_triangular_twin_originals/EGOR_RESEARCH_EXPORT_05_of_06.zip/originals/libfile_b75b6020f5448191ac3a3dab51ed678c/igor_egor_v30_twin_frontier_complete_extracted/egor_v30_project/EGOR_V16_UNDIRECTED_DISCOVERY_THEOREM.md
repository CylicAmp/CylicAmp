# Igor / Egor v0.16 — Undirected Finite Mathematical Exploration

## Evidence classes
- **VERIFIED_FINITE:** checked against the 200,000-step Langton simulation with 1,827 complete 104-step cycles and an independently implemented complex-coordinate oracle at selected milestones.
- **CONDITIONAL_THEOREM:** an algebraic implication about translated parity masks. Does not prove indefinite ant highway formation.
- **RECONFIRMED:** mathematical identities already present in earlier Egor modules.
- **REJECTED:** hypothesis contradicted by an explicit witness.

## Emergent spatial result: translated update supports, not translated total grids

Let B_0 be the set of black cells at the established movement-period onset t_0=9976. Let B_n be the set of black cells after n complete subsequent 104-step cycles. Define D=(-2,+2). For one cycle, define M to be the set of 34 *relative* cells visited an odd number of times. A cell visited an even number of times returns to its initial color; only M affects the final coloring of that cycle.

The simulation confirms, for cycles n=1..1827 inclusive, that the parity update masks are precisely M+(n-1)D, even though the whole black-cell grid is *not* a rigid translation. There are 41 different cell positions visited per cycle, of which 34 have odd visit multiplicity.

The automatically measured support-overlap numbers are:

```
|M|                         = 34
|M ∩ (M+D)|                 = 12
|M ∩ (M+2D)|                =  3
|M ∩ (M+D) ∩ (M+2D)|       =  2
|M ∩ (M+kD)|                =  0 for |k| >= 3
```

The last equality follows *for the extracted finite pattern* because all x-coordinates of M lie between -5 and 0, while a 3-cycle shift in x is 6 units. Therefore no cells can coincide at relative shifts >=3. The intersections are verified by exact set operations on the recorded 34-point mask.

Let X_n=M △ (M+D) △ ... △ (M+(n-1)D), where △ denotes set symmetric difference, equivalently addition of indicator functions in F_2. Then |X_1|=34. The second mask shares 12 cells with the first, so |X_2|=34+34-2(12)=44. Every subsequent mask intersects the accumulated preceding XOR in exactly

```
12 + 3 - 2*2 = 11 cells,
```

because only the previous two translated supports can overlap and their triple intersection has size two. Each additional mask therefore changes the XOR cardinality by 34-2*11=12. Consequently, for every n>=2 *for which the identical translated mask hypothesis continues to hold*,

```
|B_n △ B_0| = |X_n| = 12*n+20.
```

This equality was directly verified for every n=2..1827, including 1,815 cycles held out from the first twelve used to identify the affine rule.

### The 11-cell original-black residue

At the onset |B_0|=716. For the first period black gain is +10; for every later verified complete period it is +12, so

```
|B_n| = 714 + 12*n, n>=1.
```

Let U_n = |B_n \\ B_0| and L_n = |B_0 \\ B_n|. There are two independent identities:

```
U_n + L_n = |B_n △ B_0| = 12*n+20,
U_n - L_n = |B_n| - |B_0| = 12*n-2.
```

Solving yields:

```
U_n = 12*n+9,  L_n = 11 (n>=2).
```

The very first cycle is exceptional: U_1=22 and L_1=12. Thus the original black cells remaining white stabilize at exactly 11 from the *second* cycle onward, through the last observed complete cycle at step 199984. This is a **finite observation** plus a **conditional algebraic theorem**, not proof of infinite permanence.

The earlier rigid-total-grid translation claim remains false: |(B_0+D) △ B_1|=796.

## Independent three-slot result

Enumerating all 1,000 fixed-width triples `000..999`, the existing greedy maximum-to-minimum integer-unit-transfer routine used the same number of transfers as an independent mathematical oracle. For each triple x, the oracle checks every distinct closest-balanced target y with the same total S and evaluates

```
min_y sum_i max(x_i-y_i, 0) = min_y (1/2)*sum_i |x_i-y_i|.
```

Any one-unit transfer can decrease this L1 transportation cost by at most 1. Therefore it is a universal lower bound, achieved by the tested greedy paths. Exhaustive histograms for digits 0..9:

| Transfers | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Triples | 64 | 180 | 246 | 246 | 186 | 72 | 6 |

The counts are invariant under digit complementation `d→9-d`; all 1,000 paired tests pass. A fully general shortest-path theorem for arbitrary number of slots is not claimed here.

## Independent confirmations and failures

- Modulo-9 reversal-product root classes `{1,4,7,9}` and their distribution `10,10,10,15` across 45 unordered nonidentical decimal-digit pairs are **RECONFIRMED**, not novel results.
- Full-grid rigid translation by D is **REJECTED** (796 differing cells at the first aligned boundary).
- The conjecture that every triple admits exact equal integer slots is **REJECTED**: `001` has total 1.
- The assertion that 26 moves is a proper period of the 104-step movement pattern is **REJECTED** by a direct unequal-move witness.
- The first highway cycle reads 47 black cells, while all subsequent checked complete periods read 46; treating all period blocks as identical in their read-colors is **REJECTED**.

## Transparency

Igor is not self-aware, self-directed outside its programmed search space, or learning new model weights. The script chooses the exploration order from a documented seed and generates hypothesis candidates by testing fixed operator families, allowing future extensions. It reports explicit counterexamples and independently reproduced tests. The original Egor v0.15 module sources are byte-for-byte preserved.
