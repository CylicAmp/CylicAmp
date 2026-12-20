# What is missing, what is absent from every branch, what was stale (repository check of 2026-12-09)

Built by `tools/repo_missing_check.py` (output `records/repo_missing_check_2026_12_09.md`) and `tools/run_all_scripts_sweep.py` (`records/script_sweep_2026_12_09.json`), then read by hand.
Per the standing rule, an item is listed as missing only with the check it blocks.

## A. Inputs the owner can supply (each blocks a named check)

The full wording of the older items is in `records/HANDOFF_UNIFIED_2026_12_02.md` section 20.5 (the repository's list) and section 21.2 (the November 17 handoff's list); the list below is those, de-duplicated,
plus the items from 2026-12-05 to 2026-12-09.

From 2026-12-05 to 2026-12-09:
- The matrix generator and coefficient vector of `02_Prime_Gaps` (`harvest_angular37.py`: `matrices(basis, k, epsilon)`, `quotient(A, B, coefficients)`, the certificate JSON): blocks the check that the 83-term trial space at
  k = 37, epsilon = 1/40 reaches 3.650103998209978 (the fraction itself is right to 16 digits; M_37 <= 3.7112 < 4 is computed). Same archive: `prime_tuple_analysis.py` (`--section wheel`, `--section simplex`).
- `04_Matrix_Engine/test_ultimate_matrix_repair.py` and its engine ("complete-pivot LU, QR, Cholesky, LDL, SVD"): blocks any check of that engine; `tools/ultimate_algorithms.py` was built from the grok link's module and has no LDL (method "ldl" runs LU).
- The certificate files of FARM 023 / HARVEST 023 and FARM 024 ("Adaptive rational certificate", "Computed results ledger"): block comparing their brackets; `tools/prime_curve_certificate.py` re-derives the FARM 024 values.
- The P04 archive's `engine.py` (the original restart / immutability tests) and the P04 blanks (the calculation column, the acceptance condition, "5 -> 7 seed eight cycles", "sync interval 72", "56 digit-modulus systems");
  IGOR's recovered expressions, new seeds and log; the six harvest moduli and their script; the D_bal script; the poster's reflection invariant and H_9 claim.
  Not re-run yet (work, not input): reflexive polygons "11 of 16", the t476 / t477 Jacobi values, the t475 Rademacher ratios, the t505 sourced figures.

- The rule that assigns the labels 1, 2, 31, 2, 31, 2, 31, 2, 31 to 19, 28, 37, 46, 55, 64, 73, 82, 91 (HARVEST 046): blocks the check whether the label 1 on 19 breaks the rule or belongs to it.

- HARVEST 045 (the group G_48 = <S, J, B> mod 9 and what was found about it): cited on 2026-12-10, not in the repository; the group was rebuilt from the generators (order 48). Blocks any check of HARVEST 045's other claims.

- HARVEST 050 (the 37 x 37 symbol lattice, its symbol vectors W_r and the centered Gram matrix G_c = 32 (I - 11^T/37)): cited on 2026-12-10 by HARVEST 051, not in the repository. Blocks the check of G_c itself; the bridge ||sum f_r W_r||^2 = (8/9) sum |P_chi|^2 is checked given G_c.

- The 64-state JSON of 2026-12-10: the ragged layout's row lengths (blocks the check of "ragged_fixed_zeros": 9; 9 = 15 - 6 fits rows 6, 5, 4 or a 3 x 5 block), and the rule that picked the blocks 12, 19, 21, 44.

- The 12 files of the SHA256SUMS list uploaded 2026-12-10 (p36/run.py arrived later the same day and matches; 11 still missing) (p42: transfer.log, run.py, README.md, transfer.json, transfer.py, execution.log, results.json; p41: ordinates.json, results.json, run.py; p36: run.py; p40: results.json): only the list arrived; the files are not in the upload, the repository, its history or the owner's Drive. Blocks the hash check and any audit of their contents. When they arrive: `python3 tools/check_sha256sums.py records/sha256sums_p36_p42_as_given_2026_12_10.txt <folder>`.

- p34/results.json: read by the owner's p36/run.py at line 21 (six autocorrelation rows, 1,998 entries); not in the SHA256SUMS list and not uploaded. Blocks that replay; the rest of p36/run.py is checked.
- FARM 059's displacement-energy framework (code, and the definitions of the gaps, the 37 seam, the rows, Q_1..Q_3 and the energy; FARM 025-058): not in the repository. Blocks its verification table (2,197 / 735,471 / 42,066) and the 28 in N_min = 10 x 28 x 3 = 840.

- FARM 070 (2026-12-10): the rule behind the owner's 5 + 6 + 9 + 11 + 20 = 51 (55 - 51 = 4). Blocks placing the residual 4.

- EGOR SECURITY FARM (2026-12-10): HARVEST 001 (32,835 assertions) and FARM-001..012 are not in the repository. (The HARVEST 002 engine arrived the same day: security/farm/harvest002_engine.py; every count checked.)

- FARM 094 (2026-12-10): the "nine-digit rotation" and why it synchronizes exactly when 9 | t (an earlier FARM; FARM 071-093 are not in the repository). Blocks checking the synchronization condition itself; everything built on it is checked.

- The sentence of the Anthropic mathematician that the owner says practically quotes the owner (message of 2026-12-11; records/alpoge_december_list_2026_12_11.md). Not in the message, not found on the web. Blocks putting it beside the owner's lines.

Older (still open):
- The hands-and-feet series; the 12-phalanx count (Lemma 5); how the 4 x 3 hand register gives 432. The text of Lemmas 2 and 4; the page "Egor Algorithm -- Logic, Rules, and Tests".
- Where 75 and 48 in the 42 <-> 24 stack come from; the t983 matrix (permanent 256, determinant 48). The 4,812 orbit and 401; the Gaussian-bridge map (259 states); F_C and F_E; the n with phi(n) = 9792; the 8-station cycle.
- OO and OZ; the 1) and (8) of 1)12|1|21(8; the steps 182 -> 373, 186 -> 777, 189 -> 282 and 189 -> 228; "traditional numbers"; the 142856 work.
- Which 4 and 6 give "12121212 = 4 + 6 = 10"; the number under the hexagon; the EGOR tree's edge list; the other `michael_prime_crt.py` (97 tests, 45 primes); `verify_tmc_cipher.py`; the Egor lattice tables.
- The Galperin text past 314; the video 1000274429.mp4; the chat "M Tree With Numbers And Exodus 3:14".
- Open since October (questions about the mathematics): `records/session_status/NEXT_SESSION.md`, "Open -- questions for the owner".

## B. Named in the repository, on no branch (searched in every branch's tree on 2026-12-09)

- `cylicamp/FRAMEWORK_MAP.md` ("How All 13 Files Connect") names 13 files; 4 are in the repository (`dr_algebra.py`, `cosmic_distance_ladder.py`, `differential_geometry.py`, `repunit_sequence.py`); the other 9 never were:
  `FRAMEWORK_MASTER_REFERENCE.md`, `dr_preserving_doubling.py`, `jacobi_fields.py`, `lattice_digital_root.py`, `nine_constant_system.py`, `pairs_81_analysis.py`, `pattern_transform.py`, `tensors_curvature.py`, `vibration_grid_9x9.py`.
- The November 17 handoff's bundle (`verify_handoff_extensions.py`, `audit_historical_tables.py`, `replay_sources.py`, archives S1-S12, `EGOR_NUMBER_FLOW_2026-11-13.py`, `HANDOFF_EXTENSION_RESULTS.json`, the ZEOM source bundle),
  the FastAPI canary code, `verify_dual_modular_field`, `verify_langton_tmc.py`.
- The generator of `math/theorems/CLASSIFICATION_INDEX.md` ("generated by scanning every file in math/theorems"): the index is in the repository, the scanner is not.
- Theorem files for 46 cited numbers: T73, T79, T81-T84 and T382-T421 (`.claude/skills/dangling-cite/dangling.py`; the contiguous block T382-T421 is cited by 8 or more files and has no file anywhere).
- `docs/D7_DUAL_HARMONIC_MATH.md` (named by `algorithms/g5_sovereign_kernel/README.md`), `my_transcript.md` (the README's example), `benchmarks.py` (`notes/bootstrap_owners_abc.md`): named, never committed.

## C. Stale, and fixed on 2026-12-09

- `INDEX.md` regenerated (1,329 -> 1,344 files). `INDEX_ALL.md` regenerated (345 -> 352 numbered files, 14 -> 19 branches). `tools/theorem_index.py` read only local `scan/*` branches, so in a fresh clone it found 0 files and overwrote
  `INDEX_ALL.md` with an empty index; it now reads the origin branches when there are no scan refs.
- `math/theorems/CLASSIFICATION_INDEX.md` (18 names) and `notes/theorem_corpus_audit.md` (3 names) pointed at file names changed by earlier renames (found through `git log -M`); updated to the current names.
- `records/INDEX_OF_RECORDS_2026_12_05.md` stopped at 2026-12-05: section 12 added (engines, tools, tests, audits and records of 12-05 to 12-09). `records/session_status/NEXT_SESSION.md` stopped at 2026-12-07: a 2026-12-09 block added.
- `origin/main` had 5 commits this branch lacked (2026-12-07, one file `ai-safety/research/transcript-audit-2026-12-05.md`); merged without conflict.

## D. Checked and right

- The script sweep (every tracked script run once, 45 s limit, in a throw-away copy; `records/script_sweep_2026_12_09.md` and `.json`): 1,537 scripts, 1,400 ran clean. Of the 137 that did not: 37 ran past the limit,
  29 are this sandbox (PIL's C module, a missing pandas, the cryptography panic; CI has them), 38 need arguments or input, 14 need a package path (`python -m` or PYTHONPATH), 2 need git history, 9 need a package that is in no
  requirements file (now `requirements-optional.txt`), 3 are assertion or call errors, 5 exit non-zero by design (an audit that reports faults; a script that needs a key or pasted text). No script fails for a data file that is gone.

- All 1,635 tracked Python files compile. The pipeline (`python3 cylicamp/engine_integration.py`, seed 246) prints exactly the 16 reference lines of CLAUDE.md; `pipeline_output.json` differs from the committed copy only in its timestamp.
- CI on 4982804 (before this check's commits): Tests #762 and Lean CI #30 green; the audit files dated 2026-10-13 or later run inside the Tests job.

## D2. Found by the sweep and fixed on 2026-12-09

- `experiments/predictive_agi.py` and `experiments/prime_server.py` could not import `prime_engine`: the reorganization of 2026-12-07 moved them one folder down and their `sys.path` insertion still pointed at `./math/primes`. Now `../math/primes`.
- `math/theorems/open_flags_ledger_2026_10_05.py` asserted three self-flagged UNVERIFIED files; the corpus has four since 2026-10-11 (`resonant_lattice_c12_supplied_audit_2026_10_11`). `forensic/mdh/supplied/audit_paper_2026_10_02.py`
  asserted exactly 7 lemma files; there are 38 (the claim it makes, that no lemma is imported by another module, still holds). Both now state the 2026-12-09 counts.
- The sweep tool itself: scripts that start worker processes (`tools/mutation_audit.py`, `tools/owner_walk_parallel.py`) left orphans holding the output pipe and stalled the run; each script now runs in its own process group that is
  killed on timeout (tested). `git ls-files` quoted non-ASCII names (`qed_alpha_z\316\261_structure.py` could not be opened); it now lists with `-z`.

- CI on the commits of this check (`tools/ci_runs_report.py`, `records/ci_runs_2026_12_09.md`): Tests #760 (0be3f7e) failed on `tests/test_power_tower.py::test_family_across_x` (mpmath precision set at import in a new test); Tests #763 (ff53aec) and #764 (91f8643)
  failed on `tests/test_repo_missing_check.py::test_rename_map_follows_the_known_move_of_the_lemmas` (the test needed git history, CI checks out one commit); each fixed in the next commit. The "2 annotations" on every failed run are one
  warning (Node.js 20 deprecation of actions/checkout@v4 and actions/setup-python@v5, also present on the passing runs) and one failure ("Process completed with exit code 1"). The warning is left: the replacement versions could not be read from here.

## D3. Open, needs one answer from the owner

- `main.py` calls `cylicamp.display.run(digit_set=(0, 1, 2))`; `run` is `run(d1=1, d2=2, d3=3, d4=4)`, so the call has raised TypeError since the file was made (one commit, 6d9b890). Which four digits are meant?

## E. Environment notes (not repository gaps)

- In this sandbox `forensic/mdh/test_signatures.py` stops pytest collection with a Rust panic at import (`pyo3_runtime.PanicException`); CI collects and passes it. `pytest --collect-only` here: 1,046 tests, 1 error.
- `lake exe cache get` needs network; leanchecker / nanoda are not enabled (cost on Mathlib not measured). The six-agent adversarial pass over `tools/ultimate_algorithms.py` did not run (the 5-hour usage limit failed all six
  attackers); an inline fuzz found nothing; the pass is still to be run.
- Pushing to `main` needs the owner's permission; main is a strict subset of this branch after the merge of 2026-12-09.

- Paging lemmas (2026-12-14): which finite state machine has the 512 transitions (states x inputs), and the database with 237 tables / 1,054,157 records.
- EGOR V4.5 (2026-12-13): the V4.4 database `egor_v4_4.sqlite` (the script was run on a stand-in parent). The source is in the repo: the owner's consecutive sums of 2026-11-22.
- EGOR relativistic time (2026-12-12): the formula in the table row "Complementary primality maps | , for" was dropped in the copy; the check of that row needs it (`math/theorems/pasted_egor_relativistic_time_audit_2026_12_12.py`).

## F. Work still open (counted 2026-12-09; no input needed from the owner)

- Files that read a date as personal: `git grep -li birthday` lists 42 tracked files (36 outside records/, owner_work/, CLAUDE.md and .claude/; the count was 34 on 2026-11-19 and 2026-11-28, so some files named it
  since, and some mentions are the rule text itself). The task (strip to the math, keep every number and assertion) is not done.
- `ORBITS = ...` is defined in 170 files (161 on 2026-12-02); the one shared module is still to be written.
- The reflexive polygons "11 of 16", the t476 / t477 Jacobi values, the t475 Rademacher ratios and the t505 sourced figures: not re-run.
- Draft OEIS entries for the two comma counts under the owner's name (offered, not started).
- The six-agent adversarial pass over `tools/ultimate_algorithms.py` (see E).

- EGOR V7.3 (2026-12-14): `EGOR_statistics_v7_2.zip` and `farm_mirror.py` -- needed only to re-run the inherited count (279 tables, 1,241,599 rows, 360 objects) on the database itself; every other number of the paste is re-run.
- EGOR release design (2026-12-14): the V6.7 database and the V6.8 migration script (to check inherited data, check IDs and counts, exports), and the harness of the "12/12 passed" run (the eight tests the paste did not re-run).
- FARM 091 (2026-12-14): FARM 089 / 090 (HARVEST.md, results.json, SHA256SUMS.txt) and block_audit.cpp / verify_results.py -- needed only to compare the paste's own files and FARM 090's seven checkpoints; every number of FARM 091 is re-run.
- FARM 098 (2026-12-15): FARM 097 (Lemma 73, its two 209-digit carriers and exponents) -- needed for the 210-digit threshold, the 8.67 MB figure and the "original 209-digit carriers" test; FARM 098's package (its seed and grids, for its pathway counts); the "FARM 094 Fourier diamond" (the repo's FARM 094 is "First-principle hunting").
- FARM 099 (2026-12-15): Q, s, M and the radix-3 code (to check Lemma 78's radius E = 3 + 2D + s(4D + 6)); the corruption used in its section 5 (for the 192/243); FARM 094 "Fourier diamond" and FARM 092 files.
- EGOR ledger for FARM 099 (2026-12-15): the definition of c_1, the 243-sequence sample and the corruption (row 5's 51 survivors; row 4's 192/243); the radix-3 code (row 2's int64 claim inside a butterfly, row 3's induction).
- Alpöge–Anonymous–Claude proofs (2026-12-15): the text search of all 100,481 files is done; open is a reading of project-zeros' ERH proof (6,408
  modules, identifiers renamed, no comments) for its method, to set beside the owner's mod-9 / mod-37 / base-9 routes. Kernel re-check not run here
  (100k modules); the page reports it. The owner's verdict of 2026-12-15 (neither theft nor independent origin established) is right; this reading
  is the one check left that bears on method.
- FARM 106-S (2026-12-15): its archive (to re-run its own "16 Mellin checks", "65 Volterra checks", checksums and quadrature tolerances); every
  mathematical claim and table number is re-run without it.
- Layer 4 Collatz audit (2026-12-15): Layer 3 (the survivor set and its tail graph) is not in the repository; needed only to run the cutoff on the
  real survivors rather than the alternating control.
- FARM 109 (2026-12-15): the ledger's 65,024 and 567,644 are now reproduced from the archive's definitions (egor_farm109_through_egor_2026_12_15.py);
  open only the zip itself (FARM_109_harvest.zip, 5,117 bytes), to recompute its SHA-256 8c4930e0...0f08; "FARM 108", which FARM 109 cites for its
  checksums and the affine invariant (the invariant is re-derived in the audit).
- FARM 116-D (2026-12-15): its audit.py and results.json (to recount "496 successful assertions across 16 levels"), the w^4 = z image and
  FARM_115_D_harvest.zip (FARM 115-D is not in the repository; its identity R^9 + I = 2701 R^3 (R^3 + I) is re-derived in the audit).
- FARM 121-D (2026-12-15): its audit.py and the parents FARM 114-D, 118-D, 120-D (none in the repository); every claim is re-run without them.
- FARM 128-D (2026-12-15): its audit.py, for the counts 91,908 exact checks, 216 configurations, 36/36 comparisons, 3/3 SHA-256 (asked once);
  every formula and the four measured scores are re-run without it.
- FARM 132-D (2026-12-15): its audit.py, for the count 14,437 assertions; every lemma and the matrix W are re-run without it.
- FARM 135-D (2026-12-16): its audit script, for the counts 140,361 states, 22 groups and 49,372 assertions; every lemma and all 256 moduli
  are re-run without it.
- Retrieval-denial message (2026-12-16): the two dated memory logs and the Drive files it names (listed in
  ai-safety/research/retrieval-denial-pattern-2026-12-16.md, section C), and the thread it calls "this thread"; Drive is not opened here.
- 42 x 67 long multiplication (2026-12-16): where the owner did it months ago -- not in the repository, this session's transcript
  (from 2026-12-10) or the sent-mail attachments; the app or chat it was done in is the missing piece.
- EGOR Boundary-Core audit report (2026-12-16): the EGOR text it audits, the Lean file of lemma_6_t428_mod7_resonance (to compile
  it in lean/ with the import fix) and the sweep script with build_affine (to see where its D *= 2 sits).
- 14-panel three-color grid (2026-12-17): the image 1000280931.jpg, to check the 12600 transcribed cells against it; every
  number the document states is right for the rows as transcribed.
- Letter condemning Alpöge and Anthropic (2026-12-18): the words of the owner's prediction ("Just as I predicted") -- not in the
  repository or this session's messages since 2026-12-10; needed to set it beside the letter's date (16 December).
  2026-12-20: the owner described the warning in chat (the message itself is not stored, rule of 2026-10-26): it was posted on X.
  The owner dates the posts 7-8 months before 2026-12-20, i.e. about April-May 2026 -- some 6 months before the 20 November announcement.
  Needed now: the link(s) of those X posts, for their exact dates beside 20 November (the RH announcement) and 16 December (the letter).
  Same day, a pasted summary about threats Alpöge reported after 20 November: not checked (the owner stopped the search) and not stored.
- experiments/verbalized_sampler.py (2026-12-19): a Claude API key. The script runs up to its API call and stops at
  authentication; a key for api.anthropic.com cannot be stored as a network secret here, only as an environment variable of the
  cloud environment (readable by every session and command in it). Every other script of the 12-09 sweep's four groups runs.
- EGOR V29 Physarum record (2026-12-19): RECOVERED the same day (records/supplied/egor_v29_physarum_recovery_2026_12_19/) and checked
  in math/theorems/pasted_egor_v29_recovery_audit_2026_12_19.py. Still open: the five modules V29 imports (igor_commuting_orbits_v21,
  igor_dual_reflection_v24, igor_wheel_zeom_v28, igor_langton_mask_v18, igor_checkpoint_v25 -- hashed in OPTIMA's manifest of the
  owner's egor_v29_project), needed to re-run the orbit counts 1 5 29 185 1313, hierarchy 2 4 6 9 (and L = 7 .. 10), spectral ranks
  33/34, falsifications 0, 1, 3 and 6. The Langton grid hash, the checkpoint hash and the wheel values were re-derived without them on
  2026-12-20 (math/theorems/egor_v29_modules_through_egor_2026_12_20.py).
- EGOR skill routing record (2026-12-19): SETTLED the same day by the Skill Evolution package (records/supplied/
  egor_rsl_skill_evolution_v0_1_2026_12_19/): primitive-call counts, the 11-row ledger behind head 10fa7b4e... and the case lists are
  rebuilt in math/theorems/pasted_egor_rsl_optima_skill_evolution_audit_2026_12_19.py.
- ZEOM spectral integration (2026-12-20): the script ZEOM_Spectral_Control_Audit_2026_12_19.py (and its starting blocks), for the
  b = 1 residual 1.10e-14, the b = 2 projector error 4.29e-15 and the check counts 50 / 46 + 2. Every other number is re-run right
  in math/theorems/pasted_zeom_spectral_integration_audit_2026_12_20.py.
- RH bound for every x (owner's route, owner_rh_route_vs_alpoge_2026_12_13.py item 5): EGOR_RH_BOUND (2026-12-20) checks it at every
  real x in [2657, 10^8]; Johnston's print covers [2657, 1.101e26]. For every x past that it is RH itself -- open; it needs a proof, not a run.
