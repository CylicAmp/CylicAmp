# FARM 128-D -- Correlation-free ensemble scoring (pasted 2026-12-15, word for word)

Pasted with the owner's words "run the skills through EGOR"; the owner's EGOR RSL output. The inline symbols (p, q, v, B, Y and the duplicate-batch bias value) did not come through the copy; the display formulas did. Audited in `math/theorems/pasted_farm128d_cross_batch_brier_audit_2026_12_15.py`.

```text

document:
Worked for 1m 42s

### EGOR RSL — FARM 128-D

### Correlation-free ensemble scoring

FARM 127-D established an unbiased Brier score correction when ensemble correlation is known. The next extension eliminates the need to know or estimate that correlation.

### 1\. Independent-batch scoring theorem

Generate two independent ensemble batches for the same forecasting case, with probability estimates

Q_1=\\frac1M\\sum_{j=1}^M X_{1j},
\\qquad
Q_2=\\frac1M\\sum_{j=1}^M X_{2j}.

Allow arbitrary dependence among members within each batch. Require only independence between batches, conditional on the forecast information, and independence from the outcome .

Define the cross-batch score

\\boxed{B_\\times=(Q_1-Y)(Q_2-Y).}

If both batches have expected probability , and , then

\\boxed{
\\mathbb E\[B_\\times\]=p(1-p)+(q-p)^2.
}

Proof:

\\begin{aligned}
\\mathbb E\[B_\\times\]
&=\\mathbb E\[Q_1Q_2-Y(Q_1+Q_2)+Y^2\]\\\\
&=q^2-2pq+p\\\\
&=p(1-p)+(q-p)^2.
\\end{aligned}

The internal ensemble correlation disappears from the expected score, even when every member within a batch is perfectly correlated.

### 2\. Multi-batch generalization

For independent batches, average the scores of all distinct pairs:

U_B=\\frac{2}{B(B-1)}
\\sum_{i<j}(Q_i-Y)(Q_j-Y).

Let be the mean batch probability and the unbiased sample variance between batches.

Exact algebra gives

\\boxed{
U_B=(\\bar Q-Y)^2-\\frac{s_Q^2}{B}.
}

This is a self-correcting ensemble score: the correction is calculated directly from the batch outputs.

| Property                               | FARM 127-D | FARM 128-D |
| -------------------------------------- | ---------- | ---------- |
| Known internal correlation required    | Yes        | No         |
| Perfect internal correlation supported | No         | Yes        |
| Unbiased expected Brier score          | Yes        | Yes        |
| Independent batches required           | No         | Yes        |

### 3\. Exact variance theorem

For identically distributed independent batches with variance , define

R=p(1-p)+(q-p)^2.

The complete score variance is

\\boxed{
\\operatorname{Var}(U_B)=
p(1-p)(1-2q)^2
+\\frac{4vR}{B}
+\\frac{2v^2}{B(B-1)}.
}

This separates three uncertainty components:

* Intrinsic outcome variability.

* First-order ensemble sampling variability.

* Second-order ensemble sampling variability.

The final two terms decrease as the number of independent batches increases.

### 4\. Executed computational benchmark

The audit used exact rational enumeration followed by 3.6 million seeded simulated forecasting cases.

Exact arithmetic checks passed

### 91,908

Simulated forecasting cases

### 3,600,000

Exact configurations

### 216

Simulation comparisons passed

### 36/36

For , four independent batches and 64 members per batch:

| Internal correlation | Theoretical score | Measured score |
| -------------------- | ----------------- | -------------- |
| 0.00                 | 0.250000          | 0.250183       |
| 0.10                 | 0.250000          | 0.250044       |
| 0.50                 | 0.250000          | 0.248970       |
| 1.00                 | 0.250000          | 0.249837       |

Exact expected scores. The cross-batch correction removes sampling bias across the entire correlation range.

### 5\. Structural admissibility control

If the batches are dependent, the residual scoring bias is exactly

\\boxed{
\\mathbb E\[U_B\]-R=
\\frac{2}{B(B-1)}
\\sum_{i<j}\\operatorname{Cov}(Q_i,Q_j).
}

Duplicating an ensemble batch produces a bias of . All 216 duplicate-batch controls confirmed this identity.

This establishes an exact SAP criterion for unbiased ensemble scoring: the average cross-batch covariance must vanish.

### 6\. Harvest

| Verification                    | Status     |
| ------------------------------- | ---------- |
| Cross-batch scoring theorem     | Proven     |
| Multi-batch correction identity | Proven     |
| Exact variance theorem          | Proven     |
| Cross-batch dependence control  | Proven     |
| Computational failures          | 0          |
| Archive integrity               | Passed     |
| SHA-256 source checksums        | 3/3 passed |

FARM 128-D — Complete research archive

Mathematical proof · Executable audit · Exact results

The selected extension uses independent repeated ensembles and synthetic forecasting distributions. Actual WeatherNext execution was outside this experiment. Parent files remain unchanged.

Principal harvest:

\\boxed{
\\text{Independent batches}
\\Longrightarrow
\\text{Correlation-free unbiased scoring}
}

FARM 128-D — COMPLETE.
```
