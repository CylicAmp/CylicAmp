# RFS-1 reference specification — engineering indicators, draft 0.1

**Status:** proposed audit framework, not enacted law, not a strict-liability determination.

Each predicate returns `PASS`, `FAIL` (technical indicator), `INDETERMINATE`, or `CONFLICT` (P7 only).
A positive technical finding is not automatically an FTC Act violation, a civil offense, a statutory presumption, or an enforceable burden shift. The controls and thresholds are demonstration defaults pending calibration and legal mapping.

**C1, motive:** the operator predicates depend on observed acts, settings, consent records and outcomes; motive is not an input. Certain legal actions can still require specific mental-state elements.
**C2, artifacts:** each predicate specifies expected artifact classes; lack of them yields `INDETERMINATE`, not innocence or breach.
**C3, boundaries:** event timestamps and policy versions matter. Static configurations can identify risks, but violation claims must connect configuration to reachable relevant conduct, actual storage, or covered outcomes.
**C4, corroboration:** a `FAIL` requires at least two *declared* artifact classes. Independence/authenticity must be verified through custody, signing or other means external to the demonstration fixtures. P7 cross-checks measured values and emits `CONFLICT` for discrepancies.
**C5, reproducibility:** canonical JSON, explicit algorithm, published vectors and deterministic hash form the basic audit receipt. Publication status and test receipt independently need confirmation.
**C6, enforcement:** burden shifting, strict liability, remedies, and agency powers require an actual governing statute/rule; this reference implementation cannot confer them.

## Primary predicates

**P1 / Scoped disclosure fidelity.** Compare observed, material, reachable behavior with *explicit, applicable public commitments*, not all private configuration keys. `FAIL` iff some authenticated observable action contradicts a versioned, scoped public commitment. Unmentioned fields without representations are a follow-up question, not automatic violation. Evidence: notice/API terms + deployed behavior + runtime traces.

**P2 / Quantified choice asymmetry.** In a matched experiment, compute costs `C = click_steps + latency_ms / latency_baseline_ms + calibrated_visual_cost_steps`; compare `C_reject/C_accept` with a policy threshold `kappa` (demo 1.5). If `C_accept=0`, the ratio is undefined and requires a separate default-choice rule. Calibrated cost must include a test identifier. Measured asymmetry triggers an engineering finding; it is not inherently proof of coercion or illegality.

**P3 / Permission and temporal lineage.** For a witnessed crossing `e`, evaluate `(timestamp, purpose, recipient, data_category)` against the authorization that was effective **at that event** (including revocations/expiry). A crossing outside any dimension triggers a technical `FAIL`. With missing evidence of authorization, output `INDETERMINATE`. Mere receipt at an unexpected service is not sufficient unless the datum, scope and actual crossing are established.

**P4 / Disparity signal, binary-outcome fixture.** Preregister one cohort contrast and effect margin `epsilon`; compute observed absolute proportion difference and two-sided Fisher exact p; require minimum *preregistered approximate design power* before a `FAIL`. `FAIL` if material and statistically significant and adequately powered. `PASS` for near parity only if a conservative simultaneous Hoeffding margin lies completely inside the prespecified effect threshold. Otherwise `INDETERMINATE`. Effect is a *disparity*, not causal identification or legal discrimination. Larger systems require multiplicity control, covariate handling, censoring, independent audit of statistical design and context-specific law. Fisher test does not adjust for confounders.

## Secondary predicates

**P5 / Public spec integrity.** Recompute local and purported published file hashes from case-file-relative files; compare with declared SHA256 digests; require confirmed publication and reported passing vector receipt. The test receipt is currently asserted, not cryptographically attested. `PASS` is restricted to this finite check.

**P6 / Retention.** `FAIL` when an observed retained datum is present beyond authorized expiry, or a verified deletion occurred after expiry. Incomplete inventory yields `INDETERMINATE`. Scope authorizations can include jurisdiction-specific exceptions in actual deployments.

**P7 / Cross-artifact consistency.** Compare the same measurement from ≥2 distinct declared artifact classes. Disagreement → `CONFLICT`, requiring investigation. Agreement → `PASS` for that comparison only. One artifact class → `INDETERMINATE`. Disagreement is NOT presumed operator guilt, nor automatic proof that the predicate is underspecified.

## Evidence manifest requirements

For every production audit, store: case ID, system and release version, control/matching design, signed acquisition timestamp, capture source, hash of raw bytes, custody transitions, redaction manifest, authorization rule and effective dates, sampling/coverage declaration, auditor procedure/version, independent review signatures, and machine-readable findings with exact artifact references. The included input fixtures are wholly synthetic and provide no evidence about real organizations.

## Separation of results and law

The duck-test heuristic (classifying a pattern of conduct) is not the U.S. Lacey Act or Migratory Bird Treaty Act. The wildlife laws supply an analogy about market controls, conduct restrictions and habitat financing; they do not create authority to assess data brokers. The FTC's deception/unfairness standards apply additional legal elements. Neither a UI asymmetry nor an observed cohort gap automatically satisfies those elements.
