# CLASS: AUDIT
"""
Null-control for egor_farm099_through_egor_2026_12_15.py: one change per mutant (E_7 = 8,440, Q = 2^30, M_7 = 1,778, b = 2 s3 + T, the second
publish skipped, the rebound reversed, 350 rational nine-cell energies, every j instead of odd j, the trigger probe made harmless); each copy must
fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "egor_farm099_through_egor_2026_12_15.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("E_7 8440", "6375, 8439]", "6375, 8440]"),
    ("Q = 2^30", "Q = 2 ** 31\n", "Q = 2 ** 30\n"),
    ("M_7 1778", "658, 1779]", "658, 1778]"),
    ("b = 2 s3 + T", "bv = 2 * s3 - T", "bv = 2 * s3 + T"),
    ("second publish skipped", "        publish(other, final)\n", "        pass\n"),
    ("rebound reversed", "assert back[2][1] < back[3][0] and back[4][1] < back[3][0]", "assert back[3][1] < back[2][0] and back[4][1] < back[3][0]"),
    ("350 rational", '"rational": 351,', '"rational": 350,'),
    ("every j", "for j in range(1, math.isqrt(n_) + 1, 2):", "for j in range(1, math.isqrt(n_) + 1, 1):"),
    ("harmless probe", 'w.execute("DELETE FROM edges")', 'w.execute("SELECT 1")'),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_egor_farm099_m%d.py" % i)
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
