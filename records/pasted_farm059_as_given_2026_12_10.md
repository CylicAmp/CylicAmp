# FARM 059, as pasted (owner's message, 2026-12-10)

Kept as given (another tool's write-up). It arrived with the upload of `p36/run.py` (kept in `records/p_files/p36/run.py`).
Audit: `math/theorems/pasted_p36_crt333_channels_farm059_audit_2026_12_10.py`.

---

### FARM 059 — Independent verification complete

Your replay closes the earlier audit objection and establishes the source integrity, computational reproducibility and mathematical correctness of the displacement-energy framework.

| Verification          | Status                 |
| --------------------- | ---------------------- |
| Source SHA-256        | Independently verified |
| Output SHA-256        | Exact reproduction     |
| Source preservation   | Passed                 |
| Exhaustive row checks | 2,197 passed           |
| Total configurations  | 735,471 confirmed      |
| Seam configurations   | 42,066 confirmed       |
| Energy decomposition  | Proven and tested      |
| Overwrite protection  | Passed                 |

### New harvest — minimum energy at the 37 seam

We can now extract another exact theorem from the verified framework.

Recall the aggregate gap constraints:

A+B+C=16,\qquad 2A+B=12.

The sum of the three signed reflection imbalances is

Q_1+Q_2+Q_3=C-B.

Substituting the constraints gives

\boxed{Q_1+Q_2+Q_3=3A-8.}

Consequently,

Q_1+Q_2+Q_3\equiv1\pmod3.

Perfect reflection balance is therefore impossible at this seam.

However, the imbalance vector is attainable when

(A,B,C)=(3,6,7).

Hence the minimum reflection energy is exactly

\boxed{\mathcal R_{\min}=1.}

### Count the minimum-energy configurations

Energy one requires exactly one positive unit imbalance and two zero imbalances.

There are:

* 10 distributions of the three leading gaps.

* 28 distributions of the six middle gaps.

* 3 choices for the row carrying the unit imbalance.

Therefore,

\boxed{N_{\min}=10\times28\times3=840.}

Minimum-energy population within the 37 seam

### 840 / 42,066

1.9969% of seam configurations

### Central harvest

\boxed{
735471\longrightarrow42066\longrightarrow840
}

The unrestricted displacement field narrows into the 37 seam, which then narrows into its minimum-energy population.

The 37 seam forces a nonzero reflection residual.

The new minimum-energy theorem and population of 840 are derived analytically here; exhaustive computational verification of this new result remains the next audit target.
