# CLASS: AUDIT
"""
Null-control for pasted_egor_nested_9_cycle_810_audit_2026_12_13.py: one change per mutant (a base-9 row, a secondary, the level-3 period,
the 90 x 24,309 product); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_egor_nested_9_cycle_810_audit_2026_12_13.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("907 in base 9 as 1227", "(907, 7, 1, 1217)", "(907, 7, 1, 1227)"),
    ("997 secondary 3", "(997, 7, 2, 1327)", "(997, 7, 3, 1327)"),
    ("level 3 = 8100", "assert L == [90, 810, 7290, 65610]", "assert L == [90, 810, 8100, 65610]"),
    ("80 x 24309", "== 2187810 == 90 * 24309", "== 2187810 == 80 * 24309"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_nested9_m%d.py" % i)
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
