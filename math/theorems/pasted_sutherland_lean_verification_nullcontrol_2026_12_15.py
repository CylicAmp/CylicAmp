# CLASS: AUDIT
"""
Null-control for pasted_sutherland_lean_verification_audit_2026_12_15.py: one change per mutant (project-01's modules +1,
the page's line total +1, "15 named parts" read as 14, statement #21 proved as .Statement, EffectiveRoth tagged to
project-13, the statements hash prefix one digit off, one owner construction found once in the source, a GRH file dated
after 12-07, a present word put in the absent list, phi(phi(9)) taken as 6, the mod-9 GRH route's wording changed, the repository created after
12-07, drip / faucet found once, and files written after the search scanned);
each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_sutherland_lean_verification_audit_2026_12_15.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("project-01 modules +1", "13128, 1881892, 1),", "13129, 1881892, 1),"),
    ("line total +1", "= 100327, 14577554, 15, 14, 225", "= 100327, 14577555, 15, 14, 225"),
    ("named parts 14", "= 100327, 14577554, 15, 14, 225", "= 100327, 14577554, 14, 14, 225"),
    ("#21 as Statement", '(21, "FourTermEquation", [("Bound", "12")], 0)', '(21, "FourTermEquation", [("Statement", "12")], 0)'),
    ("EffectiveRoth in 13", '(16, "EffectiveRoth", [("Statement", "11")], 0)', '(16, "EffectiveRoth", [("Statement", "13")], 0)'),
    ("hash prefix off", 'PAGE_SHA_PREFIX = "8320c39d8c43ba74"', 'PAGE_SHA_PREFIX = "8320c39d8c43ba75"'),
    ("Collatz found once", 'r"Collatz": 0,', 'r"Collatz": 1,'),
    ("GRH file after 12-07", '"records/HANDOFF_UNIFIED_2026_12_02.md": date(2026, 12, 2),',
     '"records/HANDOFF_UNIFIED_2026_12_02.md": date(2026, 12, 8),'),
    ("present word as absent", '"Ridout": r"Ridout",', '"Ridout": r"Riemann",'),
    ("phi(phi(9)) = 6", "phi(phi(9)) == 2", "phi(phi(9)) == 6"),
    ("mod-9 route wording", '("equivalent to GRH", "φ(9) = 6")', '("equivalent to ERH", "φ(9) = 6")'),
    ("repo created after 12-07", "REPO_CREATED = date(2024, 10, 16)", "REPO_CREATED = date(2026, 12, 8)"),
    ("an owner term found", 'r"drip|faucet": 0,', 'r"drip|faucet": 1,'),
    ("later files scanned", "if dm and date(*map(int, dm.groups())) > date(2026, 12, 15):",
     "if dm and date(*map(int, dm.groups())) > date(2099, 1, 1):"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_sutherland_m%d.py" % i)
    try:
        f.write_text(AUDIT.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=300)
    finally:
        f.unlink()
    if r.returncode == 0 or "AssertionError" not in r.stderr:
        survived.append(label)
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=300)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
