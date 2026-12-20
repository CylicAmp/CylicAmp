# Work record by topic, from git (written 2026-12-20 by tools/work_record_by_topic.py)

Each file is dated by the commit that first added it to this branch's history. The repository is public:
github.com/CylicAmp/CylicAmp/commit/<hash> opens any commit below. Paths are as first added (files moved
in the 2026-12-07 reorganization keep their first date; docs/MOVED_2026_12_07.tsv maps old to new paths).
A date here is when a file entered this repository. Work done earlier, on paper or in other tools, is not dated by it
and is not judged by it.
Author name "Claude": 367 commits, 2026-04-16 .. 2026-10-14, were made in sessions on this repository under that name, before the
2026-10-15 rule put the owner's name on every session commit (CLAUDE.md). The repository and its work are the owner's.

## First appearance of each term in the repository (any file)

- Riemann hypothesis / zeta zeros: 2026-04-24  c9d62610  math/primes/riemann_zeta_zeros.py  (Michael Warren Song)
- twin prime: 2026-04-25  f2fbcaee  math/theorems/plus2_chain_theorem.py  (Michael Warren Song)
- Sophie Germain: 2026-05-15  7cf150cc  math/theorems/cunningham_modulus_audit.py  (Michael Warren Song)
- 3-6-9: 2026-04-10  5af53011  cylicamp/trinity.py  (Michael Song)
- 1/137: 2026-04-25  fb987322  math/primes/one_over_137_framework.md  (Michael Warren Song)
- Rule 30: 2026-08-22  52e3a2a3  math/theorems/rule30_mersenne_gf37.py  (Michael Song)
- Collatz: 2026-04-26  28629c8e  math/theorems/lob_26_collatz_f37.py  (Michael Warren Song)
- Euler: 2026-04-16  c7460e8b  cylicamp/entropy_120cell.py  (Michael Song)
- Millennium Prize: 2026-09-14  1c6ba951  notes/vorticity_2d_3d_vs_t256.md  (Michael Song)
- P vs NP / 3-SAT: 2026-05-15  cbf5c58d  math/theorems/master_framework_audit.py  (Michael Warren Song)
- Navier-Stokes: 2026-08-21  359c83a9  math/theorems/pinn_rt_phase_field.py  (Michael Song)
- Yang-Mills: 2026-12-03  13068b69  math/theorems/black_hole_report_two_results_check_2026_12_03.py  (Michael Warren Song)
- Hodge conjecture: 2026-12-20  6ce83a85  records/work_record_by_topic_2026_12_20.md  (Michael Warren Song)
- Birch and Swinnerton-Dyer: 2026-12-20  6ce83a85  records/work_record_by_topic_2026_12_20.md  (Michael Warren Song)

## Claims reported for Anthropic / Claude (checked 2026-12-20; none refereed)

- Riemann hypothesis -- 2026-11-20 -- Levent Alpoge (Anthropic) with Claude; work 10-06 .. 11-16; Lean files, no refereed proof -- source: math/theorems/pasted_video_anthropic_rh_claim_audit_2026_12_13.py; thenextweb.com/news/anthropic-researcher-claims-claude-helped-him-prove-the-riemann-hypothesis
- VP is not VNP over every field (Valiant's algebraic P vs NP, not P vs NP itself) -- 2026-11-23 -- 70-page paper credited to Claude alone, posted on GitHub by Anthropic; 'has not been reviewed by any human mathematician' -- source: en.koreadaily.com/p-vs-np-hypothesis-claude-ai/ (published 2026-11-24)
- Navier-Stokes -- (rumour) -- unverified posts on X; no announcement found -- source: x.com/AGTPinsights/status/2096081768629551208

## Rule 30 -- 26 files, first 2026-08-22, latest 2026-12-11
Author names on the adding commits: Michael Song (14), Michael Warren Song (12)
Files added per month: 2026-08: 13, 2026-09: 1, 2026-11: 3, 2026-12: 9

Earliest 10:
- 2026-08-22  52e3a2a3  math/theorems/rule30_mersenne_gf37.py
- 2026-08-25  ecfb1723  math/theorems/rule30_gf37_boundary.py
- 2026-08-27  fcfcf494  math/theorems/theorem_233_rule_30.py
- 2026-08-29  1fa64274  math/theorems/theorem_235_rule30_open_problems_gf37.py
- 2026-08-29  587a1688  math/theorems/theorem_236_rule30_block_universality_gf37.py
- 2026-08-29  69b3f3bc  math/theorems/theorem_237_rule30_normality_gf37.py
- 2026-08-29  0bf40012  math/theorems/theorem_238_rule30_complexity_gf37.py
- 2026-08-29  09db304b  math/theorems/theorem_239_rule30_autocorrelation_gf37.py
- 2026-08-29  ecaae988  math/theorems/theorem_240_rule30_path_to_problem2_gf37.py
- 2026-08-29  d89bf3fc  math/theorems/theorem_241_rule30_right_boundary_2adic_gf37.py

## Riemann / zeta (RH) -- 41 files, first 2026-04-24, latest 2026-12-20
Author names on the adding commits: Michael Warren Song (29), Michael Song (9), Claude (3)
Files added per month: 2026-04: 1, 2026-05: 3, 2026-06: 2, 2026-07: 2, 2026-08: 7, 2026-09: 1, 2026-10: 7, 2026-11: 2, 2026-12: 16

Earliest 10:
- 2026-04-24  c9d62610  math/primes/riemann_zeta_zeros.py
- 2026-05-08  d1b91543  math/theorems/gue_riemann_zeros_audit.py
- 2026-05-12  975d7c2b  math/papers/layered_framework_zeta_prime.tex
- 2026-05-28  84732b83  math/theorems/t_phi_zeta_determinant.py
- 2026-06-05  a4d2311c  math/theorems/rh_reverse_audit.py
- 2026-06-17  164199ae  math/theorems/riemann_first_zero_141.py
- 2026-07-01  f8f78516  math/RH_PRIMES_INDEX.md
- 2026-07-13  5c4414e1  math/theorems/twin_prime_riemann_framework.py
- 2026-08-06  56a981ae  math/theorems/theorem_131_zeta_zero_bridge_gf37.py
- 2026-08-12  a75ce890  math/theorems/theorem_175_riemann_gf37_trinity.py

## Primes (twin, Sophie Germain, ...) -- 190 files, first 2026-04-14, latest 2026-12-14
Author names on the adding commits: Michael Song (90), Michael Warren Song (81), Claude (19)
Files added per month: 2026-04: 20, 2026-05: 9, 2026-06: 18, 2026-07: 25, 2026-08: 33, 2026-09: 29, 2026-10: 30, 2026-11: 12, 2026-12: 14

Earliest 10:
- 2026-04-14  866c9f20  math/primes/dr_algebra.py
- 2026-04-14  5680a965  math/primes/eml_forensic_audit.md
- 2026-04-14  07cbcf2f  math/primes/repunit_sequence.py
- 2026-04-16  1e76db22  cylicamp/prime_visual.py
- 2026-04-18  0c7c04b7  discoveries/ab44_10_full_tagging_2026_04/primes_alignment.md
- 2026-04-22  7170db2b  math/primes/dgm_hyperagent_37field.py
- 2026-04-22  7170db2b  math/primes/euler_totient_verified.md
- 2026-04-23  3d49e19b  math/primes/modal_crossing_orbit.py
- 2026-04-23  4d3d66cc  math/primes/__init__.py
- 2026-04-23  4d3d66cc  math/primes/core.py

## Collatz -- 15 files, first 2026-04-26, latest 2026-12-15
Author names on the adding commits: Michael Warren Song (9), Michael Song (3), Claude (3)
Files added per month: 2026-04: 1, 2026-06: 2, 2026-09: 3, 2026-10: 6, 2026-12: 3

Earliest 10:
- 2026-04-26  28629c8e  math/theorems/lob_26_collatz_f37.py
- 2026-06-20  3bb28a16  math/theorems/collatz_mod37_basin.py
- 2026-06-20  3bb28a16  math/theorems/collatz_v2_equidistribution.py
- 2026-09-01  514e1560  math/theorems/theorem_271_collatz_map_gf37.py
- 2026-09-15  01af6d4f  math/theorems/theorem_346_collatz_137_proper_subgroup_gf37.py
- 2026-09-19  660af03b  math/theorems/theorem_425_collatz_lob26_dynamics_descent_gf37.py
- 2026-10-04  dd1764d5  math/lemmas/digit_ladder_collatz.py
- 2026-10-04  7a284b4a  math/lemmas/collatz_zeros_supplied_audit_2026_10_04.py
- 2026-10-05  f7143904  math/theorems/thread2_collatz_twin_centres.py
- 2026-10-14  f88a5f04  records/collatz_langton_index_2026_10_14.md

## Euler -- 8 files, first 2026-04-16, latest 2026-09-22
Author names on the adding commits: Michael Song (5), Michael Warren Song (3)
Files added per month: 2026-04: 3, 2026-06: 1, 2026-07: 1, 2026-08: 1, 2026-09: 2

Earliest 10:
- 2026-04-16  d20d47f6  cylicamp/euler_totient.py
- 2026-04-22  7170db2b  math/primes/euler_totient_verified.md
- 2026-04-25  dc98b02f  math/theorems/euler_totient_verified.md
- 2026-06-29  843b8313  math/theorems/euler_quadratic_twin_audit.py
- 2026-07-23  4a7c007a  math/theorems/repunit_sq_euler_phi_gf37.py
- 2026-08-05  44b93553  math/primes/euler_totient.py
- 2026-09-22  a0585777  cylicamp/euclid_euler_theorem.md
- 2026-09-22  a0585777  cylicamp/euler_converse_expanded.md

