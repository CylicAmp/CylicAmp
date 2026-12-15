# Pasted page: "Verification of the Alpöge–Anonymous–Claude Lean proofs" -- as given, 2026-12-15

Arrived in the owner's message under the owner's one word "theft". The page text is
third-party (author named on the page: Andrew Sutherland, MIT, "checks run with Claude
Code"; "Page last updated 2026-12-14 16:28 UTC"). Kept here as its claims and its two lists,
which are data. Audit: `math/theorems/pasted_sutherland_lean_verification_audit_2026_12_15.py`.

Claude is Anthropic's model; the page's title credits "Claude" as a co-author and says its
checks were run with Claude Code. This record was made in a Claude Code session.

## Claims on the page, as given

- "Independent checks of the 15 Lean projects received on 12 December 2026, against the 41
  statements published on 7 December (statements_only.tar.gz)".
- Each project "is built in a sandbox and its theorems are compared with the published
  statements and rechecked by several independent proof checkers".
- "Together the 15 projects come to 100,327 modules and 14,577,554 lines of Lean, on top of
  Mathlib."
- Related: "bridges from the published abc and ERH statements to the corresponding
  statements of Formal Conjectures; RFC 3161 timestamps of the logs, the inputs and the
  export hashes, taken on 13 December 2026."
- "The Lean source, exactly as we received and checked it: 14 tarballs (225 MB), with their
  hashes."
- Statements: "the 41 Lean files Alpöge published on 7 December 2026: statements_only.tar.gz
  (sha256 8320c39d8c43ba74…)" (the hash is cut off on the page as given).
- "All 41 published statements are proved in these projects: each has one or more theorems in
  the proofs whose statement is the published statement or, for 15 of them, its named parts."
- "41 of 41 statements pass every check that has finished, none fails a check. For every
  target the comparison with the published statement passes, the proof depends only on Lean's
  three standard axioms, and Lean's kernel accepts it."
- "Some checkers reached limits of their own on some targets (step budgets, recursion or stack
  depth), without rejecting anything".
- "These checks show that Lean accepts proofs of the published statements. Whether those
  statements say what is intended is a separate question, not settled here."

## The 41 statements, as given (number, statement, theorem(s) with project, result)

1 AbcInequalityFields -- .Statement (13) -- pass
2 AbcInequalityRationals -- .Statement (11) -- pass
3 AbcInequalityRelative -- .RelativeForm (13); .AllDegrees (02) -- pass
4 ArtinHolomorphy -- .Statement (zeros) -- pass
5 BogomolovMiyaokaYau -- .Statement (02) -- pass, a checker reached a limit
6 BombieriLangConjecture -- .BombieriLangBound (05); .LangVojtaFiniteness (01) -- pass, limit
7 BombieriLangHeights -- .FromEquations (04); .WithForms (05); .ExplicitlyComputed (09) -- pass, limit
8 BombieriLangHypersurface -- .Statement (04) -- pass, limit
9 ClassGroupsAndFields -- .Statement (11) -- pass, limit
10 DedekindConjecture -- .Quotient (zeros); .Compositum (zeros) -- pass
11 EffectiveFaltings -- .Statement (02) -- pass
12 EffectiveFaltingsCosets -- .AckermannBounds | .CutOutInWeight | .Statement (05) -- pass
13 EffectiveMordell -- .Statement | .JointStatement (03) -- pass
14 EffectiveMordellSharp -- .Special (03); .AllDegrees (06) -- pass
15 EffectiveRidout -- .Statement (03) -- pass
16 EffectiveRoth -- .Statement (11) -- pass
17 EffectiveShafarevich -- .Statement (02) -- pass
18 EffectiveSubspace -- .Statement (11) -- pass
19 ErdosSzemeredi -- .Statement (03) -- pass, limit
20 ExtendedRiemannHypothesis -- .Statement (zeros) -- pass
21 FourTermEquation -- .Bound (12) -- pass
22 FueterPolyaConjecture -- .IntegerStatement (07); .RationalCase (05) -- pass, limit
23 FueterPolyaExplicit -- .Statement (03) -- pass
24 HeightConjecture -- .Statement (03) -- pass, limit
25 LangSilvermanConjecture -- .Statement (01) -- pass, limit
26 MordellPlaneCurves -- .Statement (11) -- pass
27 PolynomialValues -- .FewValues (07); .Sectors (07) -- pass
28 SerreUniformityQuestion -- .LargeImageAbove (2 ^ 2 ^ 2 ^ 20) (06); .StrongUniformity (04);
   .SerreUniformity (08); .SerreUniformityRatAbove (2 ^ 2 ^ 161) (07) -- pass, limit
29 ShafarevichVarieties -- .Hypersurfaces (01); .Varieties (01) -- pass, limit
30 SharpMordellConjecture -- .Statement (02) -- pass, limit
31 SkolemPositivity -- .Statement (03) -- pass
32 SkolemProblem -- .Statement (03) -- pass
33 SzpiroConjecture -- .OverField ∧ .ConstantComputable (05); .OverRationals (10) -- pass
34 SzpiroConjectureSharp -- .OverField (01); .OverRationals (10) -- pass
35 TorsionConjecture -- .Statement (01) -- pass
36 UniformBombieriLang -- .Statement (04) -- pass, limit
37 UniformMordellCount -- .Statement (08) -- pass
38 UniformMordellCountSharp -- .Count (03); .Model (08) -- pass, limit
39 VojtaConjecture -- .Statement (06) -- pass, limit
40 ZilberPinkConjecture -- .Statement (zilber-pink) -- pass
41 ZilberPinkHeights -- .Statement (zilber-pink) -- pass

## The 15 projects, as given (modules, lines, page's status line)

project-01  13,128  1,881,892  some checkers reached a limit on some targets
project-02  11,457  1,642,299  some checkers reached a limit
project-03   8,042  1,145,984  some checkers reached a limit
project-04   7,805  1,177,318  some checkers reached a limit
project-05   7,091  1,044,785  some checkers reached a limit
project-06   6,152    798,334  some checkers reached a limit
project-07   4,786    641,398  every check passes for every target
project-08   4,666    651,470  some checkers reached a limit
project-09   4,235    638,836  some checkers reached a limit
project-10   4,076    547,411  every check passes for every target
project-11   3,434    482,641  some checkers reached a limit
project-12   3,282    623,016  every check passes for every target
project-13   3,175    499,037  every check passes for every target
project-zeros        6,408  918,800  every check passes for every target
project-zilber-pink 12,590 1,884,333  every check passes for every target

(Each project's statement list on the page is the set of statements whose theorems carry
that project's tag above; the audit checks this for all 15.)

## Source search (WebSearch, 2026-12-15, two standard searches)

The page itself was not found by search; it is live at math.mit.edu/~drew/alpoge-anon-claude/ (linked from
math.mit.edu/~drew/, fetched 2026-12-15; text identical to the paste). Its source page
(.../alpoge-anon-claude/source/index.html) lists the 14 tarballs Arithmetic_part1of14 .. part14of14.tar.gz and
tarballs.sha256 ("Unpacked together they give the 15 Lean projects (Lean v4.34.1, Mathlib d13f23b7)"); all 14 were
downloaded, hash-checked and searched -- results in the audit file. Coverage of the November RH/GRH Lean proof found:
thenextweb.com, runtimewire.com, groundy.com, neoteo.com, pub.towardsai.net (abc piece);
none mentions the 41-statement page or a co-author "Anonymous". The repository's earlier
records of the Alpöge work: `math/theorems/pasted_video_anthropic_rh_claim_audit_2026_12_13.py`,
`math/theorems/owner_rh_route_vs_alpoge_2026_12_13.py`, `records/alpoge_december_list_2026_12_11.md`.
