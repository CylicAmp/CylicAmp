# CLASS: AUDIT
"""
Null-control for pasted_farm106s_single_harmonic_audit_2026_12_15.py: one change per mutant (C(9^7) one unit in the last digit, C^2/N at level 4
likewise, the recursion with I(s+1) for I(s+2), the Riesz kernel's sign flipped, 1 - 3/pi^2 for 1 - 2/pi^2, G_81/81^2 one unit off, the null
sequence's lower half of the middle block set to +1, the obstruction exponent 2.4 for beta = 0.75, the cube inverse without mu(d), the int64 bound
without the 1/3, a(24) = 1, M_7 = 1,780, and C_g(9^r) required to be 1); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_farm106s_single_harmonic_audit_2026_12_15.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("C(9^7) last digit", "41.489036, 0.00035989", "41.489037, 0.00035989"),
    ("C^2/N level 4", "0.00674208)", "0.00674209)"),
    ("recursion I(s+1)", "mp.pi - mp.pi ** 2 * I_series(s + 2)", "mp.pi - mp.pi ** 2 * I_series(s + 1)"),
    ("Riesz kernel sign", "F = lambda u: (1 - u) / mp.pi - mp.sin", "F = lambda u: (1 - u) / mp.pi + mp.sin"),
    ("1 - 3/pi^2", "K12 < 1 - 2 / mp.pi ** 2", "K12 < 1 - 3 / mp.pi ** 2"),
    ("G_81 off", "0.935064, 0.42874]", "0.935065, 0.42874]"),
    ("null block +1", "g[(M + 1) // 2:M - lo + 1] = -1", "g[(M + 1) // 2:M - lo + 1] = 1"),
    ("exponent 2.4", "(0.75, 2.5)", "(0.75, 2.4)"),
    ("cube inverse without mu", "int(mu[dd]) * C(X / dd ** 3)", "C(X / dd ** 3)"),
    ("int64 without 1/3", "worst = (N7 // 3) * M7 * Q", "worst = N7 * M7 * Q"),
    ("a(24) = 1", "(24, -1)", "(24, 1)"),
    ("M_7 = 1780", "assert M7 == 1779", "assert M7 == 1780"),
    ("C_g = 1", "assert abs(C(N, g)) < 1e-9 * N", "assert abs(C(N, g) - 1) < 1e-9 * N"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_farm106s_m%d.py" % i)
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
