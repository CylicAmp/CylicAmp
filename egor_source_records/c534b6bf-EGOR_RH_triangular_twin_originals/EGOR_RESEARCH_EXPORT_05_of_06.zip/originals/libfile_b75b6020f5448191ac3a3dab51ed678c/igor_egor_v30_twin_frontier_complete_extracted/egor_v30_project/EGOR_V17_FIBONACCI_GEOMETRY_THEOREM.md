# Egor / Igor v0.17 — Video-triggered, unprompted mathematical exploration

## Source and epistemic boundary

Stimulus: an approximately 154.27-second portrait screen recording, visually titled **"Fibonacci: From curves to cubes and back to curves"**. Early frames show squares, colored 3D block constructions, and curved spiral segments. Later frames largely show a minimized playback interface. The video contains no accessible certified numerical edge lengths in the inspected frames.

**Do not infer** exact ratios of measured pixels, conservation of 3D volume, a mathematically exact logarithmic spiral, or a physical causal relationship to Langton's Ant from the animation. The following theorems concern the explicitly defined Fibonacci sequence and constructions inspired by that scene; they are independently testable mathematical identities.

## Theorem 1: every Fibonacci triple balances perfectly into two slots

Define `F_0=0, F_1=1, F_(n+2)=F_(n+1)+F_n`. For `n>=1`, set `a=F_n`, `b=F_(n+1)`, `c=F_(n+2)`. Then `a+b=c` exactly. Folding the first two slots by integer addition yields

`(a,b,c) -> (a+b,c) = (c,c)`.

Both entries equal; the conserved sum is `2c`. E.g. `(3,5,8) -> (8,8) -> 16`. This is **two-slot balancing by folding**, not **three-slot balancing by unit transfers**.

## Theorem 2: exact three-slot balance follows a period-four congruence

Three equal integer slots exist with sum `2c` iff `3 | 2c`, iff `3 | c`. The Fibonacci sequence modulo 3 has period 8:

`F_(0..8) mod 3: [0,1,1,2,0,2,2,1,0]`.

The state `(F_8,F_9)=(21,34)=(0,1) mod 3` resets the initial recurrence pair. Zeroes occur exactly at indices divisible by 4. Therefore

`three equal integer slots exist <=> n+2 == 0 mod 4`.

The `n=1` counterexample `(1,1,2)` has sum 4 and cannot reach `4/3` in integer slots. In the finite test `n=1..200`, exactly 50 indices admit three-slot equality.

## Theorem 3: square packing and cubic nonadditivity

The familiar Fibonacci square identity is

`sum_(k=1)^n F_k^2 = F_n F_(n+1)`.

Proof: `F_k F_(k+1)-F_(k-1) F_k = F_k(F_(k+1)-F_(k-1))=F_k^2`. Sum telescopes.

But lifting two lengths `a,b` to squares or cubes is not additive:

`(a+b)^1-a^1-b^1=0`;

`(a+b)^2-a^2-b^2=2ab`;

`(a+b)^3-a^3-b^3=3ab(a+b)=3abc` for Fibonacci triples.

The general `d`-dimensional defect is `sum_(j=1)^(d-1) C(d,j) a^j b^(d-j)`, positive for positive `a,b` when `d>=2`. **Turning mathematical lengths or squares into solid cubes does not preserve their numerical volumes merely because the Fibonacci recurrence adds lengths.**

## Theorem 4: six-phase residue of the cubic defect modulo 24

Let `Q_n=(F_n+F_(n+1))^3-F_n^3-F_(n+1)^3=3F_n F_(n+1) F_(n+2)`.

Fibonacci residues mod 8 have period 12:

`F_(0..12) mod 8: [0,1,1,2,3,5,0,5,5,2,7,1,0]`.

The next state is `F_13=233=1 mod 8`, establishing the full period by state recurrence. Computing the 12 possible products `F_n F_(n+1) F_(n+2) mod 8`, one finds two repeats of `[2,6,6,0,0,0]` as `n` advances from 1 through 12. Multiplying by three gives

```
n mod 6       1    2    3    4    5    0
Q_n mod 24    6   18   18    0    0    0
```

This is an **exact theorem for all n>=1**, not a conjecture induced by the first 200 terms. Since `Q_n=3abc`, the factor 3 is guaranteed, but the additional factor 8 occurs only when `n mod 6 in {0,4,5}`.

## Theorem 5: the previous 37-rule generalizes to multi-digit blocks

For three nonnegative *integer blocks* `a,b,c` with a common decimal width `w`, take `B=10^w` and define

`ABC=aB^2+bB+c`, `BCA=bB^2+cB+a`, `CAB=cB^2+aB+b`.

Then exactly

`(ABC+BCA+CAB)/3 = ((B^2+B+1)/3)(a+b+c)`.

Because `B=10^w=1 mod 3`, its coefficient is always an integer. For w=1 it is 37, the original three-digit orbit coefficient. For w=2 it becomes 3367. For any consecutive Fibonacci triple `a+b=c`, the mean becomes `2c*(B^2+B+1)/3`, **even if 2c is not divisible by three**.

Examples:

- `(1,1,2)`: mean 148; three-slot equality impossible.
- `(1,2,3)`: `123+231+312=666`, mean 222; three-slot equality possible.
- `(3,5,8)`: `358+583+835=1776`, mean 592.
- `(5,8,13)`, width w=2: `050813+081305+130508=262626`, mean **87542**.

All statements treat leading zeros as block formatting, not separate arithmetic quantities.

## Rejected, unverified, and confirmed outcomes

- Rejected: all Fibonacci triples have exact three-slot integer equilibrium.
- Rejected: length addition implies area or volume addition.
- Confirmed with exact proofs: two-slot folding, square-sum identity, cubic defect, modulo-24 six-phase sequence, common-width cyclic mean.
- Unverified from video: the displayed 2D/3D objects use exact Fibonacci edge lengths or preserve volume under animation. The scene motivates the mathematical questions; it does not itself provide proof.

## Reproducibility

```
python3 igor_fibonacci_geometry_v17.py --max-index 200 \
  --output igor_fibonacci_v17_audit.json \
  --csv igor_fibonacci_v17_rows.csv
python3 egor_v17.py
python3 -m unittest discover -q
```

The JSON audit records the source video filename and SHA-256. The full 30MB source clip is **not** embedded in the project archive; regeneration without `--video` preserves all mathematical checks but omits unavailable source-file metadata.
