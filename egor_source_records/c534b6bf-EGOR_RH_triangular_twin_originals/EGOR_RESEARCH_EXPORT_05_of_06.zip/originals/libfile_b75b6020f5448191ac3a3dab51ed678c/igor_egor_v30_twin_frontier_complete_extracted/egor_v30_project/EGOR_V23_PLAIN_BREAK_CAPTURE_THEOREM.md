# Igor / Egor v0.23 — Axioms 37–40: Flat rotations, level boundaries, and indexed capture

## Provenance and evidence status

**User-proposed rules:** `2111→1211→1121→1112`; digit sum five; break notation `1,111(2)`; inter-level rotation; pivot/reset `5` and `0/9/1`. These are proposals for Igor's mathematical software. No claims of publication priority.

**Disambiguation adopted for reproducibility:** the initial `1` in `1,111(2)` is a **level label** (metadata), the `111` is **three existing ones**, and the captured `(2)` is the **existing 2**, not an extra digit. Since unindexed notation loses the source position, the executable form is `1,111(2)@p` with zero-based position `p=0,1,2,3`.

If `1,111(2)` is instead read as **four numeric ones plus another numeric 2**, its mass is 6, not 5, and it is not a conservative encoding of `2111`. The interpretation is thus a typed modelling choice, not an arithmetic necessity.

## Axiom 37: flat rotation

`P(a_0,...,a_{L-1})=(a_1,...,a_{L-1},a_0)` is a permutation. Hence the ordinary digit mass `M(a)=sum(a_i)` and digital root `dr(M(a))` are invariant.

`2111→1112→1121→1211→2111` and the reverse-direction order `2111→1211→1121→1112→2111` are the same four-state orbit. `M=2+1+1+1=5`.

General one-marker family `(2,1,...,1)` of length `L` has **exactly L distinct flat rotations** (because the unique 2 occupies distinct positions), constant mass `L+1`, and root `dr(L+1)`. **No flat mathematical obstruction exists at 5.** For example, length 8 gives mass 9 and root 9; length 9 gives mass 10 and root 1. The edge `9→1` occurs in digital-root reduction, not an inherent carry/level transition.

## Axiom 38: break is a new definition

User-selected guard `length=4; one 2 and three 1s; mass=5` turns a word into a tagged hierarchy. This is a valid executable predicate but is **not implied by sum conservation**. Whether a broader class should trigger an identical break remains undefined.

## Axiom 39: capture semantics

`Capture(level=1,ones="111",digit=2,position=p)` is a lossless representation for these four strings:

- `1,111(2)@0` encodes `2111`.
- `1,111(2)@1` encodes `1211`.
- `1,111(2)@2` encodes `1121`.
- `1,111(2)@3` encodes `1112`.

Without `@p`, the four possible original words map to the same inscription; the operation is many-to-one and cannot be inverted.

## Axiom 40: inter-level rotations

Write a flat word as a concatenation of two nonempty contiguous blocks, `w=A|B`. Define inter-level rotation by `A|B -> B|A`. If `c=length(A)`, then

```
flatten(B|A) = rotate_left(w,c).
```

This follows directly from concatenation, so **swapping two levels produces no new flat sequences beyond ordinary cyclic shifts**. However, the cut remains a distinct piece of state. For `2111`:

```
2|111 -> 111|2 -> 1112
21|11 -> 11|21 -> 1121
211|1 -> 1|211 -> 1211
```

All three outcomes are distinct and cover the three other flat rotations. This demonstrates why rotation *after* the break is underdetermined without the cut position: the flat string alone does not specify which inter-level rotation occurs.

Among the four rotations of `2111`, each admits three strict two-block cuts, producing **12 distinct tagged states**. The `A|B↔B|A` involution has no fixed state in this one-2 family, so it makes **six 2-state orbits**. This is a finite-state combinatorial theorem, not an extrapolated experimental pattern.

## General hierarchy enumeration

A length-L word has L-1 gaps. Mark each gap as boundary/not boundary. Therefore the number of ordered, nonempty contiguous segmentations of one fixed word is

```
2^(L-1) = sum_{k=1..L} binomial(L-1,k-1).
```

For a unique-2 word, the L flat rotations are pairwise distinct, and retaining both the rotated flat word and the boundary mask yields exactly

```
H_L = L * 2^(L-1)
```

distinct tagged structures. Values for L=3..8: `12, 32, 80, 192, 448, 1024`. These are **annotated structures**, not newly created numeric words. This formulation clarifies why materializing all hierarchies as learning candidates incurs exponential cost.

## Exhaustive check

The v0.23 independent explorer checked the split/rotation identity for every word over digits 1–9 of length 2..5 and every nonempty cut:

```
(2-1)*9^2+(3-1)*9^3+(4-1)*9^4+(5-1)*9^5
= 81 + 1,458 + 19,683 + 236,196
= 257,418 tests.
```

All passed. This is testing; the concatenation proof above establishes the identity for arbitrary lengths.

## Open/undefined

- `0/9/1` reset and `carry 1` are not specified as operations on a typed hierarchy. A digital-root transition `9→1` when digit mass is incremented is an arithmetic observation, not an assigned tree-rewrite rule.
- No separate conservation law, proof, or experimental data establishes a *forced* transition to hierarchy at root five.
- No previously unknown result in mathematics is claimed. Permutation invariance, cyclic block rotations, and contiguous-cut counts are established combinatorial principles. What is new to the Egor codebase is the explicit typed encoding, exhaustive audit, and level-boundary search space.
