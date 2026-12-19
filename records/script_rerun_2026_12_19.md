# Script re-run, 2026-12-19: the 54 scripts the 2026-12-09 sweep left unrun for an install, a package path or git history

The 2026-12-09 sweep (`records/script_sweep_2026_12_09.md`) listed four groups of scripts that did not run, and none of them
had a fault of its own: 29 "environment", 9 "optional package", 14 "run as a module or from another folder", 2 "needs git
history". On 2026-12-18 one of them (experiments/sofia_search.py) was reported as "needs gmpy2, which is not installed here"
with no install tried. All 54 are run here, with whatever each one needed.

Installed for this (pip, one command each): gmpy2 2.3.2, torch 2.16.0+cpu (CPU wheel), skyfield 1.55, uvicorn 0.54.0, fastapi,
anthropic 2.23.0, playwright (Python), scikit-learn. Downloaded: the JPL kernel de440s.bsp (32,726,016 bytes,
naif.jpl.nasa.gov) for the two skyfield tools. PIL, pandas and cryptography, the cause of the "environment" group on 12-09,
import cleanly now (PIL 13.0.0, pandas 3.0.5, cryptography 50.0.1).

Result: 53 of 54 run to the end. 1 (experiments/verbalized_sampler.py) runs up to its Claude API call and stops at
authentication: no Claude API key is in this environment.

Each line: status | script | how it was run | what it gave.

## environment (29)

- ran | ai-safety/tools/opinion_dynamics.py | as a file | clean, 7.5 s
- ran | cylicamp/dashboard.py | `python3 -m cylicamp.dashboard` | clean once its G5 import was pointed at the 04-14 solver (fixes below)
- ran | cylicamp/diff_geometry.py | as a file | clean
- ran | cylicamp/security_ml_framework.py | `python3 -m`, after `pip install scikit-learn` | clean
- ran | cylicamp/soft_governor_loss.py | as a file | clean
- ran | cylicamp/x_bot_detector.py | as a file | clean
- ran | experiments/chladni.py | as a file | clean
- ran | experiments/cyclicamp_engine.py | as a file | clean
- ran | experiments/entropy_replicator_v2.py | as a file, no time limit | clean, 9 min 8 s (longer than the sweep's limit, not a fault)
- ran | experiments/math_excellence_framework.py | as a file | clean
- ran | forensic/audits/pok_v1_supplied_audit_2026_10_05.py | as a file | clean
- ran | introduced/opinion_dynamics.py | as a file | clean
- ran | math/differential-geometry/tensors_riemann_parallel_transport.py | as a file | clean
- ran | math/lemmas/ladder_loops_squares.py | as a file | clean
- ran | math/lemmas/ladder_ultimate_rotation.py | as a file | clean
- ran | math/lemmas/prime_row_ultimate_rotation.py | as a file | clean
- ran | math/lemmas/ultimate_rotation_1_9.py | as a file | clean
- ran | math/primes/colab_field_simulation.py | as a file | clean
- ran | math/primes/twin_prime_lattice.py | as a file | clean
- ran | math/theorems/everything_connected_2026_10_18.py | as a file | clean
- ran | math/theorems/kinematic_focal_zoom.py | as a file | clean
- ran | math/theorems/layer59_fib_oscillation_mtheory.py | as a file | clean
- ran | math/theorems/torus_animation_137map.py | as a file | clean
- ran | math/theorems/visualize_gf37.py | as a file | clean
- ran | reference/phi12_panel.py | as a file | clean
- ran | shaders/buddhist_palm_preview.py | as a file | clean
- ran | tools/draw_123_rows.py | as a file | clean
- ran | tools/draw_gf37_wheel.py | with its usage line: records/real_chart_2026_03_03_nasa.json, "March 3, 2026, 11:34 UT" | clean; image 1108 x 1144 against the committed 1108 x 1139 (text layout of this matplotlib)
- ran | tools/read_mw_drawing.py | as a file | clean

## optional package (9)

- ran | experiments/predictive_agi.py | stand-in session on stdin: help, add (urgency 3, importance 4), predict, exit | clean
- ran | experiments/prime_server.py | alone on port 8001, five routes queried | /is_prime/137 -> prime, DR 2; /mersenne -> 8 Mersenne primes to exponent 31 (2 3 5 7 13 17 19 31): right
- ran | experiments/scrape_evidence.py | on a two-page stand-in site served locally | clean; it counts 3 pages because / and /index.html are taken as two
- ran | experiments/sofia_search.py | after `pip install gmpy2` | clean, 7 pairs (math/theorems/sofia_search_run_audit_2026_12_19.py)
- key | experiments/verbalized_sampler.py | as a file | first run: TypeError, the anthropic 2.x library no longer accepts `temperature`; removed from the request (the API version it sends, 2026-10-21, rejects it on every model, and claude-opus-4-8 samples only at the default 1.0). Second run: stops at authentication, no Claude API key in this environment
- ran | kernel/sovereign_kernel_v3.py | alone on its port 8000 | /ledger/audit -> {"ledger": []}. On 12-09 it and prime_server.py ran at the same time and both default to port 8000
- ran | math/theorems/alpha_prime_inference_layer.py | as a file, after `pip install torch` | clean
- ran | tools/chart_angles_nodes.py | de440s.bsp and records/chart_check_1987_09_27_nasa.json | reproduces the record to 5.4e-9 degrees, once its usage line gives the two coordinate pairs in the record's order (fix below)
- ran | tools/sun_longitude_range.py | de440s.bsp 3 3 1900 2100 | reproduces records/sun_longitude_march3_1900_2100.json exactly: 201 years, largest difference 0.0 degrees

## run as a module or from another folder (14)

- ran | cylicamp/api.py | `python3 -m cylicamp.api` | clean
- ran | cylicamp/cli.py | `python3 -m cylicamp.cli` | clean
- ran | cylicamp/degradation_monitor.py | `python3 -m cylicamp.degradation_monitor` | clean
- ran | cylicamp/display.py | `python3 -m cylicamp.display` | clean
- ran | cylicamp/pipeline.py | `python3 -m cylicamp.pipeline` | clean
- ran | experiments/run_experiments.py | `python3 -m experiments.run_experiments` | clean once three missing pieces were brought back (fixes below); 419 -> prime, twin (419, 421): right
- ran | forensic/mdh/cli.py | `python3 -m forensic.mdh.cli forensic/mdh/sample.ndjson --source-id demo` (the README's example) | clean
- ran | forensic/mdh/pipeline.py | `python3 -m forensic.mdh.pipeline` | clean
- ran | forensic/mdh/signatures.py | `python3 -m forensic.mdh.signatures` | clean
- ran | forensic/mdh/validate.py | `python3 -m forensic.mdh.validate` | clean
- ran | math/primes/display.py | as a file with the repository root on PYTHONPATH (`-m math.primes` collides with Python's own math) | clean
- ran | math/primes/main.py | as a file with the repository root on PYTHONPATH | clean
- ran | owner_work/michael_prime_crt_tests_as_given.py | `python3 -m owner_work.michael_prime_crt_tests_as_given` | clean
- ran | vault/audit/runner.py | `python3 -m vault.audit.runner` on a locally served stand-in URL | clean, 0 findings

## needs git history (2)

- ran | ai-safety/research/signing_key_verification_2026_10_03.py | in the repository (the sweep's copy had no .git) | clean
- ran | tools/commit_origin.py | in the repository, with origin/all-work | clean

## Fixes made to get them running

1. cylicamp/euler_totient.py: `totient_product_formula` and `rsa_demo`, which experiments/run_experiments.py imports, existed only
   on branch claude/lattice-digital-root-B73jt (commit 7c4feb38, 2026-07-13); the file is now that version (the old functions
   unchanged, the two added). RSA demo: p = 61, q = 53, n = 3233, phi = 60 x 52 = 3120, e = 65537, d = 2753, 42 -> 2557 -> 42: right.
2. cylicamp/pipeline_lattice_2026_07_13.py: the pipeline of commit b5c30868 (same branch, 2026-07-13) with `run_pipeline(n)`,
   `scan_range`, `find_anchors`, `print_pipeline`, which run_experiments.py calls. The current cylicamp/pipeline.py is a
   different pipeline that cylicamp/cli.py uses, so it is left as it is and the older one gets its own dated name.
3. cylicamp/g5_solver_v14_2026_04_14.py: the G5 Solver of 2026-04-14 (commit 0c139576, the owner's) with `run_g5` and
   `print_report`, which cylicamp/dashboard.py and the 07-13 pipeline call. The current cylicamp/g5_solver.py (08-01 rewrite)
   feeds cylicamp/engine_integration.py and the pipeline fixture, so it is left as it is.
4. Import lines pointed at 2 and 3: cylicamp/dashboard.py (1 line), experiments/run_experiments.py (2 lines).
5. tools/chart_angles_nodes.py: the usage line gave the coordinate pairs in the opposite order to the committed record
   (the record has printed header 37.2, -93.28333 and Springfield exact 37.209, -93.2923); the usage line now matches it.
6. experiments/verbalized_sampler.py: `temperature` no longer sent (the argument stays in the signature for callers).

Checked by math/theorems/script_rerun_audit_2026_12_19.py (with the kernel's path as its argument it also re-runs the two
astronomy tools against their records).
