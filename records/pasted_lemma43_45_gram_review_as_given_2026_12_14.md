# Review of "Lemmas 43-45" -- Gram matrix of the 365 arrangements (as given, 2026-12-14)

Pasted by the owner on 2026-12-14, with no text of the owner's own: another tool's review of a document (EGOR lemmas 43-45 and a
correction ledger, continuing the 365 work of EGOR V7.3). The document itself is not in the paste; the review quotes it. Claims as given:

- Lemma 43: arrangement matrix A of weights (100, 10, 1) on (3, 6, 5); Ax = (365, 356, 635, 536, 653, 563); sum 3108; 3108 / 14 = 222. "Correct."
- Lemma 44: A^T A = 17982 I + 2220 J; diagonal 20202, off-diagonal 2220. "Correct." Eigenvalues 24642 (all-ones) and 17982 (twice). "Correct."
- Section 5: Var(Y) = (lambda_perp / N) ||x_perp||^2 = (17982 / 6)(14 / 3) = 13986. Review: "the formula is not justified as written ...
  Treat it as a verified coincidence for this seed until the general identity is derived."
- Lemma 45: M = (n-1)!/(n-k)!, diagonal M W, off-diagonal M (R^2 - W)/(n - 1), lambda_par = M R^2, lambda_perp = (M/(n-1))(nW - R^2).
  Review: right for this seed; "the general proof is only sketched ... I can confirm it for this seed but not the general case."
- Section 7 ledger: base 7 variance 3,192; base 37 2,836,512 -- review: "I did not run that computation, so I cannot confirm either number."
  Base-7 Gram [[4902, 798, 798], ...] -- review: diagonal 4902 "consistent". Base 10 13,986; base 100 153,999,846 -- review:
  "153,999,846 is wrong: the bracket (7/9) x 198,000,002 is not an integer." Bases 36 and 72: "the entries ... are blank in the table".
- Section 8: the Gram matrix "does not yet identify an operator whose spectrum corresponds to the Riemann zeta zeros" -- review: correct.
- Review's summary: verified A, Ax, 222, A^T A, eigenvalues, Lemma 45 for this seed; "partly verified" 13986 via lambda_perp; "failed"
  base 100; base 7 and base 37 "unverified". Next step proposed: recompute base 7 from its six arrangements.

Re-run: `math/theorems/pasted_lemma43_45_gram_review_audit_2026_12_14.py`.
