# CLASS: AUDIT
"""
The owner's pasted Lean CI instructions (2026-12-05): a workflow using leanprover/lean-action@v1 with auto-config false,
use-github-cache, build, lint, axiom-audit (+ allowlist propext, Classical.choice, Quot.sound, + optional root),
optional leanchecker / nanoda, warningAsError in lakefile.toml, and the local sequence
lake exe cache get / lake build / lake lint / lake exe axiom-audit.

AUDIT AGAINST THE ACTION'S OWN action.yml (leanprover/lean-action v1, fetched 2026-12-05; the input names and defaults are
snapshotted below so this file needs no network):
  RIGHT: every input the paste uses exists -- auto-config, use-github-cache (default true), build, lint, axiom-audit
    (default false), axiom-audit-allow (default propext,Classical.choice,Quot.sound), axiom-audit-root, leanchecker,
    nanoda; axiom-audit fails on sorryAx, Lean.ofReduceBool (native_decide) and home-made axioms -- re-run here as a
    negative control: a copy of the project with one `sorry` and one `native_decide` fails axiom-audit with exit 1,
    listing cheat -> [sorryAx] and native -> [Lean.ofReduceBool, Lean.trustCompiler]; with warningAsError the same copy
    fails `lake build` already.
  FAULTS FOUND BY RUNNING IT (each changes whether the CI can pass; first workflow run, Lean CI #1, failed on the first):
    1. lean/ had no lake-manifest.json: lean-action stops with "No lake-manifest.json found" even with auto-config false.
       Generated with `lake update` (nine packages, mathlib v4.14.0 at 4bbdccd9c5f8) and committed.
    2. lean/lakefile.lean did not parse under Lean v4.14.0: `name := "CylicAmp"` has type String where Name is expected
       (the line was redundant: package «CylicAmp» already names it). Removed.
    3. No default target: `lake build` printed "Build completed successfully" in 0.6 s having built nothing (no olean), so
       build and axiom audit would have passed on nothing. `@[default_target]` on the lean_lib: 2505 jobs, 15 s.
    4. `lake lint` stops with "no lint driver configured": the paste's lint: true needs a driver. Set to Batteries'
       runLinter on the CylicAmp module (lintDriver := "batteries/runLinter"): "Linting passed for CylicAmp."
    5. lean/CylicAmp.lean did not compile: 11 errors in digitalRoot_mod9, DR_ADDITIVITY, DR_PRIME_FILTER, TWIN_TRIPARTITE,
       and `Nat.Prime.not_dvd_of_lt` is not a Mathlib constant; its header said all four theorems were machine-checkable.
       TWIN_TRIPARTITE as written never used the second prime (hp2), but DR(p) = 1 gives DR(p + 2) = 3, so the claim needs
       it. Rewritten through one helper (digitalRoot_eq: DR n = (n - 1) % 9 + 1 for n != 0); the four theorem statements
       are unchanged (asserted below against the original text). Now: build, lint and axiom-audit pass; axioms used
       {propext, Classical.choice, Quot.sound}; 13 declarations audited.
  DIFFERS FROM THE PASTE: the paste's on: push is main only; the owner's CI rule runs on main, all-work and claude/**,
    so the workflow has the same triggers as tests.yml. The repo's Lean project is lean/, so the workflow sets
    lake-package-directory: lean (the paste's workflow has nothing to build at the root).
  NOT ENABLED (the paste lists them as optional): leanchecker and nanoda. Lean v4.14.0 is below the bundled-leanchecker
    line (v4.28.0-rc1), so the action would build the external lean4checker, and Mathlib-dependent projects need
    LEAN_NUM_THREADS set; the cost of that replay has not been measured here.
  `lake exe axiom-audit` locally works only if axiom-audit is a Lake dependency; lean/check.sh runs the paste's local
    sequence the way the action does (clone the tool, build it with the project's toolchain, run it): exit 0 here.

BUILT ON THE REPO: lean/CylicAmp.lean is the repo's Lean file for the digital-root and twin-prime lemmas (DR_ADDITIVITY,
  DR_PRIME_FILTER, TWIN_TRIPARTITE, TWIN_CENTER_DIV6); the axiom audit is the kernel-level version of the rule the repo
  already keeps in Python (assertions that fail loudly): a theorem that leans on sorry/native_decide is not a proof.
  The sorry/axiom/native_decide check below is the cheap source-level version of what axiom-audit does on the compiled
  environment; it does not replace it.

FALSIFICATION: any assertion failing.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
ACTION_INPUTS = {                                            # snapshot of action.yml inputs and defaults
    "auto-config": "true", "build": "default", "test": "default", "lint": "default", "use-mathlib-cache": "auto",
    "leanchecker": "false", "nanoda": "false", "nanoda-allow-sorry": "true", "axiom-audit": "false",
    "axiom-audit-allow": "propext,Classical.choice,Quot.sound", "axiom-audit-root": "", "use-github-cache": "true",
    "lake-package-directory": ".",
}
wf = (ROOT / ".github/workflows/ci.yml").read_text()
with_block = wf.split("with:", 1)[1]
used = dict(re.findall(r"^\s{10}([a-z-]+):\s*\"?([^\"#\n]*?)\"?\s*(?:#.*)?$", with_block, flags=re.M))
assert set(used) <= set(ACTION_INPUTS), set(used) - set(ACTION_INPUTS)               # no invented input names
assert used["axiom-audit"] == "true" and used["build"] == "true" and used["lint"] == "true"
assert used["axiom-audit-allow"] == ACTION_INPUTS["axiom-audit-allow"] == "propext,Classical.choice,Quot.sound"
assert "leanprover/lean-action@v1" in wf and "actions/checkout@v4" in wf
for branch in ("main", "all-work", "claude/**"):
    assert branch in wf.split("pull_request")[0]                                       # same triggers as tests.yml
tests_yml = (ROOT / ".github/workflows/tests.yml").read_text()
assert 'branches: [main, all-work, "claude/**"]' in tests_yml and 'branches: [main, all-work, "claude/**"]' in wf

lean = ROOT / used["lake-package-directory"]
assert used["lake-package-directory"] == "lean" and (lean / "lakefile.lean").is_file() and (lean / "lean-toolchain").is_file()
assert not (ROOT / "lakefile.lean").exists() and not (ROOT / "lakefile.toml").exists()   # root has no Lake package
lib = re.search(r"lean_lib\s+«(\w+)»", (lean / "lakefile.lean").read_text()).group(1)
assert lib == used["axiom-audit-root"] == "CylicAmp"
assert (lean / "lean-toolchain").read_text().strip() == "leanprover/lean4:v4.14.0"
lake = (lean / "lakefile.lean").read_text()
assert 'name := "CylicAmp"' not in lake and "@[default_target]" in lake                  # faults 2 and 3
assert 'lintDriver := "batteries/runLinter"' in lake and "warningAsError" in lake         # fault 4 and the hardening
import json
manifest = json.loads((lean / "lake-manifest.json").read_text())                          # fault 1
pk = {p["name"]: p for p in manifest["packages"]}
assert manifest["name"] == "CylicAmp" and pk["mathlib"]["inputRev"] == "v4.14.0" and pk["mathlib"]["rev"].startswith("4bbdccd9")
assert pk["batteries"]["inputRev"] == "v4.14.0" and len(pk) == 9
assert (lean / "check.sh").is_file() and "axiom-audit" in (lean / "check.sh").read_text()
assert 'require mathlib from git' in (lean / "lakefile.lean").read_text() and '@ "v4.14.0"' in (lean / "lakefile.lean").read_text()
src = (lean / "CylicAmp.lean").read_text()
code = re.sub(r"/-.*?-/", "", src, flags=re.S)
code = re.sub(r"--.*", "", code)
assert not re.search(r"\b(sorry|admit|native_decide|axiom)\b", code)                 # source level: nothing axiom-audit would flag
theorems = re.findall(r"^(?:theorem|lemma)\s+(\w+)", code, flags=re.M)
assert {"DR_ADDITIVITY", "DR_PRIME_FILTER", "TWIN_TRIPARTITE", "TWIN_CENTER_DIV6"} <= set(theorems)
STATEMENTS = (                                                                             # the owner's four statements, unchanged
    "theorem DR_ADDITIVITY (a b : ℕ) (ha : a ≠ 0) (hb : b ≠ 0) :\n    digitalRoot (a + b) = digitalRoot (digitalRoot a + digitalRoot b) := by",
    "theorem DR_PRIME_FILTER (p : ℕ) (hp : Nat.Prime p) (hgt : p > 3) :\n    digitalRoot p ∈ ({1, 2, 4, 5, 7, 8} : Finset ℕ) := by",
    "theorem TWIN_TRIPARTITE (p : ℕ) (hp : Nat.Prime p) (hp2 : Nat.Prime (p + 2))\n    (hgt : p > 3) :\n    (digitalRoot p, digitalRoot (p + 2)) ∈\n      ({(2, 4), (5, 7), (8, 1)} : Finset (ℕ × ℕ)) := by",
    "theorem TWIN_CENTER_DIV6 (p : ℕ) (hp : Nat.Prime p) (hp2 : Nat.Prime (p + 2))\n    (hgt : p > 3) : 6 ∣ (p + 1) := by",
)
assert all(st in src for st in STATEMENTS)
assert src.count("sorry") == 0 and "digitalRoot_eq" in src

if __name__ == "__main__":
    print(f"Lean CI: inputs all real, project dir lean/, root {lib}, {len(theorems)} theorems/lemmas, no sorry/native_decide/axiom in source")
