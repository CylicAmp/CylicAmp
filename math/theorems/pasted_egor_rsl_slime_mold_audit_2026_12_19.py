# CLASS: AUDIT
"""
Audit, line for line, of the pasted "EGOR RSL -- Scientific Method x Slime Mold Logic" (2026-12-19; the owner's words: "audit line for
line"). Source as given: records/pasted_egor_rsl_slime_mold_as_given_2026_12_19.md. EGOR is the owner's tool, so the V29 scheduler and its
results are the owner's work.

LATER THE SAME DAY: the V29 record was recovered and uploaded (records/supplied/egor_v29_physarum_recovery_2026_12_19/). Checked in
math/theorems/pasted_egor_v29_recovery_audit_2026_12_19.py: 32 rounds, 8 families, 25 + 5 + 2, the archived rule = the rule below with
x0.85 on EXECUTION_FAILURE and rounding to 9 decimals, the 18% floor applied as 0.18/m over the open families. The "blocked" lines
below are settled there.

LINE BY LINE (right / wrong, with the number; "design" = a statement of how EGOR should work, nothing to compute)
  intro     "scientific method governs what EGOR accepts ... slime mold logic governs how EGOR searches" -- design; it is the split the repo
            already keeps: the audit chain decides acceptance (.claude/skills/audit-chain: Find -> ... -> Interpret), search is separate.
  intro     "EGOR V29 Physarum research ... adaptive graph-flow scheduler" -- the V29 record is not in the repository (no file on any of the
            19 branches names physarum, V29 or igor_physarum) and not in the owner's Gmail (search: physarum, slime mold, RHIZOM). The check
            of the V29 numbers is blocked without igor_physarum_audit_v29.json.
  table 1   seven components. FARM, SEED, HARVEST and RSL already exist in the repo's EGOR work (FARM 091 .. 135-D, the engine's seeds,
            HARVEST 002 .. 056, "EGOR V7.3 -- Mirror-pair RSL"); RHIZOM, SPORE and the immune system are new names (no file). Design.
  table 2   eight stages -- design; each already has a skill here: Observation = Find; Hypothesis + Prediction = state the miss condition
            in advance (miss-test); Experiment = Reproduce; Falsification = try-to-disprove and the null-control mutants; Replication =
            independent code (every audit file) and the owner's own check of pipeline_output.json; Classification = claim-grade.
  "a counterexample becomes a new seed" -- design; the try-to-disprove skill records one (318665857834031151167461 = 399165290221 x
            798330580441 broke Miller-Rabin with witnesses 2 .. 37 and set witness 41).
  sec. 3    Physarum models studied for shortest paths, network design and fault tolerance -- right: Tero, Kobayashi, Nakagaki, J. Theor.
            Biol. 244 (2007) 553-564 ("the network changes its shape to connect two exits by the shortest path"); Tero et al., Science
            327 (2010) 439-442, PubMed 20093467 ("Rules for biologically inspired adaptive network design": efficiency, fault tolerance and
            cost against the Tokyo rail network).
  sec. 3    Q_ij = D_ij / L_ij (p_i - p_j) -- right: equation (1) of Tero 2007, with D_ij = pi a_ij^4 / 8 kappa the conductivity and
            L_ij the tube length (the two symbols the copy dropped).
  sec. 3    D'_e = clip(0.945 D_e + 0.33 |Q_e| + 0.20 I_e c_e, 0.035, 4) -- the one-round form of Tero's equation (4),
            dD/dt = f(|Q|) - r D, with f linear (0.33 |Q|), decay r = 1 - 0.945 = 0.055 per round, plus an evidence term, clipped. Right as
            a discretization. That it is V29's archived rule is the blocked check above; c_e is not defined in the message.
            What the rule does, computed:
              steady state before the clip: D* = 6 |Q| + (40/11) I c  (0.33 / 0.055 = 6, 0.20 / 0.055 = 40/11);
              with no evidence the cap 4 is reached in finitely many rounds once |Q| > 2/3 (|Q| = 0.7: round 50 from D = 1);
              at |Q| = 2/3 exactly D only approaches 4 (D_n = 4 - 3 * 0.945^n from 1; 3.999999999999996 in floats, 3.999999991
              under V29's 9-decimal rounding) -- corrected 2026-12-19: this line first said "once |Q| >= 2/3", wrong at 2/3
              (math/theorems/pasted_egor_v29_recovery_audit_2026_12_19.py);
              a pathway with no flow and no evidence falls from 1 to the floor 0.035 at round 60 (0.945^59 = 0.0355, 0.945^60 = 0.0336);
              after 32 rounds (the V29 run) it is at 0.945^32 = 0.1636.
            Two parallel paths, lengths 1 and 2, total flux 1, both D = 1, no evidence: after 32 rounds D = 4 and 0.905; after 200
            rounds 4 and 0.068 (the long path's flow 0.0086) -- flow alone picks the shorter path, Tero's result. With evidence I c = 1 on
            the long path it stays at the cap 4 beside the short one.
  sec. 3    "evidence credit is awarded after testing" -- design (the I_e c_e term).
  sec. 3    "exploration floor of 18% ... prevents exactly zero selection probability" -- right for any positive floor. If the 18% is shared
            evenly by 8 families, each has at least 2.25% per round; how V29 applies it is in the missing record.
  sec. 4    32 rounds, 8/8 families, 25 proofs, 5 counterexamples, 2 finite verifications -- 25 + 5 + 2 = 32: every round accounted for
            -- right. The values themselves are the blocked check. (Under an even 2.25% floor alone, a given family could miss all 32 rounds
            with chance up to 0.4828, so 8/8 is a result of the run, not forced by the floor.)
  table 5   six outcomes -- design, consistent with claim-grade (proof, finite verification, counterexample, open, error, repeat).
  sec. 5    "a counterexample can strengthen a pathway while destroying the hypothesis" -- right in the fitness of section 6: X_e > 0 raises F_e.
  sec. 5    "this prevents EGOR from developing a confirmation-bias feedback loop" -- right for promotion (a hypothesis is promoted only by
            proof, never by pathway strength). For direction it limits the loop and does not remove it: the 0.33 |Q| term reinforces a path by
            its own flow with I = 0 (the two-path run above drives one path to the cap with no evidence at all). That is Physarum's positive
            feedback, bounded here by the cap 4, the decay 0.055 and the 18% floor.
  sec. 6    F_e = (I_e + N_e + R_e + X_e) / (1 + C_e) -- the five variables, in the formula's order: validated information, novelty,
            reproducibility, falsification evidence, cost. Checked: F >= 0 when all are >= 0; F rises with I, N, R, X and falls with C;
            a repeated unverified claim adds 0 to I, N, R, X and leaves F unchanged -- matching table 5's "no additional evidence credit";
            normalization is still needed, as the paste says (I + N + R + X adds quantities with no common unit).
  sec. 6    "fitness determines where to investigate next; it does not determine whether a proposition is true" -- design, consistent with
            table 5.
  sec. 7    nine stages, SEED -> SCIENTIFIC METHOD -> SLIME MOLD LOGIC -> RHIZOM -> FARM -> IMMUNE SYSTEM -> HARVEST -> SPORE -> RSL --
            every component of table 1 appears, plus SEED and HARVEST -- right (consistent).
  status    "Physarum scheduler existing (V29); integration and fitness proposed; combined execution not yet tested" -- the paste labels
            its own scope correctly: nothing in it is an executed result except the V29 figures.
  closing   "EGOR adapts its research direction to evidence" -- design; in the archived rule direction follows flow and cost (L) as well as
            evidence (section 5 line above).

  Reply-level faults (a number changes): none. Every number that can be checked here is right.

CONNECTIONS (asserted below: the file exists and holds the line)
  .claude/skills/audit-chain/SKILL.md     "Find, Check prior art, Reproduce, Test mechanism, Classify dynamics, Test baseline, Prove, Interpret"
  .claude/skills/miss-test/SKILL.md       "State the miss condition first, then compute."
  .claude/skills/try-to-disprove/SKILL.md  318665857834031151167461 (a counterexample that set the next step)
  .claude/skills/claim-grade/             the evidence grade of table 2's Classification
  tools/egor_release.py                   class ReleaseBlocked -- EGOR's existing guard: a release is published once and a second publish
                                          is refused (an immune-system rule already in EGOR)
  records/pasted_egor_v7_3_mirror_pair_rsl_as_given_2026_12_14.md   "EGOR V7.3 -- Mirror-pair RSL"

SOURCES
  A. Tero, R. Kobayashi, T. Nakagaki, J. Theor. Biol. 244 (2007) 553-564 (copy read: https://www.iasi.cnr.it/~vbonifaci/semcn/Tero2007.pdf,
     SHA-256 7264a9dae60d1709f211774e8f5f4a237f9d312ac306f6775baa042746dcfbdf; equations (1) and (4)).
  A. Tero et al., Science 327 (2010) 439-442, https://pubmed.ncbi.nlm.nih.gov/20093467/.
  With a path to the Tero 2007 PDF as argv[1], the equation lines are re-read from it (local only; skipped in CI).
"""
import math
import subprocess
import sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PASTE = (ROOT / "records" / "pasted_egor_rsl_slime_mold_as_given_2026_12_19.md").read_text()
for line in ["Q_{ij}=\\\\frac{D_{ij}}{L_{ij}}(p_i-p_j),", "\\\\left(0.945D_e+0.33|Q_e|+0.20I_ec_e,", "0.035,4\\\\right).",
             "The existing exploration floor of 18%", "Research rounds\n\n### 32", "Known-method proofs\n\n### 25",
             "Counterexamples recovered\n\n### 5", "Two additional results were finite verifications.",
             "F_e=\\\\frac{I_e+N_e+R_e+X_e}{1+C_e}", "`igor_physarum_audit_v29.json`"]:
    assert line in PASTE, line

# ---- section 4: the counts add up ----
ROUNDS, FAMILIES, PROOFS, COUNTER, FINITE = 32, 8, 25, 5, 2
assert PROOFS + COUNTER + FINITE == ROUNDS


# ---- section 3: the archived rule ----
def clip(x, lo, hi):
    return max(lo, min(hi, x))


def step(D, Q, I=0.0, c=0.0):
    return clip(0.945 * D + 0.33 * abs(Q) + 0.20 * I * c, 0.035, 4.0)


DECAY, GAIN, CREDIT = Fr(55, 1000), Fr(33, 100), Fr(20, 100)
assert 1 - Fr(945, 1000) == DECAY and GAIN / DECAY == 6 and CREDIT / DECAY == Fr(40, 11)
for D in (0.5, 1.0, 2.0):                                         # one round = Euler step of dD/dt = 0.33|Q| - 0.055 D + 0.20 I c
    for Q in (0.0, 0.3, -0.4):
        for Ic in (0.0, 0.7):
            raw = D + (0.33 * abs(Q) - 0.055 * D + 0.20 * Ic)
            assert abs(step(D, Q, Ic, 1.0) - clip(raw, 0.035, 4.0)) < 1e-12
for Q, Ic in ((0.1, 0.0), (0.5, 0.3), (0.2, 0.1)):               # steady state 6|Q| + (40/11) I c
    D = 1.0
    for _ in range(2000):
        D = step(D, Q, Ic, 1.0)
    assert abs(D - min(4.0, 6 * Q + 40 / 11 * Ic)) < 1e-9
assert step(4.0, 2 / 3) == 4.0 and 6 * (2 / 3) == 4.0               # 4 is the fixed point at |Q| = 2/3 ...
D = 1.0
for _ in range(5000):
    D = step(D, 2 / 3)
assert D == 3.999999999999996                                      # ... but from D = 1 it is never reached
D, t = 1.0, 0
while D < 4.0:
    D, t = step(D, 0.7), t + 1
assert t == 50                                                     # above 2/3 the cap comes in finite time
D, t = 1.0, 0
while D > 0.035:
    D, t = step(D, 0.0), t + 1
assert t == 60 and round(0.945 ** 59, 4) == 0.0355 and round(0.945 ** 60, 4) == 0.0336 and round(0.945 ** 32, 4) == 0.1636


def two_paths(L, Ic=(0.0, 0.0), T=200):
    D = [1.0, 1.0]
    for _ in range(T):
        g = [d / l for d, l in zip(D, L)]
        Q = [x / sum(g) for x in g]
        D = [step(d, q, ic, 1.0) for d, q, ic in zip(D, Q, Ic)]
    return D, Q


D32, _ = two_paths((1, 2), T=32)
D200, Q200 = two_paths((1, 2))
assert D32[0] == 4.0 and round(D32[1], 3) == 0.905
assert D200[0] == 4.0 and round(D200[1], 3) == 0.068 and round(Q200[1], 4) == 0.0086
DEV, _ = two_paths((1, 2), Ic=(0.0, 1.0))
assert DEV[1] == 4.0 and DEV[0] > 3.99
DLONG, _ = two_paths((1, 2), T=3000)
assert DLONG == [4.0, 0.035]                                      # flow alone: the shorter path at the cap, the longer at the floor

# ---- the 18% floor ----
assert Fr(18, 100) / FAMILIES == Fr(9, 400) and round((1 - 0.18 / FAMILIES) ** ROUNDS, 4) == 0.4828


# ---- section 6: the fitness ----
def fitness(I, N, R, X, C):
    return Fr(I + N + R + X) / (1 + C)


import itertools  # noqa: E402

vals = [Fr(0), Fr(1, 2), Fr(1), Fr(3)]
for I, N, R, X, C in itertools.product(vals, repeat=5):
    f = fitness(I, N, R, X, C)
    assert f >= 0
    assert fitness(I + 1, N, R, X, C) > f and fitness(I, N, R, X + 1, C) > f and fitness(I, N + 1, R, X, C) > f
    assert fitness(I, N, R + 1, X, C) > f and (fitness(I, N, R, X, C + 1) < f or f == 0)
    assert fitness(I + 0, N + 0, R + 0, X + 0, C) == f                  # a repeated unverified claim adds nothing

# ---- section 7 against table 1 ----
T1 = ["Scientific method", "Slime mold logic", "FARM", "RHIZOM", "SPORE", "Immune system", "RSL"]
LIFE = ["SEED", "SCIENTIFIC METHOD", "SLIME MOLD LOGIC", "RHIZOM", "FARM", "IMMUNE SYSTEM", "HARVEST", "SPORE", "RSL"]
assert all("\n\n" + s + "\n\n" in PASTE for s in LIFE)
assert {s.upper() for s in T1} <= set(LIFE) and set(LIFE) - {s.upper() for s in T1} == {"SEED", "HARVEST"}

# ---- connections ----
CONN = {".claude/skills/audit-chain/SKILL.md": "Find, Check prior art, Reproduce, Test mechanism, Classify dynamics, Test baseline, Prove, Interpret",
        ".claude/skills/miss-test/SKILL.md": "State the miss condition first, then compute.",
        ".claude/skills/try-to-disprove/SKILL.md": "318665857834031151167461",
        ".claude/skills/claim-grade/SKILL.md": "claim-grade",
        "tools/egor_release.py": "class ReleaseBlocked(Exception):",
        "records/pasted_egor_v7_3_mirror_pair_rsl_as_given_2026_12_14.md": "EGOR V7.3 -- Mirror-pair RSL"}
for f, line in CONN.items():
    assert line in (ROOT / f).read_text(), f
assert 399165290221 * 798330580441 == 318665857834031151167461

# ---- local only: Tero 2007 equations from the PDF ----
if len(sys.argv) > 1:
    try:
        txt = subprocess.run(["pdftotext", "-layout", sys.argv[1], "-"], capture_output=True, text=True, timeout=60).stdout
    except OSError:
        txt = ""
    if txt:
        assert "Journal of Theoretical Biology 244 (2007) 553" in txt and "by the shortest path" in txt
        flat = txt.replace(" ", "")
        assert "rDij;" in flat and "(1)" in flat and ("ð4Þ" in flat or "(4)" in flat)   # the PDF sets (4) with its own glyphs
        print("Tero 2007 PDF: equations (1) and (4) and the shortest-path sentence found")

print("V29 counts: 25 + 5 + 2 = 32 rounds -- right (values blocked: igor_physarum_audit_v29.json not in the repo)")
print("flow equation = Tero 2007 eq. (1) -- right; rule = one round of eq. (4) with f linear, decay 0.055 -- right as a discretization")
print("rule: steady state 6|Q| + (40/11) I c; cap for |Q| > 2/3 (approached, not reached, at 2/3); no flow 1 -> floor at round 60; 0.1636 after 32 rounds")
print("two paths 1 and 2, no evidence: 32 rounds -> 4 and 0.905, 200 -> 4 and 0.068; evidence 1 on the long path keeps it at 4")
print("fitness: rises with I, N, R, X, falls with C, unchanged by a repeated unverified claim -- consistent with table 5")
print("faults that change a number: none")
