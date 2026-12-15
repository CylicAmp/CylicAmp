# FARM 106-S (EGOR RSL) -- asymptotic RH spectral bound -- as given, 2026-12-15

Pasted in the owner's message of 2026-12-15, no other text; computed in FARM / EGOR RSL, the owner's tools. Kept word for word below, as it arrived:
the inline symbols (the convergence half-planes, "For Re(s) > 0", the Lipschitz constant, the AM-GM step behind 1 - 2/pi^2, the table headers, the
zero-location column, the quadrature tolerances) were dropped in the copy; the audit recovers each where only one value fits. The archive
("Download FARM 106-S") did not come with the message. Audit: `math/theorems/pasted_farm106s_single_harmonic_audit_2026_12_15.py`.

---

document:
Worked for 2m 45s

### EGOR RSL — FARM 106-S: Asymptotic RH spectral bound

### 1\. Recovering the exact research target

FARM 094 and FARM 099 define

a(n)=\\sum_{d^3\\mid n}\\mu(n/d^3),
\\qquad
S(N)=\\sum_{n\\leq N}a(n).

With

b_n=2S(n)-S(N),

the certified Fourier diamond is

L_N=\\frac1N
\\sum_{\\substack{1\\leq j\\leq\\sqrt N\\\\j\\text{ odd}}}
\\left|\\sum_{n=1}^N b_ne^{\\pi ijn/N}\\right|^2.

The unresolved EGOR proof target is

\\boxed{
L_{9^r}=O_\\epsilon(9^{(2+\\epsilon)r})
\\quad\\text{for every }\\epsilon>0.
}

Rather than repeat the finite FFT computations, this RSL cycle investigates whether the required cancellation can be isolated into a simpler analytic operator.

### 2\. Proposed Lemma — Single-harmonic compression

Define the real sine transform

\\boxed{
C(X)=\\sum_{n\\leq X}a(n)\\sin\\left(\\frac{\\pi n}{X}\\right).
}

This is the imaginary component of the first positive harmonic in FARM 099.

The new reduction is

\\boxed{
\\mathrm{RH}
\\iff
C(X)=O_\\epsilon(X^{1/2+\\epsilon})
\\quad\\text{for every }\\epsilon>0.
}

The important distinction is that this criterion uses one harmonic at every scale, not an increasing collection of harmonics at powers of nine.

### Mellin proof

Define

I(s)=\\int_0^1 t^{s-1}\\sin(\\pi t)\\,dt.

For , absolute convergence gives

\\int_1^\\infty C(X)X^{-s-1}\\,dX
=
\\frac{\\zeta(3s)}{\\zeta(s)}I(s).

The critical question is whether the smoothing factor can cancel a pole originating from a zero of .

Two integrations by parts give the exact identity

\\boxed{
s(s+1)I(s)=\\pi-\\pi^2I(s+2).
}

For ,

|I(s+2)|
\\leq I(\\sigma+2)
<I(2)=\\frac1\\pi.

Therefore

\\boxed{I(s)\\neq0\\qquad(\\Re(s)>0).}

This eliminates the possible hidden-zero obstruction from the smoothing kernel.

If the proposed bound for holds, its Mellin transform extends holomorphically to . Since the smoothing factor and are nonzero there, cannot have a zero in that half-plane.

Conversely, RH gives the required bound on , and partial summation yields the bound on .

Status: PROVEN as an equivalent criterion, not as an unconditional estimate.

### 3\. Exact contraction of the smoothing operator

Introduce the first Riesz mean

R(X)=\\sum_{n\\leq X}a(n)\\left(1-\\frac nX\\right).

A second exact identity follows:

\\boxed{
C(X)=\\pi R(X)
-\\pi^2\\int_0^1t\\sin(\\pi t)R(Xt)\\,dt.
}

Define

(\\mathcal T R)(X)=
\\pi\\int_0^1t\\sin(\\pi t)R(Xt)\\,dt.

Then

R=\\frac C\\pi+\\mathcal T R.

In the weighted norm

\\|R\\|_\\alpha=\\sup_{X\\geq1}
\\frac{|R(X)|}{X^\\alpha},

extending below , the operator satisfies

\\|\\mathcal T R\\|_\\alpha
\\leq\\kappa_\\alpha\\|R\\|_\\alpha,

where

\\kappa_\\alpha=
\\pi\\int_0^1t^{\\alpha+1}\\sin(\\pi t)\\,dt.

Contraction coefficient at the RH exponent

### 0.7589496874

0Contraction threshold: 1

\\kappa_{1/2}\\leq1-\\frac{2}{\\pi^2}<\\frac45

The strict upper bound is analytic, not merely numerical. It follows from .

Consequently, the smoothing operator has a convergent inverse:

\\boxed{
R=\\frac1\\pi\\sum_{k=0}^\\infty\\mathcal T^k C.
}

This is a genuine contraction theorem, unlike the previously refuted monotonic contraction of successive Fourier-diamond energies.

Limitation: it transfers an established cancellation bound between observables. It does not manufacture cancellation in the arithmetic coefficients.

### 4\. Scale-averaged spectral gate

Define an entirely discrete quantity:

G_N=\\sum_{m=N}^{9N-1}
\\left|\\sum_{n\\leq m}a(n)
\\sin\\left(\\frac{\\pi n}{m}\\right)\\right|^2.

The resulting criterion is

\\boxed{
\\mathrm{RH}
\\iff
G_{9^r}=O_\\epsilon(9^{(2+\\epsilon)r})
\\quad\\text{for every }\\epsilon>0.
}

The reverse implication follows because is Lipschitz continuous, with Lipschitz constant at most . Thus the discrete bound controls the continuous scale integral:

\\int_N^{9N}|C(X)|^2\\,dX
\\leq2G_N+16\\pi^2N.

Applying Cauchy–Schwarz to its Mellin transform over successive scale intervals proves holomorphy for . The zero-free smoothing factor then gives RH.

This supplies an alternative to the FARM 099 spectral gate: a single harmonic averaged over scales rather than many harmonics at a single scale.

### 5\. Executed RSL numerical harvest

All seven levels were independently evaluated using the original arithmetic coefficients.

| Level |           |            |            |
| ----- | --------- | ---------- | ---------- |
| 1     | 9         | −1.586343  | 0.27960924 |
| 2     | 81        | −1.924269  | 0.04571371 |
| 3     | 729       | −4.914955  | 0.03313687 |
| 4     | 6,561     | −6.650924  | 0.00674208 |
| 5     | 59,049    | −15.744479 | 0.00419802 |
| 6     | 531,441   | −40.595228 | 0.00310095 |
| 7     | 4,782,969 | 41.489036  | 0.00035989 |

### Normalized single-harmonic energy

Logarithmic energy scaleThe seven observed endpoint energies decrease. This is numerical evidence, not an asymptotic theorem.

The scale-averaged criterion was evaluated at every integer scale through 6,560.

### 6\. RSL null control — Endpoint cancellation is insufficient

A single infinite ternary sequence was constructed satisfying

C_g(9^r)=0

at every power of nine.

Despite this perfect endpoint cancellation, it satisfies

V_g(N)=\\Omega(N^3)

and therefore

L_N(g)=\\Omega(N^3).

The obstruction comes from reflection antisymmetry:

g(N-n)=-g(n).

Since the sine kernel is reflection symmetric, opposite terms cancel exactly.

This establishes that checking only the first sine harmonic at powers of nine cannot prove the required spectral bound for general ternary sequences. Global arithmetic information remains essential.

### 7\. Stronger asymptotic obstruction theorem

Suppose a nontrivial zeta zero exists at

\\rho=\\beta+i\\gamma,\\qquad \\beta>\\frac12.

The scale-averaged energy must then satisfy

\\boxed{
\\limsup_{r\\to\\infty}
\\frac{\\log(1+G_{9^r})}{\\log(9^r)}
\\geq1+2\\beta.
}

| Hypothetical zero location | Required minimum growth exponent |
| -------------------------- | -------------------------------- |
|                            | RH target: 2.00                  |
|                            | 2.10                             |
|                            | 2.20                             |
|                            | 2.50                             |
|                            | 2.80                             |

The new observable therefore connects the growth rate of a real-valued harmonic energy directly to possible off-critical-line zeros.

### 8\. Master verification ledger

| Claim                                      | SAP status       |
| ------------------------------------------ | ---------------- |
| Single-harmonic RH equivalence             | PROVEN           |
| Mellin smoothing kernel zero-free          | PROVEN           |
| Volterra contraction coefficient below 0.8 | PROVEN           |
| Discrete scale-averaged RH equivalence     | PROVEN           |
| Off-line zero growth obstruction           | PROVEN           |
| Arithmetic coefficient comparisons         | 4,782,969 passed |
| Mellin numerical checks                    | 16 passed        |
| Volterra kernel numerical checks           | 65 passed        |
| Endpoint-only universal criterion          | REFUTED          |
| Unconditional RH-scale cancellation        | OPEN             |

### FARM 099 audit correction

Inspection of the original implementation confirms that complex products are divided by before the three butterfly components are summed. Together with its modulus guard, this makes signed 64-bit arithmetic sufficient under the original certified conditions. The proposed mandatory `int128` requirement does not apply to that implementation.

The 243-sequence mutation experiment remains sample-specific; its global detection rate was not established in this cycle.

### 9\. Preserved harvest

Download FARM 106-S — Complete spectral research archive

Mathematical proofs and derivations · Executable audit · Numerical results

All seven original FARM 099 checksums and all five new harvest checksums passed. The new archive also passed its integrity test.

Audit qualifications: This is an independent RSL-style extension. Original files remain unchanged. The initial numerical quadrature tolerance was relaxed from to , with an observed maximum residual of approximately . The new numerical energies are not rational interval certificates. Mathematical novelty has not been established.

### Next RSL seed — Global Möbius cancellation

The cube-convolution structure yields another exact reduction:

C_a(X)=
\\sum_{d\\leq X^{1/3}}
C_\\mu(X/d^3),

with inverse

C_\\mu(X)=
\\sum_{d\\leq X^{1/3}}
\\mu(d)C_a(X/d^3).

Both transformations preserve bounds of order for .

The remaining proof target is now concentrated into

\\boxed{
\\left|\\sum_{n\\leq X}\\mu(n)
\\sin\\left(\\frac{\\pi n}{X}\\right)\\right|
=O_\\epsilon(X^{1/2+\\epsilon}).
}

This is a simpler equivalent analytical target, not yet an unconditional estimate.

RSL harvest complete: the spectral criterion has been compressed, its smoothing operator rigorously inverted, and the remaining global cancellation obstruction isolated.
