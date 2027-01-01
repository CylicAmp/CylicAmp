# Egor v0.14: 123 Permutation Equilibrium and Langton 48-Step Trace Audit

**Evidence taxonomy:** `PROVED_ARITHMETIC`, `VERIFIED_FINITE`, `REJECTED_BY_COUNTEREXAMPLE`, `UNDEFINED_MECHANISM`, `OUTSIDE_SCOPE`. No finite trajectory proves infinite highway permanence.

## 1. The complete six-permutation structure

For any fixed-width three-digit tuple `(a,b,c)` (including zeros in positions), define `abc := 100a+10b+c`. The positional cyclic orbit is

`abc -> bca -> cab -> abc`.

Adding these decimal values yields exactly:

`abc+bca+cab = 111(a+b+c) = 3*37*(a+b+c)`.

Therefore the arithmetic average of those **whole decimal integers** is `37(a+b+c)`.

For `(1,2,3)` there are two disjoint 3-element cycles:

- clockwise `123 -> 231 -> 312`, sum `666`, mean `222`;
- reflected `321 -> 213 -> 132`, sum `666`, mean `222`.

All 6 distinct permutations sum to `1332` and have mean `222`. More generally, summing **six permutations of distinct digits** gives `222(a+b+c)`, because each digit appears twice in each of three decimal places. Divide by 6 to obtain the same average `37(a+b+c)`.

For `(1,2,1)`, the three rotations are `121,211,112`; total `444`, mean `148`. Its digit values cannot be exactly balanced into three integer slots since their sum is 4, but the full three-number orbit has an integer mean of 148. Distinguish digit-level balancing from balancing the decimal-valued rotation orbit.

The partition `1 | 23`, the center arrangement `3 | 1 | 2`, and the partition `32 | 1` are valid descriptions of three **chosen arrangements**, but they are not all 6 possible permutations and their displayed triangle apex assignments must be consistent with the actual numbers.

## 2. Energy and digital-root conservation

The digit-level transfer `(1,2,3) -> (2,2,2)` conserves digit sum 6. The exact squared-deviation energy `E(x)=sum_i (x_i - mean(x))^2` decreases:

`E(1,2,3)=1+0+1=2`, `E(2,2,2)=0`. **Energy is not conserved.**

The positional integer changes `123 -> 222`, a `+99` shift, preserving only its remainder modulo 9. Both have digital root 6.

The related arithmetic checks are:

- `123+213+321+13 = 670`; its digital root is 4; its sum of constituent digit sums is 22, also root 4.
- `123+121+321 = 565`, root 7.
- `121 = 11**2 = 5*24 + 1`; valid square-congruence example, not a dynamics mechanism.
- `121+23 = 144 = 12**2 = 6*24`.
- `123,234,345,456` have digital roots `6,9,3,6`, whose ordinary sum is `24` (root 6).
- `4,8,12,16` have digital roots `4,8,3,7` and complementary digit-root pairs `(4,7),(8,3)` each sum to 11.
- `11,12,13` have roots `2,3,4`; their root sum is 9.

These are arithmetic relations, not evidence of a causal connection to Langton's Ant without a defined operator taking number triples to ant states.

## 3. Analysis of the supplied 48-step table

The supplied table specifies 48 cell colors and 48 positions. Independent summation gives 24 white-to-black flips and 24 black-to-white flips, for **net zero**, not +10. Its row 47 cumulative change is +1; the row 48 black-to-white flip must give 0.

Its **revisit colors alternate correctly**. Nevertheless the listed locations violate the asserted Langton turn rule: using x east-positive and y north-positive, the first seven listed moves force the initial heading south. At step 7 the ant is listed at `(1,1)` on white, and therefore must turn right to east and advance to `(2,1)` for step 8, not `(0,1)`. No initial heading can make the full supplied table kinematically consistent.

An actual finite standard ant run, starting from the all-white plane, north heading, has movement onset at step 9,976. At step 10,080 (first steady-cycle boundary after onset) its absolute position is `(-16,-8)` in the coordinate convention `x east, y south`, the cell under the ant is **white**, and the grid contains 726 black cells globally. Over steps 10,080 -> 10,128 it performs 29 white-to-black flips and 19 black-to-white flips, for +10, and the black count becomes 736. This matches the prior Egor v0.13 audit's steady 48-step prefix gain.

The user's statement that the "highway core contains 11 active black cells" requires a precise spatial definition of *core*; the globally counted black cells at step 10,080 are 726. The number 11 cannot replace the global black-cell count or repair the incorrect trace totals.

The previous whole-cycle displacement remains `(-2,+2)` in the x-east/y-south convention. A speculative `(-2,-2)` cannot be substituted to force a connection to a modular complement.

## 4. Algorithmic-washing section kept outside the mathematical inference chain

The text describing governance, platform decision-making, GDPR, the EU AI Act, and FTC is a separate set of legal and evidentiary claims requiring fact-specific legal and documentary support. It is not a measurement of this ant simulation or the source code. This audit therefore neither confirms wrongdoing nor treats legal commentary as a mathematical theorem. Distinguish who made a decision, what records exist, and what independent evidence supports the allegation.

## 5. Executable reproducibility

```bash
python3 egor_trace_permutation_v14.py --output egor_trace_permutation_v14_audit.json
python3 egor_v14.py
python3 -m unittest discover -q
```

The script generates two separate 48-row CSV files, `supplied_trace_48.csv` and `actual_steady_trace_48.csv`. `egor_trace_permutation_v14_audit.json` preserves both traces, movement rule violations, exact permutation arithmetic and proof-status labels.
