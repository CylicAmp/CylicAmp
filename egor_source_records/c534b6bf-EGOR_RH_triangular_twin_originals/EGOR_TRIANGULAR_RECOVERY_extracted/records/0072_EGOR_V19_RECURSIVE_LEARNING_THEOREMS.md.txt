# Recursive Mathematical Learning — Exact Operators and Proof Status

## 1. Triangular generator: a general minimal-period theorem

Let `G(n)=3(n(n+1)/2+1)` and `m>=2`. Define `q=m/gcd(m,3)`.

For any positive integer shift `p`,

`G(n+p)-G(n) = 3p*n + 3p(p+1)/2`.

This polynomial in `n` vanishes modulo `m` for every integer `n` iff its slope `3p` and its intercept `3p(p+1)/2` are divisible by `m`.

First, the slope condition requires `q | p`. If `q` is odd, `p=q` makes `p+1` even and the intercept divisible by `m`, so the minimal period is `q`. If `q` is even, `p=q` makes `3q/m=3/gcd(m,3)`, which is odd, and `p+1` is odd; the intercept is not divisible by `m`. The next possible multiple `p=2q` satisfies both conditions. No shorter positive period is possible.

Therefore:

`PERIOD(m) = q (q odd); 2q (q even)`.

This theorem was tested separately for every `m=2..250` using brute-force periodic-prefix detection and closed-form coefficient checks. The algebra, not the finite tests, proves the infinite-index statement.

## 2. Fibonacci cubic correction: exact finite-state certification

For `n>=1`, define `C(n)=3F_(n-1)*F_n*F_(n+1)` modulo `m`. State `S_n=(F_n,F_(n+1)) mod m` deterministically evolves by `(a,b)->(b,a+b mod m)`. Beginning with `(0,1)`, the sequence returns to `(0,1)` after `L` steps (the Pisano period). Since the update is invertible modulo `m`, its states form a full cycle of length `L`.

A claimed period `p` for `C(n)` is proved by checking `C(n+p)==C(n)` for all `n=1..L`, and comparing each smaller positive shift against at least one of those states. Future states revisit those same `L` phases. The implementation uses **iterative recurrence** for training and **fast doubling** for independent certification and holdouts.

Periodicity of a modular arithmetic sequence is not itself a discovery about an infinite dynamical system; it follows from finite-state determinism. Igor infers the smallest correction period for the sampled modulus.

## 3. Cyclic block rotations in arbitrary base

Let a block be an integer in `[0,B-1]`, with `B=b^w` for radix `b` and block width `w`. Denote concatenated triples by `(a|b|c) = a B^2+b B+c`.

`(a|b|c)+(b|c|a)+(c|a|b) = (B^2+B+1)(a+b+c)`.

The average is integral for every block triple if and only if `B^2+B+1` is divisible by three. Evaluating modulo three, this occurs **exactly when `B ≡ 1 (mod 3)`**, not simply when `b ≡ 1 (mod 3)`.

For example, `b=5,w=2` gives `B=25≡1 (mod 3)` and integral means, although `b=5≡2 (mod 3)`. This counterexample prevented an incorrect generalization in the regression tests.

## 4. Balancing and complements

For source triple `x` and nearest-balanced target `t` with the same sum, any single-unit transfer changes at most one unit of the positive excess `sum(max(x_i-t_i,0))`. That quantity is a lower bound on the number of unit transfers needed to reach `t`, and it is attainable by transferring surplus units directly to deficit slots. Minimizing over all nearest-balanced targets gives the independent reference minimum.

For a digit range `0..b-1`, the complement `x_i -> (b-1)-x_i` maps target sets bijectively and preserves the L1 distance, hence the **minimum** number of transfers. Igor verified the specific max-to-min greedy algorithm exhaustively for the selected radix and on a disjoint next-radix holdout; this does not by itself establish greedy optimality for arbitrarily many slots.

## 5. Langton's Ant

The trained parity-mask shape has 34 sites. Actual tests of the next cycles use independent ant simulation. A repeating mask translated by `(-2,+2)` yields conditional exact formulas, including `|B_n △ B_0|=12n+20` for `n>=2`. The *geometry* provides a rigorous conditional theorem; a finite ant simulation is not a proof that the same mask repeats forever.

## 6. Explicit falsification

The candidate five-step period `G(n+5) ≡ G(n) (mod 28)` fails at `n=1`:

`G(1)=6`, `G(6)=66`, `6 mod28=6`, `66 mod28=10`.

The protocol records the witness, grades the claim `REJECTED`, and keeps it out of the approved mathematical ledger. Failed hypothesis tests can still improve Igor's next research choices.

## Evidence categories

- `PROVED`: certificate of an algebraic identity or fully enumerated finite-state orbit that implies the claimed universally quantified periodicity.
- `FINITE_VERIFIED`: the tested range passed an independent oracle, but a universal statement is not claimed.
- `REJECTED`: counterexample to the stated hypothesis.
- `EXECUTION_FAILURE`: tool/code failure, not mathematical evidence.
- `UNDEFINED`: insufficient input or exhausted search space.

`NEW_TO_INTERNAL_LEDGER_ONLY` is *not* a claim of original research priority.
