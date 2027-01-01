# Egor v0.13 — 77, triangular triads, and Langton's 104-step period

## Evidence grades
- **PROVED_ARITHMETIC:** Integer identities, divisibility, CRT, digital roots.
- **VERIFIED_FINITE:** Positions and black counts in ant simulation with an empty initial grid, under the stated move convention; checked to step 200,000 in an independent complex-coordinate implementation and compared with v0.12.
- **CONDITIONAL_EXTRAPOLATION:** Any prediction at step 10^18 assumes that the highway period and the 12-gain law remain permanent. Finite testing cannot establish this premise.
- **REJECTED:** Claims contradicted by exact arithmetic or a reproducible finite trajectory.

## Integer micro-components
77 = 72+5 = 3·24+5 = 3·24+12−7; 104=77+27=96+8.
Original components: 42+13+12=67. Decimal reversal: 24+31+21=76. The reversal sum is exactly 9 greater. To reach 77 from 67 requires an additional chosen +10; neither decomposition alone forces the 77 conclusion.
The string `2.5` has digit sum 7 when the decimal point is omitted, but decimal digit sums of rationals are representation-dependent: 2.50, for example, has the same value and also digit sum 7, whereas 5/2 has digits 5 and 2 and digit sum 7 for a different reason. Digit folding here is not an algebraic invariant of rational numbers.

## Triangular family — exact period 16 modulo 24
Define T_n=n(n+1)/2 and G_n=3(T_n+1). Then

24 | G_n <=> 8 | (T_n+1) <=> n(n+1) ≡ 14 (mod 16)
          <=> n ≡ 5 or 10 (mod 16).

This is a period-16 classification, not period 5. Examples: G_5=48 and G_10=168, but G_15=363 is not divisible by 24. G_21, G_26, G_37, G_42, ... are further hits.

T_n modulo 3 is 1 for n ≡1 (mod3) and 0 otherwise. Therefore G_n ≡6 (mod9) for n ≡1 (mod3), and 3 (mod9) otherwise; its digital root is **6 or 3, never 9**.

Especially, T_37=703, T_37+1=704, and G_37=2112=88·24. This connects exactly to earlier Egor's 704 and 2112 values; it does not give a primality criterion.

For all integers m coprime to 6, m²≡1 (mod24), including composites such as m=25. This is a necessary condition for primes >3, not sufficient.

## Actual ant movement milestones
The ant starts at (0,0) pointing north; white→right, black→left, flip then move; x increases east, y increases south. Relative offsets in the *first* observed 104-step highway block beginning at t=9976:

| Offset | Position relative to onset | Heading | Net black gain from onset |
|--:|---|---|--:|
| 72 | (-2,+8) | S | 10 |
| 77 | (-1,+6) | E | 13 |
| 96 | (-2,+4) | N | 12 |
| 104 | (-2,+2) | S | 10 |

The 8 contiguous 13-step partitions have displacements `(-3,0), (0,1), (-1,2), (2,1), (-1,2), (2,-1), (-1,2), (0,-5)`, respectively. They sum to (-2,+2) but are not congruent or eight repetitions of one smaller motion block. The fact 104=8×13 is an arithmetic factorization, not evidence of an eight-phase spatial symmetry.

The initial aligned cycle gains +10; ensuing full cycles gain +12 in the tested window. Thus 37 cycles starting *at onset* gain 10+36×12=442, whereas 37 complete cycles *after the first* gain 37×12=444.
This also equals the sum of Egor's 3-digit cyclic orbit: 121+112+211=444=111×4=37×12. The shared value is an exact cross-module arithmetic equality; it does not establish a dynamical or causal dependency.

## Modular markers
104 ≡0 (mod13), ≡30 (mod37). The absolute onset 9976 ≡5 (mod13) and ≡23 (mod37), not 22. Therefore absolute boundary marker t_k=9976+104k has residue 5 mod13 forever, and residue 23+30k mod37; as gcd(30,37)=1, 37 consecutive k generate each residue mod37 exactly once.

77≡12 (mod13) and ≡3 (mod37); 72≡7 (mod13) and ≡35 (mod37). Avoid describing finite residue cycles as irrational.

10^18≡1 (mod13), ≡1 (mod37), so ≡1 (mod481). On the other hand, 10^18 ≡40 (mod104), onset ≡96 (mod104), and (10^18−9976) mod104=48. Also (10^18−9976) mod13=9 and mod37=15.

## Project Euler 349 conditional evaluation
At onset step t0=9976, the simulated grid has 716 black cells.

N=10^18, (N−t0)=104q+48 where q=9,615,384,615,384,519.

The first period's change is +10; all subsequent **observed** full periods give +12; the first 48 steps of an observed steady cycle give +10. Assuming these behaviors continue unchanged for all later cycles,

B(N) = 716 + 10 + 12(q−1) + 10
     = **115384615384614952**.

This is the known extrapolated answer. It is **not** a theorem following solely from simulation to 200,000 steps. Full-grid rigid translation was previously rejected; only a repeating local motion/flip regime is needed for the conditional count.
