# CLASS: AUDIT
"""
Null-control for pasted_egor_v4_5_farm_fibonacci_audit_2026_12_13.py: one change per mutant (the mirror polynomial, the 24309 joint image,
a fiber count, the checks total); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_egor_v4_5_farm_fibonacci_audit_2026_12_13.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("mirror 11m^2 + 9m", "B = lambda m: 11 * m * m + 10 * m", "B = lambda m: 11 * m * m + 9 * m"),
    ("joint 10803", "24309: (2812, 2812, 10804)}", "24309: (2812, 2812, 10803)}"),
    ("333 fibers 110", "333: {2: 111, 3: 37}", "333: {2: 110, 3: 37}"),
    ("checks 28150", "assert CHECKS == 28151", "assert CHECKS == 28150"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_egor45_m%d.py" % i)
    try:
        f.write_text(AUDIT.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=600)
    finally:
        f.unlink()
    if r.returncode == 0 or "AssertionError" not in r.stderr:
        survived.append(label)
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=600)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
