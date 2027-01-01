# Egor v0.27 — Mechanism recursion / DUCK

This extension preserves the prior v0.26 project as shipped, and adds the observable-conduct / mechanism / legal-standard separation requested by the user.

- `igor_duck_mechanics_v27.py` — mechanistic inference tool, bounded simple-path enumeration, minimal cut analysis, seeded unknown-edge question generator, sourced case fixtures, safe external case loader.
- `test_igor_duck_mechanics_v27.py` — 20 new test cases for cut correctness, missing causal edges, evidence status, and reproducibility.
- `EGOR_V27_DUCK_MECHANISM_AND_INTERVENTION_THEOREM.md` — explanation, official source register and scope limitations.
- `igor_duck_v27_audit.json` — serialized reproducible output, hash.
- `egor_v27.py` — coordinator, calls the preexisting `egor_v26.verify()` and independently regenerates the v27 audit.

DUCK = Decompose, Unbundle, Compare, Keep. `Duck test` is a *behavioral heuristic*, **not** an actual statutory test. The waterfowl statutes are case studies, not laws governing online consumer agreements. This algorithm is bounded expert-system code and does not autonomously discover real-world facts or infer a legal violation.

To run the prebuilt cases:

```bash
python3 igor_duck_mechanics_v27.py --rounds 40 --seed 20261009 --output audit.json
python3 egor_v27.py
python3 -m unittest discover -q
```

To analyze a separately specified mechanism (no new code required), create `my_case.json` with the schema below:

```json
{
  "name": "example",
  "description": "Constructed hypothesis; not verified evidence",
  "start": "origin",
  "end": "outcome",
  "links": [
    {"source": "origin", "target": "mediator", "status": "PROPOSED_MECHANISM"},
    {"source": "mediator", "target": "outcome", "status": "NOT_ESTABLISHED"}
  ],
  "actionable_edges": [["mediator", "outcome"]]
}
```

Then run:

```bash
python3 igor_duck_mechanics_v27.py --case-json my_case.json --rounds 40 --output my_audit.json
```

Use statuses `LEGAL_TEXT`, `SOURCE_REPORTED`, `DERIVED_MATH`, `PROPOSED_MECHANISM`, and `NOT_ESTABLISHED`. Sources provided in cases must use a known `SOURCE` registry ID or be omitted until registered. External graphs are limited to 64 edges, 12 actionable edges, 24 controls and 2,000 simple paths. Reachability and minimum cuts are **conditional on those edges existing**.

`--rounds` is an upper bound. Default case fixtures have only 36 unanswered edge-stage questions; it stops on exhaustion. Those generated question *plans* do not constitute external experiments or model retraining.

## RFS-1 implementation — seven independent technical predicates

The user-submitted Rotation Forensics Standard is implemented as **engineering audit indicators, not automatically legally binding predicates**. The addition `igor_rfs1_v27.py` evaluates P1–P7 with four outcomes: `PASS`, `FAIL` (technical indicator), `INDETERMINATE`, and `CONFLICT`. It consumes normalized artifacts from a caller. This demonstration DOES NOT connect to a real provider, capture user data, or authenticate external logs.

- P1 compares **reachable material acts** to explicit **scoped** public commitments. It does not treat every unadvertised internal field as wrongful.
- P2 uses matching session conditions and calibrated steps/latency/visual cost. If a UI graph is provided it calculates the cheapest measured path to accept/reject with Dijkstra, rather than blindly trusting supplied click counts. Default `kappa=1.5` is a demonstration parameter, **not statutory law**.
- P3 checks a real or synthetic boundary envelope against time, purpose, recipient, data-category and event-effective authorization; unverified grants produce `INDETERMINATE`.
- P4 computes two-sided Fisher exact p and predeclared effect and approximate design-power thresholds for one **binary** cohort comparison; rates are not causal proofs, and unadjusted comparisons cannot establish unlawful discrimination. A conservative simultaneous Hoeffding bound is used to demonstrate near-parity when possible.
- P5 checks *actual on-disk* hashes for a purported public/local specification and an asserted vector-receipt flag. Separate external confirmation of publication and receipt authenticity remains necessary.
- P6 distinguishes present-after-authorization-expiry and late deletion, with explicit timestamps.
- P7 returns `CONFLICT` when artifacts disagree; disagreement neither means operator guilt nor proves the standard itself wrong.

**Fixture outputs** (all data synthetic; no live provider audited):

| Case | PASS | FAIL | INDETERMINATE | CONFLICT |
|------|-----:|-----:|--------------:|---------:|
| breach_synthetic | 1 | 5 | 0 | 1 |
| compliant_synthetic | 7 | 0 | 0 | 0 |
| unknown_synthetic | 0 | 0 | 7 | 0 |

Execute:

```bash
python3 igor_rfs1_v27.py --case rfs1_vectors/breach_synthetic.json --out my_report.json
python3 -m unittest -q test_igor_rfs1_v27.py
python3 egor_v27.py
python3 -m unittest discover -q
```

See `rfs1_vectors/spec_public.md` for full formal predicates and evidence-manifest requirements, `igor_rfs1_v27_summary.json` for signed-content-style SHA256 reproducibility digests (ordinary hashes, **not digital signatures**) and three saved `igor_rfs1_v27_*_audit.json` reports. Predicates are finite algorithms; overall lawful/unlawful classification remains outside their scope. The reference demonstrates classification and does **not** execute OS-level artifact collection or provider penetration testing.
