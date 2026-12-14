# CLASS: AUDIT
"""
Null-control for pasted_egor_v7_3_mirror_pair_rsl_audit_2026_12_14.py: one change per mutant (the root with dr(9) = 0, the
4 | 2 split moved to 3 | 3, L26's P(n-1,k-1) as P(n,k-1), L27's condition mod 3 instead of mod 9, 3108 = 222 x 13, the row
total 1635 for 1653); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_egor_v7_3_mirror_pair_rsl_audit_2026_12_14.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("root with dr(9) = 0", "return 0 if x == 0 else 1 + (x - 1) % 9", "return x % 9"),
    ("split 3 | 3", "A, C = sum(pairs[:4]), sum(pairs[4:])", "A, C = sum(pairs[:3]), sum(pairs[3:])"),
    ("L26 with P(n, k-1)", "factor = perm(n - 1, k - 1)", "factor = perm(n, k - 1)"),
    ("L27 condition mod 3", "assert same == ((a + b) % 9 == 0)", "assert same == ((a + b) % 3 == 0)"),
    ("3108 as 222 x 13", "perm(2, 2) * 111 * 14", "perm(2, 2) * 111 * 13"),
    ("1635 added rows", "assert 1241599 + 1653 == 1243252", "assert 1241599 + 1635 == 1243252"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_v73_m%d.py" % i)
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
