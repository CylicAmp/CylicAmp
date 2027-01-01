# Egor v0.7 — Paired Triad Folding and Nine-Root Closure

## User-specified operations

A three-digit string `abc` represents three nonnegative digit slots, not merely the integer `100a+10b+c`.

- **Head fold:** `(a,b,c) → (a+b,c)`. If both output slots are decimal digits, display as `10(a+b)+c`.
- **Tail fold:** `(a,b,c) → (a,b+c)`. If both output slots are decimal digits, display as `10a+(b+c)`.
- **Mix:** add displayed decimal fold values, then take the digital root.
- **Six-to-three adjacent fold:** concatenate two triples `(a,b,c,d,e,f)`, sum neighboring pairs `(a+b,c+d,e+f)`, then if needed transfer units to reach a nearest three-slot integer balance.

These operations are mathematically different: head/tail folding preserves **slot sum**, display as a positional integer preserves only the residue modulo 9, and mixing adds displayed integer values. Each step is separately labeled in audit graph.

## Exact calculations

- `122 → (1,2+2)=(1,4)`, displayed `14`.
- `112 → (1+1,2)=(2,2)`, displayed `22`.
- `211 → (2,1+1)=(2,2)`, displayed `22`.
- Both pairings mix to `14+22=36`, digit sum `3+6=9`.
- The source digit sums are `(1+2+2)+(1+1+2)=5+4=9` and `(1+2+2)+(2+1+1)=5+4=9`.

**Six-slot alternative:**

- `(1,2,2,1,1,2) → (1+2,2+1,1+2)=(3,3,3)` immediately.
- `(1,2,2,2,1,1) → (1+2,2+2,1+1)=(3,4,2) → (3,3,3)` via one internal transfer from slot 2 to slot 3.

## General theorem

For the numerical three-digit integer `N=100a+10b+c`, define:

`H(N)=10(a+b)+c` and `T(N)=10a+(b+c)`.

Then

`N-H(N)=90a` and `N-T(N)=90a+9b`, both divisible by 9.

Hence for **any** three-digit inputs `X,Y`, independently chosen `F,G ∈ {H,T}`:

`DR(F(X)+G(Y))=DR(X+Y)=DR(sum of all six input digits)`.

This proves orientation-independent digital root **for all input pairs**, not just the specific 122/112 example. It does NOT prove the output integer is unchanged by folding.

### Full three-state positional orbits

`122 → 212 → 221 → 122` and `112 → 211 → 121 → 112`.

Three choices of first orientation × three choices of second × two fold directions each = **36** cases.

All have total slot sum `5+4=9`. The mixed integers are exactly `{27,36,45,54,63,72}` with multiplicities `{2,6,10,10,6,2}`; every one has digital root 9. Applying six-to-three adjacent folding yields 16 immediately balanced `333` cases and 20 cases requiring one transfer.

### Bounds and interpretation

A merged slot such as `9+9=18` is an **integer slot**, not a single decimal digit. The software retains `(9,18)` and does not pretend the result is a two-digit number. The decimal weighted value `10*9+18=108` remains congruent to the original `999` modulo 9, but `108` is not a two-character rendering of `(9,18)`.

Digital-root equivalence, equalization, and primality are three separate properties. This analysis is a theorem in elementary integer arithmetic, not a prime-generator or a physical fluid-dynamics theory.

## Reproduction

```bash
python3 egor_fold_mixing.py pair --left 122 --right 112 --left-side tail --right-side head
python3 egor_fold_mixing.py pair --left 122 --right 211 --left-side tail --right-side tail
python3 egor_fold_mixing.py audit
python3 egor_fold_mixing.py verify
python3 egor_v07.py run
python3 egor_v07.py verify
python3 -m unittest discover -p 'test_*.py' -q
```

The exhaustive audit evaluates all 900×900 pairs of standard three-digit inputs (100..999) and all four independent fold orientation choices: **3,240,000** cases.
