# FARM 099 (EGOR RSL) -- certified Fourier diamond -- as given, 2026-12-15

Pasted in the owner's message of 2026-12-15, no other text; computed in FARM / EGOR RSL, the owner's tools. Kept word for word below, as it arrived:
the inline symbols (the odd-index condition, z_j^N = -1, the range of N, the fixed-point scale Q, the stage count, the output components, the scale M)
were dropped in the copy. FARM 094 (the Fourier diamond -- not the repo's FARM 094 of 2026-12-10), FARM 092 and FARM 099's package did not come with
the message. Audit: `math/theorems/pasted_farm099_certified_fourier_diamond_audit_2026_12_15.py`.

---

document:
Worked for 3m 4s

### EGOR RSL — FARM 099: Certified Fourier diamond

Research objective: Replace FARM 094's floating-point spectral estimates with mathematically certified intervals, while keeping numerical verification separate from the unresolved RH bound.

The FARM 094 and FARM 098 source packages passed all eight checksum checks. The original arithmetic sieve also reproduced all 4,782,969 coefficients.

### 1\. Proposed Lemma 77 — Denominator-free spectral energy

Let

S(n)=\\sum_{k=1}^{n}a_3(k),\\qquad T=S(N).

Introduce the centered integer sequence

\\boxed{b_n=2S(n)-T.}

For each odd Fourier index , define

z_j=e^{\\pi i j/N},\\qquad
B_j=\\sum_{n=1}^{N}b_nz_j^n.

Since , direct telescoping gives

(1-z_j)B_j=2A_N(j/2N).

Therefore, FARM 094's low-frequency energy has the simpler representation

\\boxed{
L_N=\\frac1N
\\sum_{\\substack{1\\leq j\\leq\\sqrt N\\\\j\\text{ odd}}}
|B_j|^2
}

for .

The conjugate frequency pairs have already been combined in this expression.

Status: PROVEN. This removes the potentially ill-conditioned sine denominator, preserves the original RH-equivalent quantity exactly and halves the number of distinct Fourier magnitudes required.

### 2\. Proposed Lemma 78 — Certified integer Fourier transform

Combine the nine-cycle architecture with the recursive interval method from FARM 098.

### Arithmetic sequence

a_3(n)\\in\\{-1,0,1\\}

Centered integer prefixes

b_n=2S(n)-T

Radix-3 recursive Fourier transform

Certified rational error enclosure

|f_j-\\widehat f_j|\\leq E/Q

### Rigorous spectral energy bounds

The implementation uses:

* Fixed-point scale .

* Rational bounds on through Machin's identity.

* Exact Taylor polynomials with certified remainder bounds.

* Recursive radix-3 Fourier transformations.

* Integer arithmetic with bounded intermediate values.

For , define

D=6\\lceil\\log_2(2N)\\rceil.

The resulting certified Fourier error radius is

\\boxed{
\\frac EQ,\\qquad E=3+2D+s(4D+6).
}

Status: PROVEN under the implementation's stated precision and integer-range conditions.

### 3\. Proposed Lemma 79 — Rational spectral enclosure

Let the integer Fourier output components be .

Define

C_k=r_k^2+t_k^2

and

d_k=2E(|r_k|+|t_k|)+E^2.

With , the normalized low-frequency energy satisfies

\\boxed{
\\frac{M^2}{NQ^2}\\sum_k\\max(0,C_k-d_k)
\\leq\\frac{L_N}{N^2}
\\leq
\\frac{M^2}{NQ^2}\\sum_k(C_k+d_k).
}

Both endpoints are exact rational numbers.

This eliminates dependence on uncertified floating-point Fourier estimates.

### 4\. Executed FARM 099 results

Arithmetic coefficients verified

### 4,782,969

Exhaustive sequence tests

### 19,710

Certified recursive levels

### 7/7

Final baseline test failures

### 0

### Certified normalized low-frequency energy

The displayed bounds are rounded outward.

| Level | Population | Lower bound | Upper bound |
| ----- | ---------- | ----------- | ----------- |
| 1     | 9          | 0.16200408  | 0.16200450  |
| 2     | 81         | 0.02484938  | 0.02484982  |
| 3     | 729        | 0.06949876  | 0.06950265  |
| 4     | 6,561      | 0.03007558  | 0.03007922  |
| 5     | 59,049     | 0.06509102  | 0.06510511  |
| 6     | 531,441    | 0.03689110  | 0.03690962  |
| 7     | 4,782,969  | 0.03513978  | 0.03516618  |

The level-three and level-five rebounds are now certified by disjoint rational intervals.

Universal monotonic low-frequency contraction is rigorously refuted.

### 5\. Independent algebraic null control

The independent verification method uses the polynomial

\\boxed{8x^3-6x-1=0}

whose largest real root is

x=\\cos\\left(\\frac{\\pi}{9}\\right).

Rational bisection and Chebyshev polynomials provide an independent spectral-energy enclosure without using the FFT.

| Test                                        | Result        |
| ------------------------------------------- | ------------- |
| Three-cell exhaustive census                | 27/27         |
| Nine-cell exhaustive census                 | 19,683/19,683 |
| Corrupted root detected in three-cell tests | 20/27         |
| Corrupted root detected in nine-cell sample | 192/243       |

Both independent test suites reject the deliberately corrupted implementation. Not every individual sequence is sensitive to that corruption.

### 6\. Master evidential ledger

| Claim                                       | Status   |
| ------------------------------------------- | -------- |
| Lemma 77 — Denominator-free spectral energy | PROVEN   |
| Lemma 78 — Fixed-point error certificate    | PROVEN   |
| Lemma 79 — Rational energy enclosure        | PROVEN   |
| Independent exhaustive tests                | VERIFIED |
| Mutation detection                          | PASSED   |
| Monotonic spectral contraction              | REFUTED  |
| Unconditional asymptotic cancellation       | OPEN     |
| Riemann Hypothesis                          | OPEN     |

### 7\. Research package

Download FARM 099 — Complete harvest

Executable certified Fourier algorithm, independent algebraic oracle, exact rational results and seven verified SHA-256 checksums.

Read the complete proofs of Lemmas 77–79

Audit boundaries: The initial algebraic oracle required a correction to enforce nonnegative energy bounds. The corrected exhaustive run passed. This experiment stops at , not . The fixed-point precision was selected for this implementation. Original files remain unchanged. Mathematical originality and universal computational advantage remain unestablished.

### Next seed — FARM 100

Unify three surviving research branches:

\\begin{aligned}
\\text{FARM 092}&:\\text{ Prime-dilation cancellation}\\\\
\\text{FARM 094}&:\\text{ Fourier compression}\\\\
\\text{FARM 099}&:\\text{ Certified spectral bounds}
\\end{aligned}

The remaining proof gate is

\\boxed{
L_{9^r}=O_\\epsilon\\left(9^{(2+\\epsilon)r}\\right).
}

FARM 099 has certified the numerical measurement of this quantity. FARM 100 must attack its asymptotic growth through the arithmetic structure of the primes themselves.

99 research cycles reached. Next milestone: FARM 100.
