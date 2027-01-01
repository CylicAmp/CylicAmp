# Egor v0.27 — DUCK: examine the mechanism without requiring motive

## Purpose / scope

This release responds to the S8 evidence-audit bottleneck: the question *"can we prove intent?"* must not function as a veto against investigating observed practices, plausible causal pathways, or appropriate interventions. This is a **hypothesis graph**, not proof that any identified provider is deceiving users or violating a statute.

Three unrelated meanings must be kept separate:

1. The **duck test** (`if it behaves like a duck...`) is a heuristic about *observable characteristics*, not a statute or proof of subjective intent.
2. **Actual U.S. duck/waterfowl laws** are conservation statutes with specific prohibited conduct and funding provisions. They **do not regulate consumer privacy notices**.
3. **FTC consumer-protection standards** may examine objectively misleading material statements, omissions, or practices; separate unfairness tests have specific injury elements. The law and available evidence must be applied case by case. Intent sometimes matters under some legal claims, defenses, or penalties; do not make a universal claim that it never matters.

## Protocol: D-U-C-K

- **D / Decompose:** convert a supplied thesis into atomic objects: actor, action, resource, interface, transaction, receiver, harm, claimed mechanism.
- **U / Unbundle:** for each link, record whether it is a legal text, source-reported observation, mathematical derivation, proposed mechanism or not established. Do not collapse these grades.
- **C / Compare:** run distinct hypothesis routes, interventions and counterexamples, and identify whether one control eliminates every hypothesized pathway.
- **K / Keep:** preserve unknown causal edges, absent outcomes, counterexamples, sources, controls and distinction between behavior and motive.

## The waterfowl regulatory example

Consider two separate risk mechanisms:

`commercial take -> unlawful take -> interstate trade -> population pressure`

`wetland drainage -> habitat loss -> population pressure`

Those arrows are a **simplified conceptual model**, not a measured historical causal attribution.

The Lacey Act of 1900 constrained interstate commerce in wildlife illegally killed under state law: it is an upstream/downstream *trade bottleneck*, not a complete habitat solution. The 1918 Migratory Bird Treaty Act, implementing relevant international treaties, regulates taking of protected migratory birds through prohibitions and authorizations. Federal Duck Stamps (1934) channel conservation revenue into habitat protection, a *resource repair* mechanism rather than a direct prohibition. Modernized authorized e-stamps under the Duck Stamp Modernization Act of 2023 change the compliance interface; this legislation **was enacted December 19, 2023**, not merely proposed. Sources:

- USFWS Lacey historical account: https://www.fws.gov/story/2000-05/nation-marks-lacey-act-centennial
- USFWS Migratory Bird Hunting Regulations: https://www.fws.gov/law/migratory-bird-hunting-regulations
- USFWS Duck Stamp funding, 98% and >6 million acres: https://www.fws.gov/program/federal-duck-stamp
- Federal Duck Stamp Act: https://www.fws.gov/law/migratory-bird-hunting-and-conservation-stamp-act
- Public Law 118-25: https://www.govinfo.gov/content/pkg/PLAW-118publ25/html/PLAW-118publ25.htm
- Missouri v. Holland: https://www.law.cornell.edu/supremecourt/text/252/416

The user's original report includes the strong assertion that the original Lacey Act **"effectively dismantled commercial market hunting"**. The Act targeted interstate transport and wildlife trafficking; the specific quantitative attribution to *dismantling* requires independent historical evidence and should not be mechanically inferred from the statutory text.

The user's report also attributes early hunting-driven declines partly to 1930s Dust Bowl habitat loss. The historical processes overlap, but the Dust Bowl is chronologically later than many late-19th-century declines. This must not be flattened into a single dated cause.

## Apply the mechanism approach to notice-and-choice

**Reported measurements** (different variables from a finite 2018 experiment):

- About 74% selected a quick-join privacy-policy option.
- About 98% failed to notice implanted terms-of-service clauses.

Source: https://www.tandfonline.com/doi/abs/10.1080/1369118x.2018.1486870

These marginals alone do not prove that skipping one document caused failure to recognize clauses in another. For events A and B:

`max(0,P(A)+P(B)-1) <= P(A&B) <= min(P(A),P(B))`

With `P(A)=0.74`, `P(B)=0.98`, the joint probability is bounded by `[0.72,0.74]`, and covariance by `[-0.0052,0.0148]`. Both positive and negative signs remain possible. **Unknown joint behavior is not a defense of any specific practice; it is a missing edge that should be investigated.**

The v27 *illustrative* structural graph contains two paths ending in `data_processed`:

```text
 enroll -> notice_shown -> reading_cost -> notice_skipped
           -> material_term_missed -> accept_terms -> data_processed

 enroll -> default_setting -> data_processed
```

Every graph arrow records an evidence status. The graph **does not assert** that any named platform actually operates either path. In particular `data_processed` alone is not a demonstrated privacy harm.

### Exact graph result (conditional on this graph)

There are exactly **two modeled paths** from enrollment to processing. A control on `reading_cost -> notice_skipped` alone does not remove the default-setting path; a consent gate alone does not remove it either. Among the three designated hypothetical intervention edges, **minimum actionable cuts have size 2**. They are:

```text
{reading_cost -> notice_skipped, default_setting -> data_processed}
{accept_terms -> data_processed, default_setting -> data_processed}
```

These are mathematical graph cuts, NOT findings that either control is sufficient or effective in practice. The model can be wrong or incomplete, and a real implementation can have other paths.

### More discriminating research plan

The current question must be **which behavioral edge is supported?** rather than stopping at motive. Examples:

1. Audit what an interface says, default settings, and actual traceable processing before and after an explicit choice, using authorization and applicable privacy constraints.
2. Randomize presentation among materially equivalent terms and measure recognition and chosen settings, keeping the underlying processing rules fixed.
3. Compare the effects of shortening text versus gating data flows; if processing continues independent of disclosure, a text-only reform may not address that separate mechanism.
4. Pre-register counterexamples (for example, comprehension improves without any change in processing), and retain failures.

FTC Deception Policy / guidance: https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business

FTC Unfairness Policy: https://www.ftc.gov/legal-library/browse/ftc-policy-statement-unfairness

FTC Dark Patterns report: https://www.ftc.gov/reports/bringing-dark-patterns-light

The standards of legal liability must be evaluated on their own elements; the heuristic duck test does not replace them.

## Reproducible evidence / novelty

- 11 claims atomized (waterfowl and notice-and-choice).
- 12 proposed or not-established causal edges examined through 36 generated follow-up tasks, **all explicitly TEST_PLAN_NOT_EXECUTED**. They are research plans, not completed experiments.
- 2 modeled privacy-risk paths; two minimal actionable cut sets, each containing 2 edges.
- Full v27 test suite contains 20 new tests, checking deterministic scheduling, graph cuts, alternative paths, interpretation of marginals, and refusal to infer motive or legal guilt.
- The graph-cut calculation is established graph theory, new only as a feature of the Igor framework, **not a novel mathematical theorem**.
- The source figures `98%` for Duck Stamp conservation allocation and `98%` in NameDrop are unrelated percentages with different denominators; numerical matching offers no causal connection.
