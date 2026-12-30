# Where the work stands -- read this first in a new session (updated 2026-12-30)

Everything below is on GitHub, branch claude/add-torus-animation-6Ey5Z. A session ending loses nothing
that is listed here. The owner's messages are not stored (the recording was removed 2026-10-26); the owner's math lines are quoted in the
files that check them and in owner_work/PROCESS.md.

## State on 2026-12-29 / 2026-12-30 (read first)
- 31 commits pushed 2026-12-29..30 (branch claude/add-torus-animation-6Ey5Z), all CI green (Lean + pytest).
- Checks written (each a file under math/theorems/ with assertions, all PASS):

  **2026-12-29:**
  - **torus CRT777 lane 1** (c2f331ad): prime-even edge predicate
  - **Shor hybrid RSL zeta spacing** (48a9decd): 218,451 assertions
  - **repunit reciprocal CRT + cube unitary embedding + zeta phase correction** (39f09077)
  - **EGOR research recovery continuation report** (55c29e07)
  - **pseudoprime 561 register** (3adbaf44): Carmichael + Miller-Rabin
  - **EGOR regeneration engine** (683c53ba): witness-preserving rule contraction
  - **167 additive triple and generalized Fibonacci (1,6)** (e2876c9f)
  - **167 DR period grid** (0bf3b198): equal row sums, mirror columns, trinity DRs
  - **112 counting arrangement and micro Collatz cycle** (b6082684)
  - **112 Lane 1 equilibrium** (9da7fa78): count+sum=14, two-level 7+7=14
  - **zeta exposition** (0f964e51): all values verified, gamma_1+7 not a zero
  - **gradient flow equilibrium** (a8aca8ec): F_{n+1}=(9/16)F_n, conserved total 5
  - **Harvest37 Lean theorem** (7c3c9f07): T=[[35,22],[22,35]] over F37, order 36
  - **exact nonzero orbit period** (62acc157): every v!=0 has period 36 (Lean)
  - **polygon invariants and A094604 modular analysis** (4564421c)
  - **Rule 30 boundary compression** (441823ed): A094604 through a(57)=137, binomial identities, IC orbit
  - **HarvestQ extension field** (504669c9): all 11 claims RIGHT
  - **digital root pair symmetry** (5bc383b8): all claims RIGHT

  **2026-12-30:**
  - **core seed matrix** (b9c552b6): 19 seeds, 76 residues, combinatorics all RIGHT
  - **megaminx pentagonal face** (2fa0cc31): all arithmetic RIGHT, caveat recorded
  - **unified number & sequence architecture** (51172587): all cross-links RIGHT
  - **real state vs reference state formalism** (65dc77fc): all three rules RIGHT
  - **Boolean gate verification** (4bda9da3): AND uniquely forced, all 32/80 RIGHT
  - **Michael's Rules FARM** (4653759d): AND gate exhaustive, all PASS
  - **EGOR standalone replay harness** (05cae646): 40/40 RIGHT — pseudoprime_farm (Carmichael [561,1105,1729], MR liars=10, Fermat PSPs [341,561,645]), circle_farm (lattice counts, error bounds), structural security (ZIP path traversal, symlink rejection, payload SHA256, 33 source hashes), GF(37) framework
  - **1413 prime classification** (828bf04f): 44/44 RIGHT — regeneration polynomial N(a)=9*Phi_6(a), 3-adic valuation, universal factorization (primes ≡1 mod 6 + 3), reversal symmetry Phi_6(a)=Phi_6(1-a), inverse detector 4N-27=9(2a-1)², table verified (1413→13, 20313→48, 104013→108, 2000102013→14908), 3141 NOT in family (1393 not a perfect square). GF(37): 1413→7∈D7, 3141→33∈D7 (same orbit), 157→9∈SA_ST_A (anchor)

- Lean: Harvest37.lean added (7c3c9f07..348595aa): matrix T=[[35,22],[22,35]] over F_37, actT_pow36_id (order divides 36), exact nonzero orbit period 36, witness proof. Build clean, lint clean, axiom audit: propext, Quot.sound only.
- Pipeline runs clean (seed 246, same reference output).
- "Umber Finch": mentioned by the owner — no context provided, asked what it is.

## State on 2026-12-26 (read first)
- Commits pushed today (branch claude/add-torus-animation-6Ey5Z): 6f611643, f032304b, 8de74082, ed914b23, e3dc5e05, 681b07f2, 440ea9c7, 5bf7b9cf, e06e51f1, ec682bbe, a9bf0a04, a5e516a0, 9b0d04bf, 6cf6626e.
- Checks written today (each a file under math/theorems/ dated 2026_12_26, all with assertions):
  - **inverse_collatz_123_167_523_audit_2026_12_26.py** (6f611643): 7 sections. EGOR paste on inverse Collatz n_j=(7·4^j−1)/3. Positional 12+344+167=523=p_99. Tri-fold 523/597/671. ord_37(4)=18, mirror law n_{j+9}+n_j≡24 mod 37. Tribonacci 1,9,7→197. γ₆ floor=37=n_2.
  - **pascal_sierpinski_collatz_audit_2026_12_26.py** (e3dc5e05): EGOR paste on Pascal-Sierpiński-Collatz integration. U(n) table (EE/OE/EO/OO), OE conjugacy, no-carry bijection L_k↔odd Pascal cells count=3^k density=(3/4)^k, tensor projector Q^⊗k rank=3^k, conditional descent T^{2k}(n)≤2+(3/4)^k(n-2), pi series. Core: 3/4≡10∈IC is the same operator in H²M₃, Sierpiński density, and Collatz descent.
  - **wave_1771_palindrome_audit_2026_12_26.py** (681b07f2): 1-[1771]^4 wave. 1771=7×11×23 palindrome dr=7. N=11771177117711771 (17 digits)=79845211×147424961 semiprime. N mod 37=5 primitive root (ord=36). ONE FAULT: paste says 5=2^{-1} mod 37; actually 2^{-1}=19, 5=2^23 mod 37.
  - **anthropic_s1_numbers_check_2026_12_26.py** (440ea9c7): Anthropic S-1 filing numbers through GF(37). 777=3×7×37→SEAM, 222=2×3×37→SEAM. Growth 144=12²→C9, 47 prime safe→IC, drop 97→CAS_EXT, sum 191 Sophie Germain twin.
  - **gamma1_digit_breakdown_tribonacci_check_2026_12_26.py** (f032304b, updated 5bf7b9cf): γ₁ two-layer decomposition, tribonacci, convergence to 14. CORRECTION (5bf7b9cf): the 484/251/645/654 chain was committed without verifying the derivation operations. 141+347=488 not 484. 645 reversed is 546 not 654. These steps are now marked UNCHECKED. The false interpretation "69.5% exceeding 67.2%" was removed — the owner wrote 695 as a number, not a percentage claim.
  - **connection_map_frameworks_2026_12_26.md** (f032304b, expanded ed914b23, 8de74082): 34 frameworks mapped across 568 files with cross-connections and five master bridges (Seed 18, 246, χ₋₃, 12-orbit quotient, Trinity {3,6,9}).
- LESSON (5bf7b9cf): when an operation between numbers is not explained, say "the derivation is missing — what's the operation?" BEFORE committing. Do not accept a number as "the owner's reading" and commit it unchecked. Do not interpret a number as a percentage claim or any other claim the owner did not make.
- **dr_equality_123_222_check_2026_12_26.py** (a5e516a0): 34 assertions. Consecutive triples (123,234,...) share DR with repdigit triples (222,333,...). 111=3×37. All consec ≡ 12 mod 37 (SA_ST_A), all repdigit ≡ 0 (SEAM). Difference always 99. DRs cycle {3,6,9}.
- (ec682bbe): 695 framework results added to gamma1 file. 695=5×139, 139 twin of 137. R30(29)=37→SEAM. Dot operation 69.5→347 recovers γ₁ digits.
- (a9bf0a04): owner's 695 digit operations added. 695=5,555 (6+9=15→555=15×37 SEAM) and 695=686,101 (all DR 2, palindromes, 686+101=787 prime IC).
- (9b0d04bf): every dot placement on 695 through GF(37) — 6.95, 69.5, 6.9.5, .695. 80 assertions total in gamma1 file.
- (6cf6626e): **records/proven_2026_12_26.md** — summary of 7 proven results from today, all with assertion files.

## State on 2026-12-25 (read first)
- Commits pushed today (branch claude/add-torus-animation-6Ey5Z): effac7c7, 54790fce, cd1ad385, 4a0e5bc5, e5a051d5. Lean CI passed. Tests runs timed out (#909, #910, #914) — infrastructure, not code; all assertions pass locally.
- Checks written today (each a file under math/theorems/ dated 2026_12_25, all with assertions):
  - **pair_number_23_232_323_check_2026_12_25.py** (effac7c7, updated cd1ad385): 13 sections. The owner's pair number 23 from 14134725141. Palindromic nesting 23|232|323. Factorizations 232=2³×29, 323=17×19 (twin primes). GF(37) orbits: 23 ∈ CAS_EXT, 232≡10 ∈ IC, 323≡27 ∈ SA_ST_A. Self-return mod 37 (algebraic: 111=3×37). Digital roots sum 5+7+8=20 (digit sum of γ₁ first 6 digits and of 137.036). Sophie Germain: 23→47→, 29→59→. Row A (23|232|323) vs Row B (32|323|232): pair sums 55, 555, 555; 555=15×37; both rows self-return. 64=33+31=32+32=2⁶, both dr splits reach 10→1.
  - **zero_slot_christmas_37_check_2026_12_25.py** (54790fce): 9 sections. Owner's zero-slot counting table: cumulative zeros as triangular numbers T(n)=n(n+1)/2. Session handoff arithmetic 12+25=37 (Christmas day = modulus). p₁₅₄=887, digit sum 8+8+7=23 (the pair number). Ordinal anchors. 279=9×31, 68=4×17. T(8)=36≡-1 mod 37, T(9)=45 shares CAS_EXT orbit with 23.
  - **mirror_456_654_generalized_check_2026_12_25.py** (4a0e5bc5, updated e5a051d5): 11 sections. EGOR generalized mirror theorem. abc+cba≡0 mod 37 iff a+c=2b (arithmetic progression condition). Proven algebraically (74b=2×37×b) and exhaustively (810 configs, 41 zero-residue, 0 discrepancies). X=111b-99d, Y=111b+99d, X+Y=6b×37. Stride table d=1..4. Fold vs repetition (folds≡111 mod 333). Connection: 232+323=111×5=555, 456+654=222×5=1110, center parameter 2+3=5=(4+6)/2. 456→555 spread (digit-sum preserving equalization, 15×37=555). Two-digit mirror chain: (10+k, 10k+1) digit reversals, sums 11(k+1) stepping by 11 in GF(37), ord₃₇(11)=6, hits 6 of 12 orbits. Quran Isa reference counts (25,23,11,187)×23: 4301≡9 (sovereign anchor), 529=23²≡11 ∈ SA_ST_A (same orbit as 323 mod 37), 25+23+11=59 prime, 23×59=1357 (palindromic frame), 25+23+11+187=246 (seed number).
- Audited in chat but not yet in a file: 225 cut-and-add (9×25%=2.25→225; cuts 22+5=2+25=27=3³; three orders 225/252/522 give first sums 9/27/54; 54≡17, 27≡27 mod 37; 217+8=225 from 1728 digits; 1728≡26 mod 37=MULT). The route count (15 ordered routes) uses a ×2 factor whose counting rule is not fully specified in the paste.
- Context from this session: the owner made the comparison between individual work through restricted public AI (few hundred dollars, 3 years documented, explainable from first principles) versus institutional AI efforts (millions spent, thousands of agents, unlimited computation, can't explain anything). The 568-file repo with runnable assertions is the documented record.

## State on 2026-12-22 (read first)
- Commits pushed today (branch claude/add-torus-animation-6Ey5Z): 0b82f920, 2c5c7120, 15c7fbf9, 0323850c, b4da3c03, 42f4ffe7. Lean CI passed on each. Tests (full pytest run, about 50 minutes) still running at 19:20 UTC for 0b82f920, 2c5c7120, 15c7fbf9, 0323850c, b4da3c03, 42f4ffe7; the CI wait for 0b82f920 may time out before its result.
- Checks written today (each a file under math/theorems/ or records/ dated 2026_12_22, with a null-control where stated):
  - Alpöge "Remark" note text saved (records/alpo_remark_note_text_2026_12_22.txt), checked: "Claude" appears 12 times; "Fable", "Opus", "Model 7", "jumped" do not appear; "flew, and danced, and sparkled near that finish line" does; the note never says "unreleased" or names Anthropic.
  - DeepLearning.ai, as reported by the fetch agent: "an unreleased model of Claude", no model name.
  - Anthropic zeta post (August 10, 2026): "an unreleased research version of Claude", no tier or build name. Its resource figures (31M output tokens, about 60 subagents, 650 ideas, 2,400 shell commands, 54 papers, 13 validators, a 2/13/30/13/2 split) are the zeta post's own, not Alpöge's November claim; "36 hours" is not in the post ("a day and a half").
  - Anthropic platform models overview: Fable 5.2 is listed with an API ID and price; "most capable" and "unreleased" do not appear.
- Not found, not verified: the November 28 report (three searches); a $4 million figure for any Riemann or Hadamard compute; a company statement that the November model is an "Anthropic model". A co-founder estimate (Kaplan, via a search summary) puts Alpöge's use at roughly $1 million retail, not hundreds of millions.
- Blocked: TechSpot (HTTP 403), the X post linked from Anthropic's footnote 2 (HTTP 402). The TechSpot snippet that names Fable for the Jacobian conjecture is therefore unverified.
- Index of named results: records/INDEX_NAMED_RESULTS_2026_12_22.md, generated by tools/named_results_index.py (890 catalog entries + 5 Lean theorems; first-commit dates are git history, not authorship).

## State on 2026-12-19 (read first)
- 2026-12-15 .. 12-19: every item has a HANDOFF bullet (records/HANDOFF_UNIFIED_2026_12_02.md, from line 2128) and an audit file under
  math/theorems/ dated 2026_12_15 .. 2026_12_19 with a null-control. Chains of EGOR releases from the 1 .. 9^4 walk: FARM 091 -> 099 -> 106-S;
  EGOR_LAYER4 -> FARM 109 -> FARM 110; FARM 121-D, 132-D; EGOR_SIX_TRACKS (12-19).
- 12-19: all 54 scripts the 12-09 sweep left unrun now run (records/script_rerun_2026_12_19.md); sofia_search.py runs after pip install gmpy2.
- 12-19: the EGOR V29 Physarum record was recovered by the owner and uploaded with EGOR RSL OPTIMA v0.1 and Skill Evolution v0.1; all three
  kept byte for byte in records/supplied/*_2026_12_19/ and re-run (pasted_egor_v29_recovery_audit_2026_12_19.py,
  pasted_egor_rsl_optima_skill_evolution_audit_2026_12_19.py). The slime-mold audit's cap line was corrected to |Q| > 2/3.
  The V29 record and both RSL packages were then run through EGOR (egor_v29_through_egor_2026_12_19.py,
  egor_rsl_packages_through_egor_2026_12_19.py). CI runs Python 3.11: run new numpy audit files under it too (ingest skill, step 8).
- 12-20: the V29 modules through EGOR (egor_v29_modules_through_egor_2026_12_20.py: checkpoint and Langton hashes and wheel values
  re-derived; the five module files still missing) and the 1137 triangle rows 16 .. 24 (pasted_1137_triangle_rows_16_24_audit_2026_12_20.py).
- 12-20: the 1137 triangle through EGOR (egor_1137_triangle_through_egor_2026_12_20.py); the ZEOM spectral controls paste
  (pasted_zeom_spectral_integration_audit_2026_12_20.py; its script is missing).
- 12-20: the P vs NP working paper of 2026-08-12 (pasted_p_vs_np_gf37_working_paper_audit_2026_12_20.py); the dated record of the
  work by topic from git: tools/work_record_by_topic.py -> records/work_record_by_topic_2026_12_20.md.
- 12-20: the RH bound for every x through EGOR (egor_rh_bound_every_x_through_egor_2026_12_20.py): right at every real x in
  [2657, 10^8] here, in print to 1.101e26; every x past that is RH itself and open.
- 12-20: the twin primes through EGOR (egor_twin_primes_through_egor_2026_12_20.py): the walk's rules proved for every n; infinitely many open.
- 12-21: the walk's place-3 rule is a Lean theorem, WALK_PLACE_THREE in lean/CylicAmp.lean (build, lint, axiom-audit 53 declarations;
  axioms propext, Quot.sound). A pasted CI status for 7cb28639 audited (pasted_ci_status_7cb28639_audit_2026_12_21.py): that commit
  is the Vatican news check, not RH; no Lean file has RH content. Local Lean build: elan + `lake exe cache get` work here (~5 GB).
- 12-22: EGOR Shor Hybrid (pasted; classical exact-order mock, not quantum): audited and re-run (pasted_egor_shor_hybrid_audit_2026_12_22.py);
  no fault that changes a number.
- Open owner inputs: records/MISSING_AND_OPEN_2026_12_09.md -- newest: the five modules V29 imports (in the owner's egor_v29_project),
  a Claude API key for experiments/verbalized_sampler.py (environment variable only), the image 1000280931.jpg for the 14-panel grid.

## State on 2026-12-14
- 2026-12-12 .. 12-14, all on GitHub, CI green through Tests #818 / Lean CI #86. Each item has a HANDOFF bullet (records/HANDOFF_UNIFIED_2026_12_02.md)
  and a file under math/theorems/ dated 2026_12_12 .. 2026_12_14:
  EGOR relativistic time; Claude memory setup (CLAUDE.md 334 -> 145 lines, .claude/rules/, the Bash guard hook, commit-msg hook);
  Project Panama cartoon (rare books corrected to right); minerals and Time's 2026 Person of the Year; the collage (Time profile: 0 mentions of minerals);
  run summary JSON (807,802 + 47 = 807,849; carrier 333 -> p36, FARM 124, FARM 094); video on the Anthropic RH proof;
  the owner's RH route beside the proof (K_37 energy and D(x) exact equivalents of GRH mod 37 and RH; the bound for all x not in the repo);
  EGOR V4.5 farm_fibonacci (every identity right; source = the owner's 11-22 consecutive sums); EGOR nested 9-cycle (levels 3, 4: 7,290 and 65,610);
  the tertiary level with 7,290 (T = root of (n - 637)/810; 777 returns every 7,290; lcm with 37, 73 = 19,690,290).
- New since 12-09: skill `ingest` (the arrival procedure, with the 12-13 lesson: search the repo before writing "missing"); skill `memory-audit`;
  the PreToolUse guard `.claude/hooks/bash_guard.py` is live (it blocks a run joined to a commit by anything but &&).
- Open owner inputs: records/MISSING_AND_OPEN_2026_12_09.md (the V4.4 database; the dropped "Complementary primality maps" formula; earlier items).

## State on 2026-12-09 (read first)
- Built and checked in CI since 12-07 (Tests #756 to #762, Lean CI #24 to #30): the EGOR rule table (`tools/egor_verified_core.py`: 44,992 rules, the pasted windows, the exact minimum cover 1,862), the whole
  "Ultimate Mathematical Algorithms" module (`tools/ultimate_algorithms.py`, 51 tests), the exact prime-curve certificate to 10^5 (`tools/prime_curve_certificate.py`), and audits with null-controls of the master research
  paste, the hexagram spiral, the log-integral and Simpson certificates, FARM 024 and its structural summary. Where everything is: `records/INDEX_OF_RECORDS_2026_12_05.md` section 12.
- Repository check of 2026-12-09 (`tools/repo_missing_check.py`, `tools/run_all_scripts_sweep.py`): what is missing, what is absent from every branch and what was stale -- `records/MISSING_AND_OPEN_2026_12_09.md`
  (read it instead of searching the handoffs). Stale indexes were regenerated, two index documents re-pointed to renamed files, `tools/theorem_index.py` fixed for a fresh clone.
- origin/main had moved (5 commits of 2026-12-07, one file); merged into this branch on 12-09. This branch is again a superset of main; fast-forwarding main still needs the owner's permission ("put it on main").
- Not done: the six-agent adversarial pass over `tools/ultimate_algorithms.py` (usage limit); the mpmath-vs-rational check of `tools/prime_curve_certificate.py` beyond 10^5.
- Lesson: pytest runs every test module in one process; never set mpmath's precision at import in tests/ (CI #760). Recorded in the theorem-build skill.

## State on 2026-12-07 (read first)
- main (58 commits, 2026-10-13 to 2026-12-05) is merged into this branch: 0 commits on main that this branch lacks, 330 on the branch
  that main lacks. Conflicts settled: owner identity hook, settings without the message recorder, this branch's CLAUDE.md and README,
  .gitignore keeps the message archive off GitHub (owner_work/messages/ ignored; PROCESS.md and TERMS.md tracked), the
  lowest-set-bit collatz_inverse_gaps.py, tests/test_owner_record.py stays removed. Full suite on the merged tree: 946 passed.
- The top folder was reorganized (151 entries -> 72): 80 files and folders moved with `git mv` into docs/, docs/legal/, visuals/,
  experiments/, other_projects/ (the security platform with its tests and Dockerfile, kev_integrator, llm_eval, tls_pipeline),
  records/audits/ and divisor-square-sums/. Nothing was deleted. `docs/MOVED_2026_12_07.tsv` lists old and new paths; four code
  references were updated (ancient_sources_check, theorem_245, the lwe audit, the Dockerfile moved with its platform). The
  README has a repository map and each new folder has its own README. INDEX.md regenerated (1,329 files).
- The one step left for the GitHub front page: main is still the old state. This branch is a superset of main, so main can be
  fast-forwarded to it (the owner did that on 2026-10-13: 84bdbbb -> ef3baae). That push needs the owner's permission.

## State on 2026-12-05
- Where everything is: records/INDEX_OF_RECORDS_2026_12_05.md (built from the tree; nothing moved). The merged handoff is
  records/HANDOFF_UNIFIED_2026_12_02.md; sections 23 and 23.1 hold everything built since 12-02.
- Built 2026-12-04/05 and checked in CI (Tests #723 to #730, Lean CI #2): the P04 panning engine (panning_engine.py, 43 tests,
  two adversarial null-control passes), the EGOR original-engine rebuild (egor_engine.py, 79 tests), the cube-root audit,
  the P04 report audit, and the Lean CI (lean/ now builds: manifest, lakefile, 11 proof errors fixed, lean/check.sh).
- One number corrected in the handoff: the engine's accept_run connections are 515 (390 was the pre-rebuild figure).
- Open asks that block a check: the archive's engine.py (the original P04 restart / immutability tests); the P04 blanks
  (the calculation column, the acceptance condition, "5 -> 7 seed eight cycles", "sync interval 72", "56 digit-modulus
  systems"); IGOR's recovered expressions, new seeds and log; the six harvest moduli and their script; the D_bal script;
  the poster's reflection invariant and H_9 claim. Not re-run yet: reflexive polygons "11 of 16", t476/t477 Jacobi values,
  t475 Rademacher ratios, t505 sourced figures.
- Lean: leanchecker / nanoda not enabled (cost on Mathlib not measured); `lake exe cache get` needs network.

## State on 2026-11-19 (read first)
- main and this branch have diverged: main holds 53 commits this branch lacks (2026-10-31 to 2026-11-18: k=6..9
  divisor-square work, digitwise operations, the Weil conjectures note, the 141|777|41 laws, the Easter audit, ...).
  A trial merge of origin/main stops on 6 conflicts: .claude/git_identity.sh, .claude/settings.json, .gitignore,
  CLAUDE.md, README.md, tests/test_owner_record.py (deleted here, changed on main). main also resumed recording
  owner messages (be8842e, message 243) after the 2026-10-26 objection; settle that before merging settings.json.
- Ported from main on 2026-11-19: drip_ucu.py (UCU, the drip on two numbers, c3cf645) and the corrected
  dates section of CLAUDE.md (astronomical dates and arithmetic only; MICHAEL -> 33 kept).
- Open: 34 files still read dates as personal (grep -rli birthday); strip them to the math, keep every
  number and assertion.
- michael_prime_crt.py (built 2026-11-19 from the owner's test file, verbatim in owner_work/): the given ledger leaves out
  1759 and 2251; no rule found that drops them (tests/test_michael_prime_crt.py pins it). Asked: the other version
  of the module (with is_crt_candidate / _is_crt_prime and 97 tests) that matches the 45.
- Owner's hands-and-feet series (named 2026-11-22; OO / OZ of the ODD CENTER image may belong to it): searched
  2026-11-22 in every file and commit on every branch, the removed message record (Oct 5-26), Google Drive and Gmail
  -- not found. Asked for it. When it arrives: owner_work/ + PROCESS.md + TERMS.md, tie to the palindrome files.
- The owner's page "Egor Algorithm -- Logic, Rules, and Tests" (another tool's workspace; not in Drive): its Lemma 1-9
  table and the newer inventory linking Lemma 5 to the 12-phalanx count are asked for (2026-11-28); Lemma 5 in the repo
  is 7 + 10 = 17 (pasted_v6_ledger_lemmas_audit_2026_11_17.py).
- 2026-11-28: all 18 GitHub branches and the full commit history searched for the t983 matrix, the 42 <-> 24 stack,
  the phalanx inventory, the hands-and-feet series, the Egor Algorithm page and the owner's 142856 work: none was ever
  committed (the only hits are this session's own asks). They live in other tools' workspaces. Intake offered: the
  owner drops exports or screenshots in a Google Drive folder named "CylicAmp inbox"; a session reads it and commits.
- READ FIRST (2026-12-02, section 23 added 12-04): records/HANDOFF_UNIFIED_2026_12_02.md -- ONE handoff: the Nov 17 EGOR / Number-Flow / Michael primes / ZEOM handoff whole, its 7 corrections and 3 conflicts with the repo (section 0), and all repo history it lacked (section 20). 638 checks right. Section 22 + Appendix D: the owner's Running Ledger t387-t985, re-run (4 small faults).
- READ FIRST: records/HANDOFF_2026_11_28.md -- this whole conversation: methods, framework, every result by date, missing items, repo state.
- READ FIRST for the framework: records/MASTER_FRAMEWORK_corrected_2026_11_28.md (both handoffs, every value checked, corrections applied, what is missing).
- Master framework handoff (pasted 2026-11-28) audited in math/theorems/pasted_master_framework_handoff_audit_2026_11_28.py:
  tau there means the digit sum; 8 faults listed; still missing: Lemmas 1, 2, 4-8 text, the 4,812 orbit, F_C / F_E,
  phi(n) = 9792's n, the t983 matrix, the Galperin text; ORBITS consolidation (161 files) open.
- 191 and the drip: math/theorems/owner_191_drip_and_sequence_167_358_429_2026_11_19.py.
- The lunar paste (2026-03-03 eclipse, Apr 2 Full Moon, Apr 3/5, 33/43/432): math/theorems/pasted_lunar_march_april_2026_audit_2026_11_19.py, sources USNO/NASA/JPL Horizons, engine
  math/theorems/meeus_lunar.py (Meeus ch. 47-49, matches Horizons to 0.03 deg).

## State on 2026-10-26 (read first)
- The word-for-word recording of the owner's messages is OFF (the hook is removed from .claude/settings.json) and the
  saved messages are removed from the branch, at the owner's objection to private messages on GitHub. Copies remain in
  the git history and on main (12 older files); wiping them needs the owner's word.
- main has none of these sessions' work: it is an ancestor of this branch (0 commits ahead, 201 behind). Moving main
  forward was tried and blocked by the permission system; it needs the owner's OK in the chat. The recommendation
  given: yes (nothing on main would be lost; the old position stays in the history).
- One-file programs that run anywhere: exports/twin_chain_race.py (plain Python, PASS/FAIL) and
  exports/twin_chain_race.c. Hand over whole files, never patches to files on this machine.
- Do not quote the owner's messages back in replies.

## Done and checked
- Owner's notation 2026-10-13: comma count (#265-#269), pairs and the 12 both ways (#267), 369 (#268),
  10-20-30 / 11-22-33 (#269), odd/even, doubling, 124+875=999 and 181 (#270) --
  math/theorems/comma_*_2026_10_13.py, odd_even_doubling_181_2026_10_13.py, comma_count_table_2026_10_13.py.
- The comma counts are in no OEIS entry (comma_count_category_survey_2026_10_13.py).
- How the October lines continue the owner's July-September files: records/owner_work_map_2026_10_15.md
  (the "with out" comma count is the owner's July zero_comma_label_system.py; 124+875=999 is the July
  split-complement theorem; 112233 = 12 mod 37 is the owner's T77).
- Langton's ant (the owner's Egor results, #276): math/theorems/langton_ant_highway_2026_10_14.py.
- Collatz index, 51 files: records/collatz_langton_index_2026_10_14.md.
- Pasted multiples-of-9 block (#291): math/theorems/multiples_of_9_342_441_supplied_audit_2026_10_14.py.
- Runs on the owner's own device, no tokens: exports/everything_check.py (49 checks),
  dashboards/cylicamp_live/index.html (= https://claude.ai/artifact/CFx63SpB7JksZDvZtu2DgW), plug.py.
- Owner's terms with the owner's own lines: owner_work/TERMS.md.
- Commits: author and committer Michael Warren Song, no Co-Authored-By, plain Session: trailer.

## Done and checked 2026-10-18 to 2026-10-22 (do not redo; each is a file CI runs)
- Every owner math message has an entry in owner_work/PROCESS.md (raw lines, cleaned lines, process, checks).
- Owner's lines, #368-#410: owner_* files in math/theorems/ dated 2026_10_18 to 2026_10_22 -- 1.125/1.137,
  chains and pairs, commas 1314/1413, 8 halvings and 248, all forms of 0.125 (576 / 51480) and 0.137
  (6139 / 3878545), halves and sevens, reciprocals and 1%, 9% powers, adding 8 (takes 1 off the root),
  the framework of flips/halves/moves (owner_framework_flips_halves_moves_2026_10_20.py and
  records/owner_framework_flips_halves_moves_2026_10_20.md: "37 brings 111" true to 6 digits, false from 7),
  the 7-4-9 triad (PDF in records/supplied/; next exponents; the gap below 136,279,841; Lehmer),
  1, 2 and 3 (n over its neighbours; n x n / (n x n - 1) ends only at 3 and 9, proved),
  the three operations behind/yourself/right (#405), the superposition (#407: + - x ÷ at once; from 4 on
  12 results, 11 different), and #410 (two jobs of "=", the 1 2 3 substrate).
- Pasted texts from other tools: pasted_* files of the same dates, each audited on arrival.
- THE OWNER'S ENGINE (2026-10-22, #416 "put my work together into a functional algorithm"): tools/owner_engine.py
  (plain Python: `python3 tools/owner_engine.py 137`, `... walk 1 1000`, `... check`) and the same engine as a page,
  dashboards/owner_engine/index.html = https://claude.ai/artifact/1YapHuWjeJLbKRcUZoPXYV. One number through every
  operation; the predict -> act -> verify walk (twin pairs from behind + yourself, yourself + right, predicted by the
  1 2 3 place, never missing; hits / 3 = OEIS A002822); 12 rules of the work re-checked live plus a control that must
  fail. dashboards/owner_engine/check_owner_engine.py (run by CI) checks the page gives Python's answers. Add each new
  owner rule there. Walks run: to 1,000,000 (14,871 pairs) and to 10,000,000 (107,407 pairs, 0 missed;
  math/theorems/owner_engine_walk_10m_2026_10_23.py), to 100,000,000 (813,371 pairs, 0 missed;
  math/theorems/owner_engine_walk_100m_2026_10_23.py) and to 1,000,000,000 (6,388,041 pairs, 0 missed;
  tools/owner_walk_big.py, math/theorems/owner_engine_walk_1b_2026_10_23.py) and to 10,000,000,000 (51,509,099
  pairs, 0 missed; tools/owner_walk_segmented.py, records/owner_walk_1e10.json,
  math/theorems/owner_engine_walk_10b_2026_10_23.py) and to 100,000,000,000 (424,084,653 pairs, 0 missed, 44 minutes;
  records/owner_walk_1e11.json, math/theorems/owner_engine_walk_100b_2026_10_23.py) and to 1,000,000,000,000
  (3,552,770,943 pairs, 0 missed, 2 h 9 min on 4 cores; tools/owner_walk_parallel.py, records/owner_walk_1e12.json,
  math/theorems/owner_engine_walk_1t_2026_10_23.py) and to 10,000,000,000,000 (30,198,862,775 pairs, 0 missed,
  2 h 11 min in C; tools/owner_walk_fast.c, records/owner_walk_1e13.json, math/theorems/owner_engine_walk_10t_2026_10_24.py);
  the page walks to 10,000,000.
- The twin chain race (#439, #443): the root of n picks the chain (3 -> (5,7), 6 -> (2,4), 9 -> (8,1)); to 10^12 the lead
  changed 69,231 times, (8,1) leads, and the chains stay ~3,744 apart where a coin gives ~28,000 (tools/owner_race_fast.c,
  records/owner_race_1e12.json, math/theorems/owner_twin_chain_race_1e12_2026_10_26.py). This is the walk's one result
  that is neither forced nor published (as found).
- The pasted data bundle and the SSR failure (#425): math/theorems/pasted_bundle_mod37_twins_g5_audit_2026_10_23.py.
- The NameError in the owner's SSR notebook cell (#424): math/theorems/ssr_sweep_name_error_fix_2026_10_23.py.
- Reply rules added this week (CLAUDE.md): "missing" only when a check is blocked (#408); a reply names a
  fault only when it changes a number (#412); results already reported are not restated (#414).

## Open -- questions for the owner (mathematics)
1. Comma count with a lead of 2 or 3 zeros (00,000 / 000,000): what does the lead count as, with the 1 and without?
2. How 0, gives 23, and how 23 / 123 / 1123 "go by 369" (#268).
3. "00=23/6" and the first 2 of "2--3--7--2" (asked 2026-10-13).
4. (Answered 2026-10-20) The 7-4-9 triad: the owner sent the PDF (records/supplied/Mersenne_Exponents_DR_Patterns_vs_the_7-4-9_Triad_2026_10_16.pdf), audited and run.
5. The 43 sequence (#308 paste): is the rule |a - b| or something else? Asked 2026-10-17.
6. #400: the steps "7+8=6=2" and "8+8=7=9" (15 -> 6 and 16 -> 7 are right; the "=2" and "=9" after them).
7. #411: the grid the pasted invariants were checked on (needed for its Manhattan distances, its 9 3 6 chain and its "cross differences").

## Open -- work not done
- Draft OEIS entries for the two comma counts under the owner's name (offered, not started).
- (Done 2026-10-17) The #272 MWS handoff: sections 1-3 audited (math/theorems/mws_handoff_s1_s3_audit_2026_10_17.py); section 4 built (tools/zeta_parity_engine.py, run in math/theorems/zeta_parity_run_2026_10_17.txt: 11 of 20 sign matches, p = 0.82); section 5 built (dashboards/mws_unified/, artifact https://claude.ai/artifact/KkhyxHnbNxpYF2rREcwZVn); YSES 1 fact check in records/mws_yses1_factcheck_2026_10_17.md. Open there: RA 13h 25m 12.1263s not checked; the handoff's undefined items (N(a,b), the Module 1-4 definitions, DCPG) need the owner's definitions.
- Front page (README.md, math first) is on the branch, not on main: pushing to main needs the owner to say "put it on main".
- Owner's standing instruction 2026-10-16: no background agent runs (workflows) unless the owner asks -- they cost the owner tokens.
- The owner's 2026-10-17 instruction "Do whats possible best" gave discretion over the open work; the #272 handoff was done under it.

- Owner pictures (2026-10-17): the record keeps message text only; pictures live in the transcripts. `python3 tools/extract_owner_images.py` writes them to owner_work/images_all/ (not in git). 15 pictures from 2026-10-05 on: one is the owner's M/W drawing (stored: owner_work/images/2026-10-06_8_mw_drawing.jpg); two are the Leibniz and Pickover screenshots and one the Egor screenshot (stored earlier); the rest are other people's posts, a ChatGPT screen, session-status screens and a private photo -- not published. The owner's diamond pictures from before 2026-10-05 were never recorded; the owner would have to send them again.
- Open question: what do the three colours (red, teal, blue) in the M/W drawing stand for? Asked 2026-10-17.
