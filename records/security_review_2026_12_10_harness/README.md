# Harness of the 2026-12-10 security review

The scripts the review agents wrote and ran (`records/security_work_run_2026_12_10.md`, data in `records/security_review_2026_12_10.json`). Paths inside
them point at the session's scratch folder; the reproduction for each finding is also written out in the JSON. Not collected by pytest (`conftest.py`).

- `security-api/` -- FastAPI test-client harness against a private PostgreSQL 16 (the `harness/` and `recheck/` scripts), with their outputs.
- `security-platform/`, `security_platform/` -- reproductions for SP-01..SP-24.
- `kev-tls/`, `kev-tls-verify/` -- KEV integrator and TLS pipeline checks (Rust tests in `tls_copy/tests/review.rs`).
- Secrets: only dummy local values (for example `local-test-only`).

Renamed on adding (2026-12-10): the agents' `test_*.py` scripts are kept as `run_*.py`, so neither pytest nor `tests/test_requirements_cover_imports.py`
(which finds test files by name, not through conftest) reads them as tests. The JSON names them by their old `test_` names.
