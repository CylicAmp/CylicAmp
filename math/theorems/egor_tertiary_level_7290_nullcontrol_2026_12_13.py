# CLASS: AUDIT
"""
Null-control for egor_tertiary_level_7290_2026_12_13.py: one change per mutant (a base-9 row, a tertiary value, the period 7,290 -> 8,100,
the cross-harvest product, the engine's edge count); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "egor_tertiary_level_7290_2026_12_13.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("7117 in base 9 as 10777", "(8, 7117, 8, 10677, 8800)", "(8, 7117, 8, 10777, 8800)"),
    ("tertiary of u = 10 as 2", "(10, 8737, 1, 12877, 12100)", "(10, 8737, 2, 12877, 12100)"),
    ("period 8,100", "dr((n + 7290 - 637) // 810) for n in range(637 + 810, 200000, 810)", "dr((n + 8100 - 637) // 810) for n in range(637 + 810, 200000, 810)"),
    ("90 x 24309", "== 19690290 == 810 * 24309", "== 19690290 == 90 * 24309"),
    ("26 edges", "== (9, 27, 27, 27, 0), c", "== (9, 27, 27, 26, 0), c"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_tertiary_m%d.py" % i)
    try:
        f.write_text(AUDIT.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=120)
    finally:
        f.unlink()
    if r.returncode == 0 or "AssertionError" not in r.stderr:
        survived.append(label)
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=120)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
