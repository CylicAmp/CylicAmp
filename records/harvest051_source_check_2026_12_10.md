# HARVEST 051: the claims checked against the three cited pages (2026-12-10)

Method: six web agents. Each page was read by one agent, then fetched again by a second agent told to refute the first agent's verdicts.
Both Waterloo PDFs were then read here in full (pdftotext). The PDFs: rh-outline.pdf, "Version 1.5.7, 29 November 2026", 2,713 text lines;
zeta-paper_v2.pdf, "Version 2. Working draft, 22 November 2026; revised 9 December 2026", 15,957 text lines.
Pages: Lean community blog post "Lean verification of the Riemann Hypothesis" (stamp 2026-11-21 13:55); math.mit.edu/~drew/grh/ and
/~drew/shortgrh/ ("Page last updated 2026-11-27 17:27 UTC"); www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ (no page stamp).
Earlier record: `math/theorems/pasted_nature_rh_two_proofs_audit_2026_11_30.py`.

Verdicts, with the page that settles each one:

| claim in the paste | verdict | what the page says |
|---|---|---|
| 20 Nov: Alpöge releases the original Lean proof, with Claude | right | Lean blog: "On November 20, 2026, Levent Alpöge released a proof of the Riemann Hypothesis as a Lean library comprising 17 million lines of code." Waterloo: "a proof, found with Anthropic's Claude, of the Riemann Hypothesis and of the Generalized Riemann Hypothesis for Dirichlet L-functions" |
| 21 Nov: Lean FRO and the Mathlib Initiative certify statement and proof | right | Lean blog, joint post, 2026-11-21 13:55: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct." |
| 25 Nov: Luke Sernau and collaborators release a shortened formalization | right | Waterloo names him and the date; MIT shortgrh: "Source: github.com/lsernau/grh-lean, commit 72fead10, published 25 November 2026" |
| 26 Nov: independent verification of the compact edition passes | right | MIT shortgrh: compact edition, lake comparator --paranoid, exit 0 at 00:49:14 UTC (remote) and 01:39:22 UTC (local) on 26 November, "passed independently on two machines" |
| 9 Dec: Rubinstein revises the guide | right | zeta-paper_v2: "Version 2. Working draft, 22 November 2026; revised 9 December 2026" (265 pages) |
| 17.37M lines of Lean source | right | MIT: "175,187 files and 17,374,215 lines, of which 15,531,759 are code" |
| compact formalization 76,000 lines | right | Waterloo "about 76,000 lines"; MIT: compact edition 794 files, 112,827 lines, of which 76,149 are code |
| "approximately 229x smaller" | **wrong** (on no page) | 229 divides the original's ALL lines by the compact's CODE lines (17,374,215 / 76,000 = 228.6). Same kind of line on both sides: 154x for all lines (17,374,215 / 112,827 = 153.99), 204x for code lines (15,531,759 / 76,149 = 203.96) |
| 175,187 modules | right | MIT and Waterloo: "All 175,187 modules compile" |
| three standard axioms | right | MIT: propext, Classical.choice, Quot.sound, for the five headline theorems ("15 axioms in the environment, all in Init") |
| statement alignment: exact match with Mathlib | right | Lean blog: comparator and con-leche --compare confirm the theorem "is exactly Mathlib's statement of the Riemann Hypothesis" |
| compilation: all original modules accepted | right | MIT: 175,187 modules, zero errors, finished 16:43:21 UTC on 20 November (Lean v4.33.1, Mathlib v4.33.1) |
| independent kernels accept | right | Lean blog: Lean's kernel, con-leche, con-ron and checkers in other languages; MIT: nanoda, lean4lean, con-ron |
| Robin and Lagarias inequalities derived | right | MIT: robin_inequality and lagarias_inequality from riemannHypothesis via Robin1984, and cyclotomic_corrected_ideal_robin from the GRH statement |
| compact proof: all six kernel checks passed | right | Waterloo, result of 26 November 2026: "all six kernels", "All checks passed. All 794 modules compile" |
| scope: Dirichlet L-functions, not every Hecke or automorphic L-function | right | MIT: "GRH here means Dirichlet L-functions: all moduli and all characters"; Dedekind zeta, Hecke and automorphic L-functions excluded |
| arithmetic consequences have elementary statements, proofs through the analytic development | right | MIT: the statements contain no zeros; the first two follow from riemannHypothesis, the third from LFunction_eq_zero_re |
| Waterloo seeds: imaginary quadratic fields, inert primes, zero-density, weighted prime-power sums, theta lifts | right | Waterloo page and rh-outline.pdf (abstract: "a one-sided bound for a sum over the primes inert in an imaginary quadratic field", "a zero-density estimate for quadratic twists", "iterated theta lifts"); zeta paper: "a weighted sum over prime powers" |
| Waterloo seed: Robin's inequality | **wrong source** | not on the Waterloo page and not in either PDF (0 hits for "Robin" in 18,670 lines); it is on the MIT page, as a derived consequence |
| the shorter exposition reduces RH to a one-sided estimate on inert primes in an imaginary quadratic field | right | rh-outline.pdf abstract, Steps 1-4 |
| central supporting results rest on the Lean, not on human-readable proofs | right | outline: Theorems A, B, C are not proved there; zeta paper: "None of the thirteen hypotheses is proved outright here." |

What the outline adds for the paste's next target ("the Eisenstein lattice connecting 13 and 37"), rh-outline.pdf section 2 and (6.9):
"Fix Q = 18480 = 2^4 * 3 * 5 * 7 * 11, phi(Q) = 3840, and a prime d = 9239 (mod Q). Then d = 7 (mod 8) and d = -1 (mod p) for p = 3, 5, 7, 11 ... K = Q(sqrt(-d))";
"(6.9) every prime dividing q splits in K", with 2 and 3 always dividing q. In the Eisenstein field Q(sqrt(-3)), 2 is inert and 3 ramifies, so it is not
one of the proof's fields. The first admissible d are 9239, 46199, 64679, 138599, 230999. In Q(sqrt(-9239)): 2, 3, 5, 7, 11, 13, 17, 37 split;
19, 23, 29, 31 are inert. (Computed in the audit file.)
