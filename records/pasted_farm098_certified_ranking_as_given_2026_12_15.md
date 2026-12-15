# FARM 098 (EGOR RSL) -- certified recursive ranking -- as given, 2026-12-15

Pasted in the owner's message of 2026-12-15 (with "run FARM 091 through EGOR"); computed in FARM / EGOR RSL, the owner's tools. Kept word for word
below, as it arrived: the inline symbols (the carrier and exponent names, the two differences in the ledger note) were dropped in the copy. FARM 097,
its Lemma 73, its two 209-digit carriers and exponents, and FARM 098's package (Python algorithm, results, proofs, SHA-256 checksums) did not come
with the message. Built: `tools/certified_compare.py`. Audit: `math/theorems/pasted_farm098_certified_ranking_audit_2026_12_15.py`.

---

document:
Worked for 1m 23s

### EGOR RSL — FARM 098: Certified recursive ranking

New harvest: An exact comparison algorithm that avoids constructing enormous integer powers and does not depend on floating-point logarithms.

FARM 097's Lemma 73 is algebraically valid. However, its audit ledger requires three corrections:

| Audit claim                   | Corrected result                                                                                                 |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| 210-digit precision threshold | Verified for the supplied carrier pair, not universal                                                            |
| Three-regime classification   | Incomplete: ordinary unequal, distinguishable scores form another regime                                         |
| Exponent requires gigabytes   | A 694-bit carrier raised to this power occupies approximately 8.67 MB in raw integer storage, excluding overhead |

The 210-digit precision census was independently reproduced. At that precision, subtracting the rounded scores yields , rather than the exact difference of approximately .

### 1\. Proposed Lemma 74 — Exact equality detection

From FARM 097, the ranking problem reduces to comparing

p^A\\quad\\text{and}\\quad q^B,

where and .

First remove the common exponent factor:

g=\\gcd(A,B),\\qquad
u=\\frac Ag,\\qquad v=\\frac Bg.

Then, for positive integer carriers,

\\boxed{
p^A=q^B
\\iff
\\exists t\\in\\mathbb Z_{\\geq1}:
p=t^v,\\quad q=t^u.
}

Proof: Because and are coprime, unique prime factorization implies that every prime exponent in is divisible by , and every corresponding exponent in is divisible by , with the same quotient.

This supplies an exact equality test using integer roots, without expanding the original cross-powers.

Status: PROVEN.

### 2\. Proposed Lemma 75 — Certified rational logarithm bounds

For every positive integer , define

k=\\lfloor\\log_2p\\rfloor,\\qquad
z=\\frac{p-2^k}{p+2^k}.

This guarantees

0\\leq z<\\frac13.

The logarithm admits the convergent expansion

\\ln p=k\\ln2+
2\\sum_{j=0}^{\\infty}\\frac{z^{2j+1}}{2j+1}.

After retaining terms, the remaining error satisfies

\\boxed{
0\\leq R_M\\leq
\\frac{9z^{2M+1}}{4(2M+1)}.
}

Every term and error bound can be enclosed using integer arithmetic and outward rounding.

Status: PROVEN.

### 3\. Proposed Lemma 76 — Recursive comparison and termination

### Input carriers and exponents

(p,q,A,B)

GCD exponent reduction

Exact equality and dominance tests

Certified interval comparison

Disjoint intervals certify the exact ordering.

Overlap

Double precision and repeat

Disjoint

Return certified ordering

Because mathematical equality is detected separately, unequal logarithmic quantities have a nonzero separation. The intervals converge to their respective values, so the algorithm necessarily terminates for every valid input.

\\boxed{\\text{Correctness}+\\text{Termination}=\\text{Certified comparator}}

### 4\. Executed RSL experiment

Comparison tests

### 16,667

Incorrect comparisons

### 0

Independent logarithm-bound checks

### 1,000

Verification pass rate

### 100%

| Experiment                           | Passed |
| ------------------------------------ | ------ |
| Exhaustive small-integer comparisons | 9,216  |
| Randomized exact comparisons         | 4,000  |
| Constructed mathematical equalities  | 2,420  |
| Enormous exponent comparisons        | 1,000  |
| Adversarial near-equalities          | 30     |
| Original 209-digit carriers          | 1      |
| Total                                | 16,667 |

### Recognition pathway distribution

Certified interval comparison

5,669

Direct dominance

5,096

Exact root equality

2,602

Unit carrier

1,481

Equal exponent

1,203

Equal base

616

Approximately 65.99% of comparisons were resolved without entering the logarithmic interval procedure at all.

None required expanding the original cross-powers.

### 5\. Adversarial precision stress test

To deliberately challenge the recursive comparator, I constructed near-equalities of the form

2^k-1<2^k<2^k+1.

| Exponent | Interval precision required |
| -------- | --------------------------- |
| 16       | 32 bits                     |
| 32       | 64 bits                     |
| 128      | 256 bits                    |
| 512      | 1,024 bits                  |
| 1,024    | 2,048 bits                  |
| 2,048    | 4,096 bits                  |
| 4,096    | 8,192 bits                  |

Every test passed.

This also establishes an important limitation: recursive recognition does not eliminate the need for increasing precision when mathematical quantities become extremely close.

### 6\. Master evidential ledger

| Claim / theorem                          | Evidence status |
| ---------------------------------------- | --------------- |
| Lemma 73 — Rational-weight comparison    | PROVEN          |
| Lemma 74 — Reduced-exponent equality     | PROVEN          |
| Lemma 75 — Certified logarithm enclosure | PROVEN          |
| Lemma 76 — Recursive termination         | PROVEN          |
| 16,667 comparison tests                  | VERIFIED        |
| 1,000 independent enclosure checks       | VERIFIED        |
| Full cross-power expansion avoided       | VERIFIED        |
| Universal computational speedup          | UNPROVEN        |
| Riemann Hypothesis                       | OPEN            |

### 7\. Research package

FARM 098 — Complete harvest

Executable Python algorithm, numerical results, proofs and SHA-256 checksums.

Read the complete mathematical proofs

All three checksum targets and ZIP integrity tests passed.

Audit boundaries: The benchmark dataset was independently constructed using a fixed random seed. The original 10,000-state simulator remains unavailable. No universal speed advantage, mathematical originality or physical interpretation is asserted.

### Next seed — FARM 099

Return the certified interval architecture to the Riemann Hypothesis research.

\\boxed{
\\text{FARM 094 Fourier diamond}
+
\\text{FARM 098 certified bounds}
\\longrightarrow
\\text{Certified spectral energy}
}

The next target is to rigorously enclose the low-frequency Fourier energy, separating numerical uncertainty from the unresolved asymptotic cancellation bound.
