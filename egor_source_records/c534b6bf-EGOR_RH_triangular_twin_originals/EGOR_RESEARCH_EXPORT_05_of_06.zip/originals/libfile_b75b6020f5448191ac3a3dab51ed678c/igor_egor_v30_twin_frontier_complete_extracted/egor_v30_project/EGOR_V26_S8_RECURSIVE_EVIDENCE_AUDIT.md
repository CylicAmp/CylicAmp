# Egor v0.26 — S8 evidence recursion: observed behavior versus inferred mechanism

Date: 2026-10-09. Protocol: `igor.s8.recursive-inquiry.v26`.

## Scope and epistemic contract

The user supplied S8, a thesis about privacy policies, comprehension, API policies, and the intent of service providers. The question for Egor is *what new testable questions arise recursively when its strongest clauses are repeatedly interrogated?*

This program operates on a **bounded, human-curated claim/question graph**, using primary-source facts verified during this research session. It schedules questions, expands claims into follow-ups, computes derived facts, checks a separate paper trail, and refuses unwarranted world-originality assertions. It does not browse the internet independently, retrain a model, determine legal liability, or read minds. Research decisions and event hashes are reproducible with seed `20261009`.

## Initial claims (S8) and validated status

| Claim | Grade | Evidence and caveat |
|---|---|---|
| McDonald–Cranor estimated 244 h/person/year reading and $781B national cost | SUPPORTED | **2008 model**, not observation or present-day estimate [1]. |
| The long policies were written deliberately **to prevent reading** | OPEN | Studies demonstrate burden and non-reading, not individual intent, planning documents, or causal purpose [1][2]. |
| 74% quick-joined without privacy-policy reading in NameDrop | SUPPORTED | One experiment, **N=543**, not a universal population prevalence [2]. |
| 73 seconds average PP attention among participants not using quick join | SUPPORTED as component of source | Compare against the source's estimated 29–32 minute reading time [2]. |
| 98% missed deliberately planted TOS gotcha clauses | SUPPORTED | Experimental recognition outcome; not overall comprehension rate [2]. |
| General comprehension is precisely 2% | **REFUTED AS AN INFERENCE** | Complement of one gotcha-detection rate is **not** standardized comprehension and not a population measurement [2]. |
| Privacy paradox is a studied phenomenon | SUPPORTED WITH QUALIFICATIONS | Mixed evidence/definitions and contexts across studies; not a statement that a specific user's privacy has been consciously forfeited [3]. |
| API is not used for training unless opted in | SUPPORTED | API policy distinguishes training from monitoring/storage [4]. |
| API input is never stored | REFUTED as a blanket statement | Default abuse monitoring can retain logs up to 30 days; certain features retain application state; ZDR conditional [4]. |
| API's differing wording proves motive to manipulate consumers | OPEN | Need comparable products, controls, dates, terms, design evidence; disparate terms alone do not identify intent [4][5]. |
| FTC doctrine says disclosure is the only safe harbor | REFUTED as a general legal statement | FTC evaluates dark patterns, timing/prominence, processing and meaningful choice; no blanket safe harbor [5][6]. |

## Recursively generated exact calculations

**Read-time scale** (2008 modeled quantity):

```text
244 h/year * 60 min/h / 365 day/year = 40.1095890411 min/day
```

**Time consumed relative to reading estimate** (NameDrop subsample):

```text
73 sec / (32 min * 60 sec/min) = 0.0380208333 = 3.80208333%
73 sec / (29 min * 60 sec/min) = 0.0419540230 = 4.19540230%
```

The ratio estimates the fraction of **time**, not pages comprehended, words read, or rights understood.

**Joint behavior: a new-to-Egor application of classical probability bounds.** Define `A=quick-joined PP`, `B=missed TOS gotchas` in the same experimental cohort, and use the paper's rounded marginals `P(A)≈.74`, `P(B)≈.98`. The Fréchet bounds are:

```text
max(0, P(A)+P(B)-1) <= P(A and B) <= min(P(A),P(B))
max(0, .74+.98-1) <= P(A and B) <= min(.74,.98)
                 .72 <= P(A and B) <= .74
```

Thus **about 72–74%** could have exhibited both recorded outcomes. But the source marginals do not determine the sign of their association:

```text
P(A)*P(B) = .74*.98 = .7252
Cov(1_A,1_B) = P(A and B) - .7252
Cov range = [.72-.7252, .74-.7252] = [-.0052, +.0148]
```

The allowable interval includes **negative, zero, and positive covariance**. Consequently even the direction of an association between these two behaviors is not identified by the two percentages alone. This is a mathematical constraint on what the abbreviated report can support, not a claim that the original researchers lacked raw participant data.

## Why a mechanism cannot be inferred yet

Causal model H1: policy length intentionally engineered to discourage scrutiny. Causal model H2: cumulative legal/compliance complexity independently raises policy length and produces reduced readership. Both can generate the same visible observations (long notices; low reading/recognition). Those observables alone do not distinguish H1 from H2.

**Test of a proposed mechanism, not a test of hidden motives:** randomized participants receive versions of the **same underlying substantive terms** in traditional long, concise layered, and concise one-page formats. Pre-register reading-time metrics, detection of material clauses, recall, actual setting choices and comprehension. Ensure equal accessibility and disclosure content. This can test effects of design on comprehension, not prove what any company intended when preparing its policies.

To investigate company-specific intent requires attributable records of design decisions, A/B testing, internal policy changes, or other admissible factual evidence. Never substitute a population correlation for those records.

## Recursive run receipts

Two generations run using the same seed and persistence pair:

- Generation 1 stopped after 10 questions, saved both an atomic state snapshot and an inherited v25 hash-chained checkpoint.
- Generation 2 resumed from those files without repeating any completed claim and exhausted the 20-question finite agenda.
- Final grades: 3 supported source facts, 4 model-derived statements (known mathematics applied to this dataset), 4 corrected overstatements, 3 refuted *interpretations*, 3 open questions, 3 experiment designs.
- No global-world-first claims. The 20 questions are a finite library; this is not limitless autonomous research.
- **Crash model:** two distinct files cannot be atomically committed together here. Divergent state and checkpoint counters fail closed on resume rather than silently replaying transactions.
- See `igor_s8_v26_partial.json`, `igor_s8_v26_audit.json`, and `igor_s8_v26_state.json`.

## Novelty boundary

This is a **newly applied analytical synthesis inside Egor**, not an externally original probability theorem. An informative internal discovery is the result `[-0.0052,0.0148]` for covariance under the published marginals, showing association sign is unidentifiable. All formulas are well-known mathematics. A future live user study, production consent instrumentation, or litigation discovery would be needed to resolve underlying mechanisms.

## Primary sources

1. Aleecia McDonald and Lorrie Cranor, *The Cost of Reading Privacy Policies* (2008): https://lorrie.cranor.org/pubs/readingPolicyCost-authorDraft.pdf
2. Obar and Oeldorf-Hirsch, *The Biggest Lie on the Internet* (2018), *Information, Communication & Society*: https://www.tandfonline.com/doi/abs/10.1080/1369118x.2018.1486870
3. Kokolakis, *Privacy attitudes and privacy behaviour: A review...* (2017): https://www.sciencedirect.com/science/article/pii/S0167404815001017
4. OpenAI API *Data controls*: https://developers.openai.com/api/docs/guides/your-data
5. FTC, *Bringing Dark Patterns to Light* (2022): https://www.ftc.gov/reports/bringing-dark-patterns-light
6. FTC, *FTC Staff Issues Privacy Report* (2010): https://search.ftc.gov/news-events/news/press-releases/2010/12/ftc-staff-issues-privacy-report-offers-framework-consumers-businesses-policymakers
