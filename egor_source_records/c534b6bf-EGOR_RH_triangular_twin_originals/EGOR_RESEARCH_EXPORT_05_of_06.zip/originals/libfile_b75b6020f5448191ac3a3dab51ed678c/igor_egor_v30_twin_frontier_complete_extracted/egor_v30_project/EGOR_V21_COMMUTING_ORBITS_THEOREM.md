# Egor / Igor v0.21 — Commuting digit-value and position rotations

## Scope and provenance

The supplied examples distinguish two operators:
- position rotation `123 -> 312 -> 231 -> 123` (right), equivalent to the inverse direction of the implemented `P:123 -> 231 -> 312 -> 123`;
- uniform digit-value rotation `123 -> 234 -> 345 -> ... -> 912 -> 123`, with **9 -> 1**, no zero.

No interpretation is imposed on the supplied symbolic inscriptions `000=456`, `0=7`, or `RO|LO / LE|RO`: they are not equalities under the defined decimal or digit-rotation operators. Separately, `1+dr(23)+1=7` and `2+13=15 -> digit sum 6` hold with explicit distinctions between ordinary addition and digital root.

## The action

Let `A = {1,...,9} ~= Z/9Z` with the symbol 9 representing residue 0. For a word `a=(a_0,...,a_{L-1}) in A^L`, define:

```
R(a) = (a_0+1, ..., a_{L-1}+1)  in Z/9Z,
P(a) = (a_1,...,a_{L-1}, a_0).
```

Then `R^9=P^L=id` and `RP=PR`. The acting group is `C_9 x C_L`, of size `9L`; stabilizers can make state orbits shorter than `9L`.

## Theorem 1: complete orbit count for any word length

The number `N_L` of distinct orbits is

```
N_L = (1/(9 L)) * sum_{q | L} phi(q) gcd(9,q) 9^(L/q).
```

**Proof (Burnside):** A group element `R^k P^j` has `g=gcd(L,j)` positional cycles, each of length `q=L/g`. A fixed word exists exactly when `q k == 0 (mod 9)`. If the condition holds, each positional cycle admits nine independent assignments and therefore `9^g` fixed words; otherwise zero. For fixed `q`, exactly `phi(q)` values of `j` have positional-cycle length `q`, and exactly `gcd(9,q)` values of `k` satisfy the consistency condition. Sum the fixed-point counts and divide by the group order `9L`. QED.

Calculated class counts:

| L | Distinct orbits |
|---|----------------:|
| 1 | 1 |
| 2 | 5 |
| 3 | 29 |
| 4 | 185 |
| 5 | 1,313 |
| 6 | 9,865 |
| 7 | 75,921 |
| 8 | 597,965 |
| 9 | 4,783,029 |

Lengths 1–5 are also checked by direct exhaustive enumeration and an independent fixed-point loop; lengths 6–9 by the two algebraically equivalent finite computations.

## Theorem 2: classification of the 729 three-digit words

There are `9^3=729` words over digits 1–9. Their orbits have sizes 9 or 27 only.

| Distinct digits in a word | Orbit size | Number of orbits | Number of words |
|---|---:|---:|---:|
| 1 (aaa) | 9 | 1 | 9 |
| 2 (aab) | 27 | 8 | 216 |
| 3 (special 147-like) | 9 | 2 | 18 |
| 3 (remaining) | 27 | 18 | 486 |
| Total | — | 29 | 729 |

The 9-state exceptional distinct-digit configurations are exactly `(a,R^3(a),R^6(a))` and `(a,R^6(a),R^3(a))`, including all digit-value rotations. They form the two disjoint `147` and `174` families. The 9 equal-digit words form the third size-9 orbit.

Reason: a nontrivial stabilizer must satisfy `P^j R^k(a)=a`. Either `P` alone fixes an all-equal word or, for `j=1,2`, the 3-cycle demands `3k=0 (mod 9)` with `k=3` or `6`, imposing the stated three-step progressions. All other words have trivial stabilizer and 27 states.

## Theorem 3: mean 555 in every combined 3-digit orbit

For a fixed word, each of the three positions takes every digit 1–9 over the nine `R` rotations, so its average digit equals `(1+...+9)/9=5`. Therefore the mean decimal word is `555`. A combined `P,R` orbit is a disjoint union of `R` orbits, so **every distinct combined orbit has arithmetic mean exactly 555**, even the exceptional nine-state orbits. More generally, for L digits the mean is the L-digit repdigit `55...5`.

For the concrete input 123:

```
P orbit: 123, 231, 312 -> sum 666, mean 222
R orbit: 123,234,345,456,567,678,789,891,912
         sum 4995, mean 555
P/R orbit: 27 distinct words -> sum 14985, mean 555
```

Position rotation and digit-value rotation preserve *different* things: `P` preserves digit sum and numeric mean `37(a+b+c)` for three digits; `R` generally changes the digit sum, but averages all digits to 5 over its nine-step orbit.

## Theorem 4: allowing all three-slot permutations gives 19 classes

Add coordinate reflection `F(a,b,c)=(c,b,a)` to the preceding group. Three-position rotations and reflection generate `S_3`, so the full group is `C_9 x S_3`, of order 54. Burnside's lemma gives:

```
identity:                  729 fixed words
3 transpositions:        3*81 fixed words
2 3-cycles, 3 allowed k: 2*3*9 fixed words
                              ------
                        total 1026
1026 / 54 = 19 distinct classes
```

Exhaustive verification gives 1 orbit of size 9, 1 of size 18, 8 of size 27, and 9 of size 54. Every orbit again has arithmetic mean `555`. Under reflection the 29 rotation-only orbits merge into 19 classes. No genuine new theorem of the wider mathematical literature is claimed.

## Distinct interpretation of user's grouped examples

```
1 + (2+3) + 1 = 7         # an extra external +1 relative to original 123
23 + 23 + 23 + 111 = 180 # additive interpretation
concat(23,23,23,111)=232323111 # decimal concatenation interpretation
DR(180)=DR(232323111)=9
2 + 13 = 15 -> digit sum 1+5=6
```

For any decimal concatenation, `10^k == 1 (mod 9)` implies that decimal concatenation and the sum of its component integers have the same residue modulo 9. The two arithmetic objects have equal digital roots, **not** equal integer values.

The pattern `000=456` and the rule `0=7` are **UNDEFINED** until an explicit symbolic operator is given. Digit-value rotations defined here never introduce 0.

## Status

- `PROVED`: Group action and commutation, Burnside class count, exceptional 3-digit orbit classification, orbit mean, 19-class reflection extension, digital-root concatenation theorem.
- `EXHAUSTIVE VERIFIED`: All 729 3-digit words and all 9^L words for L=1..5, with three independent counting routes (enumeration, direct fixed-point sum, divisor formula).
- `REJECTED`: All distinct triples have 27 states (`147` counterexample); every orbit has 27 states (`111` counterexample); every R step adds 111 (`789 -> 891` counterexample); R preserves digit sum (`123 -> 234` counterexample).
- `UNDEFINED`: Zero mappings and RO/LO spatial interpretation.
