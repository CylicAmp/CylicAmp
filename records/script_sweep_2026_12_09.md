# Script sweep: 1537 scripts, timeout 45 s, 978 s elapsed

ran clean: 1400; did not: 137

## timeout: 37 (ran longer than the timeout (not a failure))

- `experiments/bayesian_reset_audit.py`
- `experiments/entropy_replicator_sim.py`
- `experiments/replicator_mutator_sim.py`
- `experiments/switch_rate_sweep.py`
- `math/primes/run_primes.py`
- `math/theorems/divisor_prefix_ledger.py`
- `math/theorems/emirp_digit_aware_baseline.py`
- `math/theorems/emirp_five_moduli_zscores.py`
- `math/theorems/fixed_point_sieve_audit.py`
- `math/theorems/hejhal_maass_level1.py`
- `math/theorems/k5_closed.py`
- `math/theorems/k5_shape_c_general_search_2026_10_06.py`
- `math/theorems/k6_closed.py`
- `math/theorems/k7_odd_reduction.py`
- `math/theorems/k7_status.py`
- `math/theorems/k8_status.py`
- `math/theorems/k9_odd_sector_mod3.py`
- `math/theorems/k9_status.py`
- `math/theorems/k9_thin_targets.py`
- `math/theorems/owner_engine_walk_1b_2026_10_23.py`
- `math/theorems/owner_walk_twin_chain_race_2026_10_25.py`
- `math/theorems/pasted_simpson_exact_certificate_audit_2026_12_09.py`
- `math/theorems/run_all_math_tests.py`
- `math/theorems/theorem_236_rule30_block_universality_gf37.py`
- `math/theorems/theorem_238_rule30_complexity_gf37.py`
- `math/theorems/theorem_307_seed_orbit_residue_breakdown_gf37.py`
- `math/theorems/theorem_374_rule30_normality_gf37.py`
- `tools/divisor_square_pqr.py`
- `tools/divisor_square_wieferich_pairs.py`
- `tools/mutation_audit.py`
- `tools/owner_walk_big.py`
- `tools/owner_walk_parallel.py`
- `tools/owner_walk_segmented.py`
- `tools/quadratic_census_sieve.py`
- `tools/regression.py`
- `tools/rust_family/make_table.py`
- `tools/zeta_parity_engine.py`

## environment: 29 (this sandbox's PIL / cryptography build or a missing pandas (requirements.txt lists pandas and pillow; CI has them))

- `ai-safety/tools/opinion_dynamics.py`
- `cylicamp/dashboard.py`
- `cylicamp/diff_geometry.py`
- `cylicamp/security_ml_framework.py`
- `cylicamp/soft_governor_loss.py`
- `cylicamp/x_bot_detector.py`
- `experiments/chladni.py`
- `experiments/cyclicamp_engine.py`
- `experiments/entropy_replicator_v2.py`
- `experiments/math_excellence_framework.py`
- `forensic/audits/pok_v1_supplied_audit_2026_10_05.py`
- `introduced/opinion_dynamics.py`
- `math/differential-geometry/tensors_riemann_parallel_transport.py`
- `math/lemmas/ladder_loops_squares.py`
- `math/lemmas/ladder_ultimate_rotation.py`
- `math/lemmas/prime_row_ultimate_rotation.py`
- `math/lemmas/ultimate_rotation_1_9.py`
- `math/primes/colab_field_simulation.py`
- `math/primes/twin_prime_lattice.py`
- `math/theorems/everything_connected_2026_10_18.py`
- `math/theorems/kinematic_focal_zoom.py`
- `math/theorems/layer59_fib_oscillation_mtheory.py`
- `math/theorems/torus_animation_137map.py`
- `math/theorems/visualize_gf37.py`
- `reference/phi12_panel.py`
- `shaders/buddhist_palm_preview.py`
- `tools/draw_123_rows.py`
- `tools/draw_gf37_wheel.py`
- `tools/read_mw_drawing.py`

## needs arguments or input: 38 (reads sys.argv or input())

- `cylicamp/viewer.py` -- EOFError: EOF when reading a line
- `inbetween_flow.py` -- inbetween_flow.py: error: the following arguments are required: seeds
- `math/primes/setup.py` -- error: no commands supplied
- `panning_engine.py` -- panning_engine.py: error: the following arguments are required: seeds
- `scripts/k7_congruence_sweep.py` -- IndexError: list index out of range
- `tools/claude_project_auditor.py` -- claude_project_auditor.py: error: the following arguments are required: input_path
- `tools/collatz_index.py` -- IndexError: list index out of range
- `tools/divisor_square_bigprime.py` -- IndexError: list index out of range
- `tools/divisor_square_clusters_even.py` -- IndexError: list index out of range
- `tools/divisor_square_clusters_general.py` -- IndexError: list index out of range
- `tools/divisor_square_family_1e14.py` -- IndexError: list index out of range
- `tools/divisor_square_family_1e16.py` -- IndexError: list index out of range
- `tools/divisor_square_family_1e18.py` -- IndexError: list index out of range
- `tools/divisor_square_family_candidates.py` -- IndexError: list index out of range
- `tools/divisor_square_family_complete.py` -- IndexError: list index out of range
- `tools/divisor_square_family_dfs.py` -- IndexError: list index out of range
- `tools/divisor_square_family_fast.py` -- IndexError: list index out of range
- `tools/divisor_square_family_parallel.py` -- IndexError: list index out of range
- `tools/divisor_square_family_root.py` -- IndexError: list index out of range
- `tools/divisor_square_family_uncapped.py` -- IndexError: list index out of range
- `tools/divisor_square_family_verify.py` -- IndexError: list index out of range
- `tools/divisor_square_generator.py` -- IndexError: list index out of range
- `tools/divisor_square_multiprime.py` -- IndexError: list index out of range
- `tools/divisor_square_proper_family.py` -- IndexError: list index out of range
- `tools/divisor_square_search.py` -- IndexError: list index out of range
- `tools/divisor_square_smooth_n.py` -- IndexError: list index out of range
- `tools/divisor_square_supply_cycles.py` -- IndexError: list index out of range
- `tools/divisor_square_twoprime.py` -- IndexError: list index out of range
- `tools/horizons_ecliptic.py` -- IndexError: list index out of range
- `tools/jpeg_provenance.py` -- jpeg_provenance.py: error: give a FILE, or --self-test
- `tools/k9_odd_shape_enumerator.py` -- IndexError: list index out of range
- `tools/k9_size_test.py` -- IndexError: list index out of range
- `tools/shape_solver.py` -- IndexError: list index out of range
- `tools/sigma3_mod37_sieve.py` -- IndexError: list index out of range
- `tools/split_functions.py` -- IndexError: list index out of range
- `tools/split_functions_check.py` -- ValueError: not enough values to unpack (expected 3, got 0)
- `unified_operator.py` -- unified_operator.py: error: the following arguments are required: seeds
- `vault/audit/http_security_auditor.py` -- http_security_auditor.py: error: the following arguments are required: urls

## run as a module or from another folder: 14 (package-relative imports; run with `python -m` or from the repository root with PYTHONPATH)

- `cylicamp/api.py` -- ModuleNotFoundError: No module named 'cylicamp'
- `cylicamp/cli.py` -- ModuleNotFoundError: No module named 'cylicamp'
- `cylicamp/degradation_monitor.py` -- ModuleNotFoundError: No module named 'cylicamp'
- `cylicamp/display.py` -- ModuleNotFoundError: No module named 'cylicamp'
- `cylicamp/pipeline.py` -- ModuleNotFoundError: No module named 'cylicamp'
- `experiments/run_experiments.py` -- ModuleNotFoundError: No module named 'cylicamp'
- `forensic/mdh/cli.py` -- ImportError: attempted relative import with no known parent package
- `forensic/mdh/pipeline.py` -- ImportError: attempted relative import with no known parent package
- `forensic/mdh/signatures.py` -- ImportError: attempted relative import with no known parent package
- `forensic/mdh/validate.py` -- ImportError: attempted relative import with no known parent package
- `math/primes/display.py` -- ModuleNotFoundError: No module named 'cylicamp'
- `math/primes/main.py` -- ModuleNotFoundError: No module named 'cylicamp'
- `owner_work/michael_prime_crt_tests_as_given.py` -- ModuleNotFoundError: No module named 'michael_prime_crt'
- `vault/audit/runner.py` -- ModuleNotFoundError: No module named 'vault'

## needs git history: 2 (the throw-away copy has no .git)

- `ai-safety/research/signing_key_verification_2026_10_03.py` -- subprocess.CalledProcessError: Command '['git', 'log', '--all', '--format=%H %cs']' returned non-zer
- `tools/commit_origin.py` -- subprocess.CalledProcessError: Command '['git', 'log', 'all-work', '--format=%h%x1f%an%x1f%ae%x1f%cn

## optional package, not in requirements.txt: 9 (gmpy2, torch, skyfield, playwright, anthropic, uvicorn (see requirements-optional.txt); prime_engine lives in math/primes)

- `experiments/predictive_agi.py` -- ModuleNotFoundError: No module named 'prime_engine'
- `experiments/prime_server.py` -- ModuleNotFoundError: No module named 'prime_engine'
- `experiments/scrape_evidence.py` -- ModuleNotFoundError: No module named 'playwright'
- `experiments/sofia_search.py` -- ModuleNotFoundError: No module named 'gmpy2'
- `experiments/verbalized_sampler.py` -- ModuleNotFoundError: No module named 'anthropic'
- `kernel/sovereign_kernel_v3.py` -- ModuleNotFoundError: No module named 'uvicorn'
- `math/theorems/alpha_prime_inference_layer.py` -- ModuleNotFoundError: No module named 'torch'
- `tools/chart_angles_nodes.py` -- ModuleNotFoundError: No module named 'skyfield'
- `tools/sun_longitude_range.py` -- ModuleNotFoundError: No module named 'skyfield'

## assertion or call error: 3 (a script whose own check or call no longer matches the code or the repository)

- `forensic/mdh/supplied/audit_paper_2026_10_02.py` -- AssertionError
- `main.py` -- TypeError: run() got an unexpected keyword argument 'digit_set'
- `math/theorems/open_flags_ledger_2026_10_05.py` -- AssertionError

## non-zero exit by design: 5 (an audit that exits 1 when it finds faults, or a script that needs a key or pasted input)

- `"math/theorems/qed_alpha_z\316\261_structure.py"` -- /usr/local/bin/python3: can't open file '/tmp/tmphadufdh1/"math/theorems/qed_alpha_z\\316\\261_struc
- `math/theorems/joy_framework_v25_2_audit.py`
- `plug.py`
- `tools/cross_check.py`
- `tools/repo_status.py`

## The same 137 scripts in six classes (each non-clean script in exactly one)

- environment, timeout or invocation: 90
- needs arguments, input or a key: 40
- exits 1 by design: 1
- sweep artifact (fixed): 1
- stale expectation (fixed): 2
- code defect: 3


## After the fixes (added by hand, 2026-12-09; the lists above are the sweep as it ran)

Re-run of the scripts that were fixed (`--only`, same limit): `math/theorems/qed_alpha_zα_structure.py` ok (the listing now uses `git ls-files -z`); `math/theorems/open_flags_ledger_2026_10_05.py` ok; `forensic/mdh/supplied/audit_paper_2026_10_02.py` ok;
`experiments/predictive_agi.py` now imports `prime_engine` and stops at its interactive prompt (EOFError with stdin closed); `experiments/prime_server.py` now imports `prime_engine` and stops at `import uvicorn` (optional package).
Clean after the fixes: 1,403 of 1,537 (91.28%). The 29 ImportError and 22 ModuleNotFoundError of the first run are not all repository faults: 25 are this sandbox's PIL, 3 a missing pandas, 8 the package path of `cylicamp/` run as files, 9 optional packages,
the rest relative imports and two sibling modules; only the two `prime_engine` cases were the repository's, and they are fixed. `main.py` (`run(digit_set=(0, 1, 2))` against `run(d1, d2, d3, d4)`) waits for the owner's digits.

Re-run 2026-12-19 (added by hand): all 54 scripts of the environment, optional-package, module and git-history groups were run with
what each needed (installs, `python3 -m`, stand-in inputs, the JPL kernel); 53 run to the end, 1 needs a Claude API key.
Six fixes made on the way. `records/script_rerun_2026_12_19.md`, checked by `math/theorems/script_rerun_audit_2026_12_19.py`.
