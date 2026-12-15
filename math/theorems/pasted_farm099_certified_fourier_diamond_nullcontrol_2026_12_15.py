# CLASS: AUDIT
"""
Null-control for pasted_farm099_certified_fourier_diamond_audit_2026_12_15.py: one change per mutant (level 3's lower bound above the true value, T at
9^7 with the wrong sign, every j instead of odd j, Lemma 77 with 1 + z, Lemma 79's d with E for 2E, the gate bound without its 3N^2, the cubic's root
at pi/7, the reduction 5/8 for 6/8, 6 root-free three-cell sequences for 7); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_farm099_certified_fourier_diamond_audit_2026_12_15.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("level 3 lower bound", "3: (0.06949876, 0.06950265)", "3: (0.06950100, 0.06950265)"),
    ("T(9^7) sign", "-102, -447]", "-102, 447]"),
    ("every j", "low = np.arange(1, math.isqrt(n_) + 1, 2)", "low = np.arange(1, math.isqrt(n_) + 1, 1)"),
    ("Lemma 77 with 1 + z", "abs((1 - z) * B - 2 * A)", "abs((1 + z) * B - 2 * A)"),
    ("d with E for 2E", "d = r_ * r_ + t_ * t_, 2 * E * (abs(r_)", "d = r_ * r_ + t_ * t_, 1 * E * (abs(r_)"),
    ("gate bound without 3N^2", "+ 3 * n_ ** 2", "+ 0 * n_ ** 2"),
    ("root at pi/7", "abs(roots[-1] - mpmath.cos(mpmath.pi / 9))", "abs(roots[-1] - mpmath.cos(mpmath.pi / 7))"),
    ("reduction 5/8", "c[deg - 2] += h * Fraction(6, 8)", "c[deg - 2] += h * Fraction(5, 8)"),
    ("6 root-free", "assert census(3) == (27, 27, 7)", "assert census(3) == (27, 27, 6)"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_farm099_m%d.py" % i)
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
