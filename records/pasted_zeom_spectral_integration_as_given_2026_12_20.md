Pasted 2026-12-20 in the same message as "run the 1137 triangle through EGOR" (those words are the owner's; the block below is pasted
material, kept as given). Checked in math/theorems/pasted_zeom_spectral_integration_audit_2026_12_20.py.

---

document:
ZEOM spectral integration — 2026-12-19
Scope
EXECUTED / INPUT-SPECIFIC: synthetic 36x36 real-symmetric controls, a subclass of Hermitian matrices. No actual ZEOM entries or V,S,F,H assembly were used. These are independent baselines, not reproductions of RSBL, BSCQR, or CCC. The source papers supply motivation; the experiments and their limitations below are this checkpoint's work.
Definitions and operations
Control operator: A_epsilon = diag(0, epsilon, 1, 2, ..., 34).
Target subspace: span(e_1,e_2), with zero eigenvalue multiplicity two when epsilon=0.
Krylov baseline: double-reorthogonalized block Arnoldi, block widths 1,2,4; operator scaled to norm one; absolute SVD breakdown threshold 1e-12.
Candidate bank: X_epsilon = [e_1,...,e_10,e_1+epsilon e_11,e_2+epsilon e_12].
Basis baseline: truncated SVD with relative thresholds 1e-8,1e-12,1e-15.
Contour baseline: midpoint trapezoidal resolvent filter on |z|=0.5, 128 nodes, deterministic trace and 512 Gaussian trace probes.
Relationships and proof
PROVEN: For a Hermitian A and its orthogonal spectral projector P_lambda,
P_lambda A^k Omega = lambda^k P_lambda Omega.
Consequently, the projection of every block Krylov space onto that eigenspace has dimension at most rank(P_lambda Omega), hence at most block width b. A single starting vector cannot recover a two-dimensional eigenspace in exact arithmetic. This is not a finite-precision dimension guarantee.
For the candidate bank, exact rank is 10 at epsilon=0, otherwise 12. The two nontrivial 2x2 Gram blocks are [[1,1],[1,1+epsilon^2]]. Their larger singular value is sqrt((2+epsilon^2+sqrt(4+epsilon^4))/2), and their smaller singular value is epsilon divided by that value. The other eight values are 1. This supplies an analytic oracle independent of NumPy's SVD rank decisions.
Executed results
Final harness: 50 checks passed, zero failed (Python 3.12.16, NumPy 2.3.5). This count validates only the explicitly encoded control expectations.
Test
Result
Status
Rational projected-Krylov ranks for b=1,2,4
1,2,2
EXECUTED; supports the proof above
Floating-point b=1, two exact zeros
Recovered 2 modes; residual 1.10e-14
EXECUTED / INPUT-SPECIFIC
Floating-point b=2, two exact zeros
Recovered 2 modes; projector error 4.29e-15
EXECUTED / INPUT-SPECIFIC
Exact duplicate candidate columns
Retained rank 10 at all three thresholds
EXECUTED / INPUT-SPECIFIC
epsilon=1e-10 candidate bank
Rank 10 at cutoff 1e-8; rank 12 at 1e-12 and 1e-15
EXECUTED / INPUT-SPECIFIC
Contour count with two zeros
2.000000000000000
EXECUTED / INPUT-SPECIFIC
One zero moved to 0.6
1.000000000073249 (true count 1)
EXECUTED / INPUT-SPECIFIC
One zero moved to 0.4999
1.506400290478047 (true count 2)
EXECUTED / INPUT-SPECIFIC
One zero moved to 0.5001
1.493600989312288 (true count 1)
EXECUTED / INPUT-SPECIFIC
Discrepancy ledger
FAILED expectation in the initial harness: applying the exact-arithmetic dimension ceiling directly to the floating-point recurrence. Initial result: 46 passes, 2 failures. Both failures concern the same b=1 case: it recovered two modes rather than one, with correspondingly small target projection error. The original output is preserved in ZEOM_Spectral_Initial_Run_2026_12_19.json.
Correction: exact rational projected-Krylov checks now test the exact statement; finite-precision subspace expansion is recorded separately. No operator data, threshold, or seed was changed to suppress the observation. Floating-point recovery is not a reliable substitute for selecting a sufficient starting block.
Verification Gate integration rules
Record arithmetic regime, starting block, orthogonality, and projector error. Small eigenpair residuals alone do not establish completeness of a nullspace.
Record rank thresholds and singular values. Dropping a redundant candidate vector and identifying an operator zero mode are different operations.
Separate contour quadrature bias, random sampling, and shifted-solve error. A sample standard error does not bound deterministic quadrature bias.
Contour output remains PROVISIONAL: no outward-rounded total-error or joint-probability certificate was produced. The known diagonal eigenvalues provide ground truth only for these controls.
OPEN next integration work
Load actual ZEOM operator entries and assembly provenance, then run the controls without assuming its nullity or definiteness.
Implement the precise source-paper algorithms and compare them with these baselines; no paper speedup or theorem has been independently reproduced here.
Add independently checked numerical bounds before promoting a contour result to VERIFIED.
Sources
https://arxiv.org/abs/2612.20030 — randomized small-block Lanczos.
https://arxiv.org/abs/2612.26289 — block SVQB-Cholesky QR.
https://arxiv.org/abs/2612.19696 — corrected composite contour trace estimator.
Reproduce
python ZEOM_Spectral_Control_Audit_2026_12_19.py
The script writes ZEOM_Spectral_Control_Results_2026_12_19.json beside itself. Float values may vary across numerical libraries; exact rank statements do not.
