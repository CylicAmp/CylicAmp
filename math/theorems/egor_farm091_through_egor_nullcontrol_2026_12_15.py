# CLASS: AUDIT
"""
Null-control for egor_farm091_through_egor_2026_12_15.py: one change per mutant (a3(p^1) = +1, S3 stepping by -a3 along the out-edges, V at 9^4
one higher, the cross term's sign, the tampered CSV left unchanged, the second publish skipped, the largest E_r one scale lower); each copy must fail
with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "egor_farm091_through_egor_2026_12_15.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("a3(p) = +1", "out *= (1, -1, 0)[k % 3]", "out *= (1, 1, 0)[k % 3]"),
    ("S3 steps by -a3", "f.s3 != g.s3 + f.a3", "f.s3 != g.s3 - f.a3"),
    ("V(9^4) + 1", "LEVEL_V = [14, 619, 43301, 1794964]", "LEVEL_V = [14, 619, 43301, 1794965]"),
    ("cross sign", "CHILDREN = (1003394, -768490, 1560060)", "CHILDREN = (1003394, 768490, 1560060)"),
    ("tamper is no change", "t[100][2] = str(int(t[100][2]) + 1)", "t[100][2] = str(int(t[100][2]) + 0)"),
    ("second publish skipped", "        publish(other, final)\n", "        pass\n"),
    ("largest E_r at r = 3", "max(range(R + 1), key=lambda r: E[r]) == R ", "max(range(R + 1), key=lambda r: E[r]) == R - 1 "),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_egor_farm091_m%d.py" % i)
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
