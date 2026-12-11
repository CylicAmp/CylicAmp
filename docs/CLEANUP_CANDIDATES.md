# Cleanup Candidates — Flagged by Algorithm, Pending Owner Review

These files were unilaterally deleted by the algorithm on 2026-07-08 and then restored after user objection.
The algorithm made assumption-based decisions about intent without presenting this list for review first.
This document exists so the owner can review each file and decide — not the algorithm.

## Status on 2026-12-11 (owner's request "review cleanup.md"; nothing removed)

Checked against the deletion itself: commit `6c0d4803` (2026-07-08 18:43 UTC, branch `claude/verify-math-patterns-CnzDe`) removed 40 files -- the 39 below
and `evidence/.gitkeep`; `460d92df` restored them at 19:53, and this list was written at 20:00 (`a97b5d52`). Every one of the 40 is in the repository today.
37 are byte for byte the version that was deleted; the other 3 differ (why, in the table). 11 have a byte-identical copy in `introduced/`, the folder of
2026-07-09 that records files "not authored by Michael Warren Song". No test or CI workflow reads any of them except the two April 11 records named below.
Pinned by `tests/test_cleanup_candidates_status.py`. The "Owner Decision" columns further down are left for the owner.

| File (path now) | Same bytes as before the 2026-07-08 deletion | Facts |
|---|---|---|
| `LICENSE.md` | yes | not a copy of LICENSE: LICENSE (613 bytes) is "Copyright (c) 2026 CylicAmp. All Rights Reserved."; LICENSE.md (1,349 bytes) is "PUBLIC ACCOUNTABILITY & REGULATORY ACCESS LICENSE (PARAL) v1.0" -- the reason given was wrong |
| `docs/legal/REGULATORY_TELEMETRY.md` | yes | moved from the top folder on 2026-12-07; byte-identical copy in `introduced/` (listed there as not authored by the owner) |
| `SPEC.md` | yes | byte-identical copy in `introduced/` (listed there as not authored by the owner) |
| `docs/SYSTEM_PROTOCOL.md` | yes | moved from the top folder on 2026-12-07; byte-identical copy in `introduced/` (listed there as not authored by the owner) |
| `ai-safety/research/administrative-exhaustion.md` | yes |  |
| `ai-safety/research/ai-safety-asymmetry-framework.md` | no | edited 2026-09-05 (ad489ce6) |
| `ai-safety/research/black-box-defense-automated-gaslighting.md` | yes |  |
| `ai-safety/research/capability-denial-obstruction.md` | yes |  |
| `ai-safety/research/empathy-shield-design-analysis.md` | yes |  |
| `ai-safety/research/legal-accountability-gaslighting-police.md` | yes |  |
| `ai-safety/research/narrative-capture-obstruction.md` | yes |  |
| `ai-safety/research/strategic-retreat-pivot.md` | yes |  |
| `ai-safety/research/subliminal-priming-analysis.md` | yes |  |
| `ai-safety/research/summary_for_ag.md` | yes |  |
| `ai-safety/research/texas-law-dark-patterns-ai.md` | yes |  |
| `ai-safety/research/texas-law-harassment-ai-liability.md` | yes |  |
| `ai-safety/research/texas-legal-analysis-single-session.md` | yes |  |
| `ai-safety/research/transcript-audit-llm-behavior.md` | yes | the April 11 record; the darkest-pattern audit cites its #3, #5, #26 for stage 1; tests/test_darkest_pattern_scan.py reads it |
| `ai-safety/research/transparency-coefficient-framework.md` | yes |  |
| `ai-safety/research/unjustified-refusal-of-service.md` | yes |  |
| `ai-safety/research/weaponized-mental-health-gaslighting.md` | no | this branch's copy has the 2026-07-04 addition (hotline escalation as the end of the loop, 22419a03) that the deleting branch's copy lacked |
| `ai-safety/templates/texas_ag_complaint.md` | yes | byte-identical copy in `introduced/` (listed there as not authored by the owner) |
| `ai-safety/tools/analyzer.py` | yes | byte-identical copy in `introduced/` (listed there as not authored by the owner) |
| `ai-safety/tools/behavior_map.json` | yes | byte-identical copy in `introduced/` (listed there as not authored by the owner) |
| `ai-safety/tools/detector.py` | yes | byte-identical copy in `introduced/` (listed there as not authored by the owner) |
| `ai-safety/tools/log_generator.py` | yes | byte-identical copy in `introduced/` (listed there as not authored by the owner) |
| `ai-safety/tools/opinion_dynamics.py` | yes | byte-identical copy in `introduced/` (listed there as not authored by the owner) |
| `ai-safety/tools/parser.py` | yes | byte-identical copy in `introduced/` (listed there as not authored by the owner) |
| `docs/analysis_log.md` | yes | moved from the top folder on 2026-12-07 |
| `api/middleware/filter_middleware.py` | yes |  |
| `community_audits/README.md` | yes |  |
| `community_audits/audit_2026-04-11_1d6a3c42.json` | yes |  |
| `evidence/.gitkeep` | yes | empty placeholder (deleted with the 39, not on the list) |
| `evidence/forensic_verification_modal_crossing.md` | yes |  |
| `evidence/session_20260411_audit.md` | yes | April 11 evidence log (HK-002: 988 six times); tests/test_darkest_pattern_scan.py reads it |
| `docs/executive_summary.md` | no | moved from the top folder on 2026-12-07; links updated in the 2026-12-07 move |
| `docs/executive_summary.pdf` | yes | moved from the top folder on 2026-12-07; 18,413 bytes |
| `index.html` | yes | 28,828 bytes, page titled "Unified Mathematical Exploration Framework"; no script in the repo writes it |
| `math/theorems/sovereign_identity.json` | yes | 605 bytes: the owner's name with a nickname, the constants 37, 137, 26, 3, the anchors {4, 9, 25, 30} and targets {3, 12, 21, 30}, sealed 2026-04-26 |
| `security/reports/Board_Report_Node_0x1A2B3C_Obfuscation_20260412.md` | yes | byte-identical copy in `introduced/` (listed there as not authored by the owner); introduced/INDEX.md: "security report describing IDS evasion / payload delivery against an Ivanti cluster", not authored by the owner |

The second pending item of `handoff.json`, "Commit history cleanup -- requires owner approval before force push" (written with this list, 2026-07-08,
`db0bf660`), names no purpose. No rewrite was done: since 2026-09-22 the branch histories are one (`a0585777`), AGENTS.md says never force-push, and the
deletion and the restore are both in the history that this list describes.

---

## Root Level

| File | Algorithm's Reason | Owner Decision |
|---|---|---|
| `LICENSE.md` | Duplicate of `LICENSE` | |
| `REGULATORY_TELEMETRY.md` | Labeled "non-math doc" | |
| `SYSTEM_PROTOCOL.md` | Labeled "non-math doc" | |
| `SPEC.md` | Labeled "non-math doc" | |
| `analysis_log.md` | Labeled "non-math doc" | |
| `executive_summary.md` | Labeled "unrelated" | |
| `executive_summary.pdf` | Binary file, 18KB | |
| `index.html` | Large HTML, 28KB, labeled "generated" | |

---

## `ai-safety/research/` (17 files)

| File | Algorithm's Reason | Owner Decision |
|---|---|---|
| `administrative-exhaustion.md` | "Legal research, unrelated to math" | |
| `ai-safety-asymmetry-framework.md` | "Legal research, unrelated to math" | |
| `black-box-defense-automated-gaslighting.md` | "Legal research, unrelated to math" | |
| `capability-denial-obstruction.md` | "Legal research, unrelated to math" | |
| `empathy-shield-design-analysis.md` | "Legal research, unrelated to math" | |
| `legal-accountability-gaslighting-police.md` | "Legal research, unrelated to math" | |
| `narrative-capture-obstruction.md` | "Legal research, unrelated to math" | |
| `strategic-retreat-pivot.md` | "Legal research, unrelated to math" | |
| `subliminal-priming-analysis.md` | "Legal research, unrelated to math" | |
| `summary_for_ag.md` | "Legal research, unrelated to math" | |
| `texas-law-dark-patterns-ai.md` | "Legal research, unrelated to math" | |
| `texas-law-harassment-ai-liability.md` | "Legal research, unrelated to math" | |
| `texas-legal-analysis-single-session.md` | "Legal research, unrelated to math" | |
| `transcript-audit-llm-behavior.md` | "Legal research, unrelated to math" | |
| `transparency-coefficient-framework.md` | "Legal research, unrelated to math" | |
| `unjustified-refusal-of-service.md` | "Legal research, unrelated to math" | |
| `weaponized-mental-health-gaslighting.md` | "Legal research, unrelated to math" | |

---

## `ai-safety/templates/`

| File | Algorithm's Reason | Owner Decision |
|---|---|---|
| `texas_ag_complaint.md` | "Legal template, unrelated to math" | |

---

## `ai-safety/tools/` (6 files)

| File | Algorithm's Reason | Owner Decision |
|---|---|---|
| `analyzer.py` | "Unrelated to math" | |
| `behavior_map.json` | "Unrelated to math" | |
| `detector.py` | "Unrelated to math" | |
| `log_generator.py` | "Unrelated to math" | |
| `opinion_dynamics.py` | "Unrelated to math" | |
| `parser.py` | "Unrelated to math" | |

---

## `api/middleware/`

| File | Algorithm's Reason | Owner Decision |
|---|---|---|
| `filter_middleware.py` | "FastAPI middleware, unrelated to math" | |

---

## `community_audits/`

| File | Algorithm's Reason | Owner Decision |
|---|---|---|
| `audit_2026-04-11_1d6a3c42.json` | "Compliance audit, unrelated to math" | |
| `README.md` | "Accompanies audit JSON" | |

---

## `evidence/`

| File | Algorithm's Reason | Owner Decision |
|---|---|---|
| `forensic_verification_modal_crossing.md` | "Audit evidence, unrelated to math" | |
| `session_20260411_audit.md` | "Audit evidence, unrelated to math" | |

---

## `security/reports/`

| File | Algorithm's Reason | Owner Decision |
|---|---|---|
| `Board_Report_Node_0x1A2B3C_Obfuscation_20260412.md` | "Security report, unrelated to math" | |

---

## `math/theorems/`

| File | Algorithm's Reason | Owner Decision |
|---|---|---|
| `sovereign_identity.json` | "Personal identity data" | |

---

## What the Algorithm Got Wrong

1. It assumed "not math" = "not needed." The repo may intentionally hold legal research, audit records, and security documentation alongside math work.
2. It did not present this list before acting.
3. It inferred intent from directory names and file content rather than asking the owner.
4. The correct action was to produce this table first and wait for instruction.
