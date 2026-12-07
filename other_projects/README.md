# other_projects/

Work in this repository that is not mathematics, moved from the top folder on 2026-12-07.

- `security_platform/`: the canvas security scanner (`canvas_security.py`, `canvas_siem.py`, `canvas_telemetry.py`), its XML
  parsers, its three test files and its `Dockerfile`. The tests run with the rest: `python3 -m pytest other_projects/security_platform`.
  Build the image from that folder: `docker build other_projects/security_platform`.
- `kev_integrator/`, `llm_eval/`, `tls_pipeline/`: stand-alone tools.

More non-mathematical folders stay in the top folder because other code imports them: `ai-safety/`, `algorithms/`, `api/`,
`forensic/`, `security/`, `vault/`, `baserate/`, `community_audits/`.

