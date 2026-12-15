# CLASS: AUDIT
"""
Null-control for pasted_farm116d_fourth_root_audit_2026_12_15.py: one change per mutant (K^2 = 49I, the identity with 2702, det(R^3 + I) = 2703,
t = 12 at 73, u = 11 at 37, five fourth roots in SL(2, F_73), one printed entry off, ord lambda dividing 9 p^(k-1), the phases without -J, the
Hensel step with 3x^3, the root rule against D/2, the CRT without its inverse, 37 alone dividing 2701, and the fourth-root test 36 | p - 1);
each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_farm116d_fourth_root_audit_2026_12_15.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("K^2 = 49I", "mul(K, K, 10 ** 9) == ((48, 0), (0, 48))", "mul(K, K, 10 ** 9) == ((49, 0), (0, 49))"),
    ("identity with 2702", "rhs = tuple(tuple(2701 * v", "rhs = tuple(tuple(2702 * v"),
    ("det 2703", "== 2704 == 52 ** 2", "== 2703 == 52 ** 2"),
    ("t = 12 at 73", "T0 = {37: 14, 73: 11}", "T0 = {37: 14, 73: 12}"),
    ("u = 11 at 37", "U0 = {37: 10, 73: 5}", "U0 = {37: 11, 73: 5}"),
    ("five roots", "CENSUS[73] == (73 ** 2, 72, 4, 2, 16, 4)", "CENSUS[73] == (73 ** 2, 72, 4, 2, 16, 5)"),
    ("printed entry off", "(7, 51, 17, 51)", "(7, 51, 17, 52)"),
    ("order 9 p^(k-1)", "assert pow(lam, D, M) == 1", "assert pow(lam, D // 2, M) == 1"),
    ("phases without -J", "phases = [red(I2, M), J, mI, mul(mI, J, M)]", "phases = [red(I2, M), J, mI, J]"),
    ("Hensel 3x^3", "lambda z: 4 * pow(z, 3, M)", "lambda z: 3 * pow(z, 3, M)"),
    ("rule against D/2", "assert cnt == (g if (H // g) % D == 0 else 0)", "assert cnt == (g if (H // g) % (D // 2) == 0 else 0)"),
    ("CRT without inverse", "J73[i][j] * 37 * pow(37, -1, 73)", "J73[i][j] * 37"),
    ("37 alone", "(2702 - 1) % p == 0] == [37, 73]", "(2702 - 1) % p == 0] == [37]"),
    ("fourth root at 36 | p - 1", "(((p - 1) % 72 == 0) == (p == 73))", "(((p - 1) % 36 == 0) == (p == 73))"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_farm116d_m%d.py" % i)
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
