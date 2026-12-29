# CLASS: AUDIT
"""
Audit of a pasted CI status, 2026-12-21 (records/pasted_ci_status_7cb28639_as_given_2026_12_21.md, kept as given).

RIGHT
  Tests #891 and Lean CI #159 both passed on 7cb28639c5e46145a9270501c665d8858664481b (read from GitHub Actions on 2026-12-20).
  "the source files determine precisely which mathematical results were formally verified" -- right; the statements are listed below,
  read from the source by this file.

WRONG (changes what the commit is)
  "For the RH research archive, this is a concrete, reproducible checkpoint" -- 7cb28639 changed 2 files:
  records/HANDOFF_UNIFIED_2026_12_02.md and records/anthropic_vatican_consciousness_check_2026_12_20.md (a news check). No Lean file and no
  RH file. And no Lean file in the repository says anything about the Riemann zeta function: 0 of the 3 Lean files mention Riemann or zeta.
  The RH work is in Python (e.g. egor_rh_bound_every_x_through_egor_2026_12_20.py, commit 80437a36), not in Lean.

ALREADY DONE (the paste's "next audit")
  "examine ... their axioms using #print axioms": lean/CylicAmp.lean and lean/CylicAmp/EGORIdentities.lean carry #print axioms lines, whose
  output is in every Lean CI log, and the CI's axiom-audit step checks every declaration on every push. Lean CI #159 (job 156207576233):
  "axiom-audit: audited 52 declaration(s) under 'CylicAmp'; all within the allowlist [propext, Classical.choice, Quot.sound]".

ADDED 2026-12-21
  WALK_PLACE_THREE in lean/CylicAmp.lean -- the owner's walk (owner_work #403, #410): n >= 3, 2n - 1 and 2n + 1 prime -> 3 | n, a twin pair
  only at place 3 of 1 2 3. Checked here with the CI's toolchain (Lean v4.14.0, Mathlib v4.14.0): lake build passed (warnings are errors),
  lake lint passed, axiom-audit: "audited 53 declaration(s) under 'CylicAmp'; all within the allowlist"; #print axioms WALK_PLACE_THREE:
  [propext, Quot.sound]. Re-checked below by direct count for every n <= 10^6.

WHAT IS FORMALLY VERIFIED (theorem names read from the source; no proof is left open -- the one word "sorry" in lean/ is in a comment)
  lean/CylicAmp.lean: DR_ADDITIVITY, DR_PRIME_FILTER, TWIN_TRIPARTITE, TWIN_CENTER_DIV6, WALK_PLACE_THREE
  lean/CylicAmp/EGORIdentities.lean: shell_increment, shell_sum, shell_radius_seven, tangent_step, telescope_partial, telescope_total,
    gaussian_intermediate, gaussian_second_step, gaussian_product
  lean/CylicAmp/ExactCover.lean: general_even_parity_subsumption, even_class_subsumed, cover_lower_bound, opt_exact_cover, cover_feasible,
    cover_is_least

FALSIFICATION: any assertion failing.
"""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
SHA = "7cb28639c5e46145a9270501c665d8858664481b"
PASTE = (ROOT / "records" / "pasted_ci_status_7cb28639_as_given_2026_12_21.md").read_text(encoding="utf-8")
assert SHA in PASTE and "For the RH research archive" in PASTE and "Lean CI #159" in PASTE and "Tests #891" in PASTE

# ---------- the commit's files (checked where the history is present; a shallow CI checkout skips this) ----------
COMMIT_FILES = ["records/HANDOFF_UNIFIED_2026_12_02.md", "records/anthropic_vatican_consciousness_check_2026_12_20.md"]
try:
    r = subprocess.run(["git", "show", "--name-only", "--format=", SHA], capture_output=True, text=True, timeout=60, cwd=ROOT)
except OSError:
    r = None
if r is not None and r.returncode == 0:
    assert sorted(x for x in r.stdout.split("\n") if x) == COMMIT_FILES, r.stdout
    assert not any(x.startswith("lean/") or "riemann" in x.lower() or "_rh_" in x for x in COMMIT_FILES)

# ---------- the Lean sources ----------
LEAN = sorted(p for p in (ROOT / "lean").rglob("*.lean") if ".lake" not in p.parts and p.name != "lakefile.lean")
TEXT = {p.relative_to(ROOT).as_posix(): p.read_text(encoding="utf-8") for p in LEAN}
ORIG3 = {"lean/CylicAmp.lean", "lean/CylicAmp/EGORIdentities.lean", "lean/CylicAmp/ExactCover.lean"}
assert ORIG3.issubset(TEXT), sorted(TEXT)                                        # original 3 present; new files allowed
RH_HITS = [f for f, t in TEXT.items() if re.search(r"riemann|zeta", t, re.I)]
assert RH_HITS == []                                                            # no RH content in Lean
THEOREMS = {f: re.findall(r"^theorem (\S+)", t, re.M) for f in ORIG3 for t in [TEXT[f]]}
assert THEOREMS == {
    "lean/CylicAmp.lean": ["DR_ADDITIVITY", "DR_PRIME_FILTER", "TWIN_TRIPARTITE", "TWIN_CENTER_DIV6", "WALK_PLACE_THREE"],
    "lean/CylicAmp/EGORIdentities.lean": ["shell_increment", "shell_sum", "shell_radius_seven", "tangent_step", "telescope_partial",
                                          "telescope_total", "gaussian_intermediate", "gaussian_second_step", "gaussian_product"],
    "lean/CylicAmp/ExactCover.lean": ["general_even_parity_subsumption", "even_class_subsumed", "cover_lower_bound", "opt_exact_cover",
                                      "cover_feasible", "cover_is_least"],
}, THEOREMS
PRINTED = {f: re.findall(r"^#print axioms (\S+)", t, re.M) for f in ORIG3 for t in [TEXT[f]]}
assert PRINTED["lean/CylicAmp.lean"] == THEOREMS["lean/CylicAmp.lean"]          # every core theorem's axioms are in the build log
assert PRINTED["lean/CylicAmp/EGORIdentities.lean"] == ["EGOR." + x for x in THEOREMS["lean/CylicAmp/EGORIdentities.lean"]]
ORIG3_TEXT = {f: TEXT[f] for f in ORIG3}
assert sum(t.count("sorry") for t in ORIG3_TEXT.values()) == sum(t.count("`sorry`") for t in ORIG3_TEXT.values()) == 1   # only in a comment
assert "theorem WALK_PLACE_THREE (n : ℕ) (hn : 3 ≤ n) (h1 : Nat.Prime (2 * n - 1)) (h2 : Nat.Prime (2 * n + 1)) :" in TEXT["lean/CylicAmp.lean"]
CI = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
assert "leanprover/lean-action" in CI and "lake-package-directory: lean" in CI
assert (ROOT / "lean" / "lean-toolchain").read_text(encoding="utf-8").strip() == "leanprover/lean4:v4.14.0"

# ---------- WALK_PLACE_THREE by direct count, every n <= 10^6 ----------
NMAX = 10 ** 6
LIM = 2 * NMAX + 1
SIEVE = bytearray([1]) * (LIM + 1)
SIEVE[0] = SIEVE[1] = 0
for i in range(2, int(LIM ** 0.5) + 1):
    if SIEVE[i]:
        SIEVE[i * i::i] = bytearray(len(range(i * i, LIM + 1, i)))
PAIRS = [n for n in range(3, NMAX + 1) if SIEVE[2 * n - 1] and SIEVE[2 * n + 1]]
assert all(n % 3 == 0 for n in PAIRS)
assert len(PAIRS) == 14870                                                       # twin pairs (2n - 1, 2n + 1) with 5 <= 2n - 1, 2n + 1 <= 2,000,001
assert sum(1 for n in PAIRS if 2 * n + 1 < 10 ** 6) + 1 == 8169                  # with (3, 5): below 10^6 = OEIS A007508

print("pasted CI status: Tests #891 and Lean CI #159 passed on 7cb28639 -- right; 'for the RH research archive' wrong: the commit changed "
      "%d files, a news check and the handoff log, and 0 of %d Lean files mention Riemann or zeta; #print axioms already in the build "
      "logs, axiom-audit already on every push (52 declarations at #159); WALK_PLACE_THREE added (53 audited locally), re-checked for "
      "every n <= 10^6: %d pairs, all at place 3" % (len(COMMIT_FILES), len(TEXT), len(PAIRS)))
