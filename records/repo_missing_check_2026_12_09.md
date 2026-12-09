# Repository check: what is named but absent, what is stale

Tracked files: 2189 (1639 Python)

## 1. File references that resolve to nothing

- renamed or moved (the file exists under a new path): 2 references in 2 documents
  - ai-safety/research/empathy-shield-design-analysis.md: core/detector.py -> introduced/detector.py
  - ai-safety/research/subliminal-priming-analysis.md: core/analyzer.py -> introduced/analyzer.py
- never on any branch, named by repository documents: 95 references in 23 documents
  - .claude/skills/dangling-cite/SKILL.md: math/theorems/theorem_500_x.py
  - .claude/skills/k8s-scrape/SKILL.md: config.yaml, deploy.yaml, podmonitor.yaml, prom.yaml
  - .claude/skills/owner-record/SKILL.md: igor_langton_mask_v18.py, index.json, messages.json, owner_work/messages/2026-10-12.txt
  - .claude/skills/shader-de/SKILL.md: de_module.py
  - CLAUDE.md: f.py
  - README.md: my_transcript.md
  - algorithms/g5_sovereign_kernel/README.md: docs/D7_DUAL_HARMONIC_MATH.md
  - cylicamp/FRAMEWORK_MAP.md: FRAMEWORK_MASTER_REFERENCE.md, dr_preserving_doubling.py, jacobi_fields.py, lattice_digital_root.py, nine_constant_system.py, pairs_81_analysis.py, pattern_transform.py, tensors_curvature.py, vibration_grid_9x9.py
  - docs/AI_INCIDENT_RECORD.md: my_transcript.md
  - notes/bootstrap_owners_abc.md: benchmarks.py
  - records/INDEX_OF_RECORDS_2026_12_05.md: ..._2026_11_22.txt, ..._2026_11_28.txt, ..._v2_audit_2026_11_28.py, _2026_11_19.txt, index.json, messages.json, owner_work/README.md, records/repo_missing_check_2026_12_09.md, records/script_sweep_2026_12_09.json
  - records/MISSING_AND_OPEN_2026_12_09.md: 04_Matrix_Engine/test_ultimate_matrix_repair.py, EGOR_NUMBER_FLOW_2026-11-13.py, FRAMEWORK_MASTER_REFERENCE.md, HANDOFF_EXTENSION_RESULTS.json, audit_historical_tables.py, benchmarks.py, docs/D7_DUAL_HARMONIC_MATH.md, dr_preserving_doubling.py, harvest_angular37.py, jacobi_fields.py ...
  - records/collatz_langton_index_2026_10_14.md: 2026-10-06.txt, 2026-10-07.txt, 2026-10-08.txt, 2026-10-12.txt, egor_v18.py, igor_langton_mask_v18.py, owner_words_2026-09-06_to_2026-10-03.txt, owner_work/messages.json, owner_work/messages/2026-10-06.txt, owner_work/messages/2026-10-14.txt ...
  - records/mws_yses1_factcheck_2026_10_17.md: 7Ekenworthy/papers/2020MNRAS.492..431B.pdf
  - records/session_status/NEXT_SESSION.md: _2026_10_13.py, tests/test_owner_record.py
  - security/api/PROOF_OF_WORK.md: response.json
  - security/api/README.md: test_auth.py
  - security/reports/Board_Report_Node_0x1A2B3C_Obfuscation_20260412.md: Board_Report_Node_0x1A2B3C_Obfuscation_20260412.pdf, compile_executive_summary.sh
  - tools/claude_share_indexing_finding.md: robots.txt
  - vault/audit/activation_search_report.md: audio_generation/kimi.plugin.json, browser_guard.py, image_generation/kimi.plugin.json, kimi-widget/references/icons/manifest.json, preferences_schema.json, routing-tables.md, scholar/kimi.plugin.json, sec_edgar/kimi.plugin.json, social.json, status.json ...
  - vault/audit/environment_scan_report_analysis.md: browser_guard.py, project-cdp-proxy.py
  - vault/audit/kimi_friction_pattern_report.md: browser_guard.py, kernel_server.py
  - vault/audit/kimi_new_session_response.md: browser_guard.py, kernel_server.py
- named inside as-given pastes, research notes and records (other tools' workspaces): 109 distinct names in 21 documents

## 2. Theorem numbers cited with no theorem file

```
numbered theorem files present : 296  (range 58-435)
distinct T-numbers cited       : 266
cited with no file             : 46  (17% of citations)

  73 79 81 82 83 84 382 383 384 385 386 387 388 389 390 391 392 393 394 395 396 397 398 399 400 401 402 403 404 405 406 407 408 409 410 411 412 413 414 415 416 417 418 419 420 421

```

## 3. Python files that do not compile: 0 []

## 4. Indexes

- INDEX.md header: `# Corpus index — 1344 files`; INDEX_ALL.md header: `352 numbered files, 345 distinct numbers, across 19 branches.`; tracked files in the indexed folders: 1364

## 5. origin/main against this branch

- commits on origin/main that this branch lacks: 0; on this branch that main lacks: 353

## 6. Records dated 2026-11-20 or later not named in INDEX_OF_RECORDS: 2

  - records/INDEX_OF_RECORDS_2026_12_05.md
  - records/source_check_flag_claims_2026_12_05.json

## 7. Script sweep: 1537 scripts, timeout 45 s: {'error': 16, 'ok': 1400, 'ImportError': 29, 'ModuleNotFoundError': 22, 'timeout': 37, 'AssertionError': 2, 'TypeError': 1, 'IndexError': 29, 'ValueError': 1}

- timeout: 37
- ImportError: 29
- IndexError: 29
- ModuleNotFoundError: 22
- error: 16
- AssertionError: 2
- TypeError: 1
- ValueError: 1
