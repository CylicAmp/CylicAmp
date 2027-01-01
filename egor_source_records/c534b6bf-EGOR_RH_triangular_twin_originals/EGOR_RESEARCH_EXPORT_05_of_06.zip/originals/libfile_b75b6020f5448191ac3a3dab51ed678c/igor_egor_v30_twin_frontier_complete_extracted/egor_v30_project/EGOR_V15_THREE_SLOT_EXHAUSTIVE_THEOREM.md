# Egor v0.15 — Exhaustive Three-Slot Equilibrium, 999 Inputs

## Input / operators

Input is an ordered tuple `(a,b,c)` of three decimal digits. For the 999-input report, `001..999` are included as fixed-width strings; `000` is also checked in the 1,000-state property test but not counted in the 999-input report. There are 900 ordinary integers `100..999` and 729 triples with digits restricted to `1..9`; do not confuse these populations.

**Internal transfer** moves one unit from one slot to another without changing sum or number of slots. **Additive fold** merges a pair of adjacent slots; it conserves the sum but decreases slot count. **Decimal concatenation** is a third, distinct operation and is valid only when the merged entries are each individual decimal digits.

## Exact theorem

Let `S=a+b+c=3q+r`, with `r∈{0,1,2}`. Integer equality `(k,k,k)` without adding/removing units is possible **iff** `r=0`, where `k=S/3`. Otherwise the optimally equal integer multisets are:

- `r=1`: `(q,q,q+1)` (permutations),
- `r=2`: `(q,q+1,q+1)` (permutations).

The sum of squares deviation energy `E=sum_i (x_i-S/3)^2` has exact minimum `r(3-r)/3`, and `3E` is an integer. If `h-l>=2`, transferring one from a largest to a smallest slot changes energy by `ΔE=-2(h-l-1)<0`. Hence a greedy balancing procedure terminates at that global minimum. The end state has entries differing by at most one, including cases with nonzero remainder.

## Actual examples

- `123`: `(1,2,3) -> (2,2,2)` (one unit transfer), energy `2 -> 0`. Tail fold `(2,2,2) -> (2,4) -> 6`; the intermediate can also be written `24` because both entries are decimal digits.
- `735`: `(7,3,5) -> (6,4,5) -> (5,5,5)` (two transfers), energy `8 -> 2 -> 0`. Tail fold `(5,5,5) -> (5,10) -> 15`. `(5,10)` must not be written as the two-digit number `510`; the second slot is not one digit.
- `313` has digit sum 7 and `212` has digit sum 5, so neither is a sum-conserving successor of `123` (sum 6). Their sums are complementary about 6: `(7+5)/2=6`. `114` and `132` both have digit sum 6; `221` has sum 5.
- `22 | 22`: grouping `(2+2,2+2)=(4,4)`, then `4+4=8`; this is a valid four-slot-to-two-slot-to-one-slot fold. The notation `RO|LO` / `LE|RO` has no assigned positional map.
- `2+13=15`, digit sum `1+5=6`.
- Only 2 is even among `1,2,3`; both 2 and 4 are even among `1,2,3,4`.

## Exhaustive outcomes

For fixed width `001..999`:

| S mod 3 | Input count | Exact three-slot equality |
|---|---:|---|
| 0 | 333 | possible |
| 1 | 333 | impossible without external addition |
| 2 | 333 | impossible without external addition |

All 999 yield an optimal nearest-integer balancing state without addition. Of them, 63 are already balanced, and no input requires more than six one-unit transfers under the deterministic algorithm. All 1,000 tuples in `000..999` were additionally checked for conservation, strict energy decline at each actual transfer, and optimal final energy.

## Suggested exclusion strings

Nine source rows are retained exactly, including duplicated `515`. They define 24 unique decimal values, 13 of which have `S mod 3 = 0`. They are **not applied** as input exclusions. The reason for elimination is unspecified, and a mathematical property cannot be established from the display alone.

The R/L and O notation and the proposed skip-2-to-4 growth operator are kept as `UNDEFINED_MAPPING` and `UNDEFINED_OPERATOR` until explicit position/turn rules are supplied.

## Reproduction

```sh
python3 egor_three_slot_v15.py --input 735
python3 egor_three_slot_v15.py --output egor_three_slot_v15_audit.json --csv egor_three_slot_v15_999.csv
python3 egor_v15.py
python3 -m unittest discover -q
```
