# Egor v0.12 — Langton's Ant highway modular audit

**Model:** Start with the entire infinite square lattice white, position (0,0), heading north. On a white square, turn right; on a black square, turn left. Flip that square and move forward one lattice edge. Coordinate frame x increases east and y increases south. The heading is recorded in the destination entry of the trail. See `egor_langton_200k.py` (prior two-engine audit) and `egor_langton_modular_v12.py` (independent new accounting).

## Evidence status

- **VERIFIED_FINITE:** All reported dynamics and state comparisons over 200,000 simulated moves. Two original representations (integer coordinate set and complex-coordinate dictionary) previously agreed; new modular accounting separately reproduced the reported 200,000-step endpoints and counts.
- **THEOREM CONDITIONAL ON THE RECORDED MOVEMENT DISPLACEMENT:** All simple congruences and invariant calculations below.
- **NOT PROVED:** Eventual highway permanence for all future times, or all finite initial tapes.
- **REJECTED:** Rigid translation of the entire tape (796-cell symmetric difference at onset). The four 26-step blocks are not four identical movement subperiods.

## Exact interval and indexing

Let `s=9976`, `P=104`, and `t_k=s+104k`. Movement first differences have a period-104 suffix beginning at move index 9976; the heading on arrival corresponds to move k and starts at trail index 9977. This one-index offset is exact from the update order. Through step 200,000 there are `(200000-9976)//104=1827` whole periods plus 16 remainder moves. The first cycle increases black cells by 10; the next 1,826 cycles each increase black cells by 12; the remainder increases black cells by 2. Thus `716+10+1826*12+2=22640`.

## Displacement and modular theorem

At step 9976 the ant is `(-14,-10)`. The measured cycle shift is `(-2,+2)`, so at every observed aligned boundary:

```
(x_k,y_k)=(-14-2k,-10+2k)
t_k=9976+104k
x_k+y_k=-24
x_k-y_k=-4-4k
t_k mod 9 = (4+5k) mod 9
(x_k-y_k) mod 9 = (5+5k) mod 9
(x_k-y_k-t_k) mod 9 = 1
```

Movement period 104 has digital root 5. The Manhattan displacement norm is 4, squared Euclidean displacement 8. Since `(-2)+(+2)=0`, the coordinate **sum** is invariant; the coordinate **difference** changes by `-4 ≡ 5 mod 9`. The period marker and coordinate difference each advance by 5 modulo 9, with a constant phase difference 1. At k=6 the step marker's root is 7. This 9-phase progression follows algebraically from `gcd(104,9)=1`; it does not imply nine physically distinct highway types.

The identity `5^2 ≡7 (mod9)` holds but 5 and 7 are **not** inverses: `5*7 ≡ 8`. The inverses are `5^{-1} ≡2` and `7^{-1} ≡4 (mod9)`.

Zero convention: `dr(0)=0`; for residue-class labels only, the class `0 mod9` can be displayed as `9`. Never equate these conventions without stating which is used. Negative coordinates are reduced modulo 9 by standard nonnegative residues rather than applying digit sums to signed text.

## 26-step partitions (NOT subperiods)

Four consecutive 26-move blocks within the first aligned 104-move block have vectors `(-3,+1)`, `(+1,+3)`, `(+1,+1)`, `(-1,-3)`. They sum to `(-2,+2)`. Because the blocks do not have identical displacement vectors, length 26 cannot be the full movement period; this was additionally confirmed by checking the proper divisors of 104 against the movement block. `dr(4*26)=dr(104)=5` is a valid arithmetic identity, not evidence of dynamical quadrants.

## Gross flips vs net distinct-cell changes

A 104-move interval has 104 flip **events**, but only **41 distinct visited cells**. Per-cycle visit multiplicities:

```
visits per cell:       1   2   3   4   5
number of such cells: 14   1  18   6   2
```

Indeed `14+1+18+6+2=41` distinct cells and `14+2*1+3*18+4*6+5*2=104` flip events. Exactly `14+18+2=34` visited cells have odd multiplicity; the other 7 visited cells restore their original color.

First aligned cycle: 57 gross white-to-black **events**, 47 gross black-to-white **events** (net +10); of the 34 cells ending with changed color, 22 change white to black and 12 black to white.

Every observed subsequent steady cycle: 58 gross white-to-black events, 46 gross black-to-white events (net +12); among the 34 cells ending with changed color, 23 change white to black and 11 black to white. Their digital roots are respectively `5` and `2`, whose numerical sum is `7`. This is a modular arithmetic relation among **net changed-cell counts**, not an independent dynamical law.

## Full-tape translation falsifier

At the first period boundary, translate the black-cell set `B_9976` by `(-2,+2)` and compare to the actual black-cell set `B_10080`. Their symmetric difference has 796 cells, which falsifies rigid translation of the **whole global tape** at that boundary. Periodic ant movement does not imply a rigidly translating global historical tape.

## Reproduce

```bash
python3 egor_langton_modular_v12.py --steps 200000 --output egor_langton_modular_v12_audit.json
python3 -m unittest test_egor_langton_modular_v12 -v
```
