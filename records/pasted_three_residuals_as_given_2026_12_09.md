<!-- AS GIVEN (owner's message, 2026-12-09): the note "Three different residuals appeared. They must not be conflated." exactly as pasted (LaTeX as sent).
Audit: math/theorems/pasted_three_residuals_psi_floor_audit_2026_12_09.py (null-control beside it). -->
Three different residuals appeared. They must not be conflated.

| Residual | Definition | Bound previously given |
|---|---|---|
| **Full prime-counting residual** | \(\displaystyle E(x)=\psi(x)-x=\left(\prod_{p\le x}\Delta_pF\right)(x)-x\) | Conditional RH bound |
| **Single floor residual** | \(\displaystyle R(t)=\log(\lfloor t\rfloor!)-\log\Gamma(t+1)\) | Elementary pointwise bound |
| **Möbius-weighted floor residual** | \(\displaystyle \mathcal R(x)=\sum_{d\le x}\mu(d)R(x/d)\) | Unconditional triangle-inequality bound |

## 1. Conditional Riemann bound

The bound

\[
\boxed{
|E(x)|
\le
\frac{\sqrt{x}\log x\,
(\log x-\log\log x)}
{8\pi},
\qquad x\ge101,
}
\]

applies to the **full prime-counting residual**

\[
\boxed{
E(x)=\psi(x)-x.
}
\]

Because

\[
\psi(x)=\left(\prod_{p\le x}\Delta_pF\right)(x),
\]

it is equivalently a bound on

\[
\boxed{
\left(\prod_{p\le x}\Delta_pF\right)(x)-x.
}
\]

It is not a bound on the isolated floor remainder. [1](https://ar5iv.labs.arxiv.org/html/2312.05628)[2](https://arxiv.org/abs/2312.05628v4)

## 2. Pointwise floor bound

The estimate

\[
\boxed{|R(t)|<\log(t+1)}
\]

applies only to

\[
R(t)
=
\log(\lfloor t\rfloor!)
-
\log\Gamma(t+1).
\]

This measures the error introduced by replacing the discontinuous factorial staircase with its smooth gamma interpolation.

## 3. Weighted floor-residual bound

The estimate

\[
\boxed{
|\mathcal R(n)|
\le
\log\binom{2n}{n}
<
2n\log2
}
\]

applies to

\[
\mathcal R(x)
=
\sum_{d\le x}
\mu(d)
\left[
\log\left(\left\lfloor\frac xd\right\rfloor!\right)
-
\log\Gamma\left(\frac xd+1\right)
\right].
\]

This is an unconditional absolute-value estimate. It discards all Möbius cancellation and is therefore much larger than the conditional RH bound.

## Exact distinction

If

\[
G(t)=\log\Gamma(t+1),
\qquad
F(t)=G(t)+R(t),
\]

then

\[
\psi(x)-x
=
\underbrace{
\sum_{d\le x}\mu(d)G(x/d)-x
}_{\text{smooth Möbius residual}}
+
\underbrace{
\sum_{d\le x}\mu(d)R(x/d)
}_{\mathcal R(x):\text{ floor residual}}.
\]

Thus

\[
\boxed{
E(x)=E_{\mathrm{smooth}}(x)+\mathcal R(x).
}
\]

The RH bound controls the **combined residual** \(E(x)\), not either component separately. The two components may be individually large and cancel each other.

## Final notation

Use:

\[
\boxed{E(x)=\psi(x)-x}
\]

for the RH-relevant residual, and

\[
\boxed{\mathcal R(x)=\sum_{d\le x}\mu(d)R(x/d)}
\]

for the isolated floor-discontinuity residual.

The deterministic \(2x\log2\) estimate bounds \(\mathcal R(x)\). The conditional square-root-logarithmic estimate bounds \(E(x)\).
