# CLASS: AUDIT
"""
Null-control for egor_fourth_level_65610_2026_12_14.py: one change per mutant (a base-9 row, a fourth-level value, the period 65,610 -> 81,000,
the 7777_9 position, the cross-harvest product); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "egor_fourth_level_65610_2026_12_14.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("64627 in base 9 as 107677", "(8, 64627, 8, 107577, 88000)", "(8, 64627, 8, 107677, 88000)"),
    ("fourth of v = 10 as 2", "(10, 79207, 1, 130577, 121000)", "(10, 79207, 2, 130577, 121000)"),
    ("period 81,000", "dr((n + 65610 - 6307) // 7290) for n in range(6307 + 7290, 2000000, 7290)", "dr((n + 81000 - 6307) // 7290) for n in range(6307 + 7290, 2000000, 7290)"),
    ("7777 at k = 5165", "== [5166] and 7 + 10 * 5166 == 51667", "== [5165] and 7 + 10 * 5166 == 51667"),
    ("810 x 24309", "== 177212610 == 7290 * 24309", "== 177212610 == 810 * 24309"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_fourth_m%d.py" % i)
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
