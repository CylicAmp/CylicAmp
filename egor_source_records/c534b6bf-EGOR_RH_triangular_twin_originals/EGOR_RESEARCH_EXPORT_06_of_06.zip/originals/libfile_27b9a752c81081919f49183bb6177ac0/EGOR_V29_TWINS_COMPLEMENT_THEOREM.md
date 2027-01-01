# EGOR v0.29: Decimal twin complements, run-length 246, and the 18-step completion

**Novelty discipline.** These are exact elementary number-theoretic consequences and new combinations within Egor's research ledger. No claim of originality in mathematical literature is made. Results about prime gaps must not be inferred from decimal residues or factor coincidences.

## Operators

Let `dr(n)=1+((n-1) mod 9)` for positive `n` (and `dr(0)=0`). Let

`N_k = int('2'*k + '4'*k + '6'*k)` for `k>=1`.

Because `R_k=(10^k-1)/9` is a repunit,

`N_k = 2 R_k(10^(2k)+2*10^k+3)`.

The digit sum is exactly `12k`; `dr(N_k)` cycles `3,6,9` with `k mod 3`. This is not the same as `246+246`: decimal run-length replication and numerical addition are distinct operators.

## The decimal complement theorem

`1001=10^3+1=7*11*13`. If `q>1` divides 1001 and `0<a<q`, the base-ten decimal of `a/q` has two consecutive three-digit blocks `A|B` satisfying `A+B=999` (leading zeroes are preserved).

**Proof.** Modulo q, `10^3*a == -a`. The long-division remainder after the first three digits is `q-a`. Since gcd(q,10)=1, `1000a/q` is not an integer and `A=floor(1000a/q)`. The next block is `B=floor(1000(q-a)/q)=999-A`. Thus `A+B=999`. The process returns to remainder `a` after the second block, so the fraction repeats these two blocks. Period may divide 6, as with 2/11.

For the twin-prime denominators:

- `2/11 = 0.(181|818)`, `181+818=999`.
- `4/13 = 0.(307|692)`, `307+692=999`.
- `6/15 = 0.400000...`, with `400+000=400 !=999`: a falsifying control for the overbroad claim.

All 1,336 numerators 1..q-1 over all seven nontrivial divisors `q in [7,11,13,77,91,143,1001]` were tested by integer division (without floating point); no failures.

## Divisibility of repeated 246 digits

Set `F_k=10^(2k)+2*10^k+3`. For q=7,11,13,37, evaluate `F_k` on the orbit of powers `10^k mod q`. Every value is nonzero; thus for those primes, `q | N_k` exactly when `q | R_k`, equivalent to `10^k == 1 (mod q)`.

Orders of 10:

| q | ord_q(10) | q divides N_k exactly when |
|---|---:|---|
| 7 | 6 | `6|k` |
| 11 | 2 | `2|k` |
| 13 | 6 | `6|k` |
| 37 | 3 | `3|k` |

The nonzero values of `F_k mod q` over complete cycles are:

- q=7: `[4,4,2,6,3,6]`
- q=11: `[2,6]`
- q=13: `[6,11,2,5,1,6]`
- q=37: `[12,28,6]`

To establish the 3-adic portion, note `F_k == 6 mod 9`, so `v_3(F_k)=1`. Lifting the exponent gives `v_3(R_k)=v_3(k)`, hence

`v_3(N_k)=1+v_3(k)`.

It follows that `9|N_k` iff `3|k`, and `27|N_k` iff `9|k`. As `999=27*37` and `1001=7*11*13`, with coprime factors:

`999|N_k` iff `9|k`.

`1001|N_k` iff `6|k`.

Therefore:

`999999|N_k` iff `lcm(9,6)=18` divides k.

Also `333333=9*37*1001` divides `N_k` iff `6|k`. At k=6:

`N_6 = 222222444444666666 = 333333*666668000002`.

These are algebraic theorems for every positive repetition count. They were also checked with 1,200 modular predicates for k=1..120, plus exact integer comparison for k=1..30 and a separate unit-test grid through k=199.

## Prime-index check and arithmetic boundaries

The index in the submitted notes is exactly

`12,612,600 = 1400*9*1001`, so it contains the twin factors 11,13 and nine. A separate sieve with one bit per odd candidate (14,375,001 sieve bytes) independently computed

`p_12612600 = 229424353`, `sum(p_i,i=1..12612600) = 1404474271876429`.

The two values are each `7 mod 9`; the prefix sum stopping at `n-1` is `0 mod 9`. The index factorization does **not** logically force either prime residue.

A few shorthand entries in the input require explicit operators:

- `246+246=492` (integer addition), then `492 -> 4+9+2=15 -> 6` (digit-root reduction). `49+2=51 -> 6` is another valid reduction path because `492 - 51=441=9*49`.
- `224466` has digit sum 24 and root 6, **not** a digit sum of 13.
- `246` has digit sum 12 and root 3, **not** a digit sum of 20.
- `4+8+8=20` and `8+4+4=16`, neither is the digit sum of 246.
- `123+654+789=1566`, root 9. Reversal `456->654` adds 198, a multiple of 9.

The established Polymath8b `H_1<=246` theorem concerns infinitely often *bounded prime gaps*, not an assertion that a gap of exactly 246 occurs infinitely often. The 2026 Stadlmann preprint proposes a smaller upper bound, `H_1<=240`. Neither is implied by these modular patterns. Literature origins: https://arxiv.org/abs/1409.8361 and https://arxiv.org/abs/2608.31126.
