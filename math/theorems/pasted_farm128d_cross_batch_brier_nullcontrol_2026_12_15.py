# CLASS: AUDIT
"""
Null-control for pasted_farm128d_cross_batch_brier_audit_2026_12_15.py: one change per mutant (s^2/(B - 1) in the identity, R with q + p,
the v^2 term halved, the duplicate bias halved, the shared bias lambda^2 v, the B = 2 duplicate bias 2v, 82 configurations, a 0.01 SE
tolerance, a 0.0001 variance tolerance, z = -1.75 at rho = 1/2, 3,600,000/4 cases per comparison, SD 0.25 at rho = 1, m^3 in the
binary-member form, Ferro's expectation with p^2); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_farm128d_cross_batch_brier_audit_2026_12_15.py"
RUN = SRC.read_text()
MUTANTS = [
    ("s^2/(B - 1)", "sp.expand(UB - ((Qb - Y) ** 2 - s2 / B)) == 0", "sp.expand(UB - ((Qb - Y) ** 2 - s2 / (B - 1))) == 0"),
    ("R with q + p", "R = p * (1 - p) + (q - p) ** 2", "R = p * (1 - p) + (q + p) ** 2"),
    ("v^2 term halved", "+ 4 * v * R / B + F(2, B * (B - 1)) * v * v", "+ 4 * v * R / B + F(1, B * (B - 1)) * v * v"),
    ("duplicate bias halved", "assert Edup - R == F(2, B * (B - 1)) * v", "assert Edup - R == F(1, B * (B - 1)) * v"),
    ("shared bias lambda^2 v", "assert Eshared - R == lam * v", "assert Eshared - R == lam * lam * v"),
    ("B = 2 bias 2v", "assert Edup - R == v", "assert Edup - R == 2 * v"),
    ("82 configurations", "assert NCONF == 81", "assert NCONF == 82"),
    ("0.01 SE", "< 4 * (var / N) ** 0.5, rho", "< 0.01 * (var / N) ** 0.5, rho"),
    ("variance tolerance", "< 0.03, rho", "< 0.0001, rho"),
    ("z -1.75", "0.5: -1.76, 1.0: -0.19}, Z_PASTE", "0.5: -1.75, 1.0: -0.19}, Z_PASTE"),
    ("cases per comparison", "(3600000 / 36)", "(3600000 / 4)"),
    ("SD 0.25 at rho 1", "[0.0313, 0.0852, 0.1855, 0.27]", "[0.0313, 0.0852, 0.1855, 0.25]"),
    ("m^3 binary form", "== (F(i, m) - y) ** 2 - F(i * (m - i), m * m * (m - 1))", "== (F(i, m) - y) ** 2 - F(i * (m - i), m * m * m)"),
    ("Ferro with p^2", "assert E6 == q * q - 2 * p * q + p,", "assert E6 == q * q - 2 * p * q + p * p,"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert RUN.count(old) == 1, label
    f = SRC.parent / ("_nc_farm128d_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=600)
    finally:
        f.unlink()
    if r.returncode == 0 or "AssertionError" not in r.stderr:
        survived.append(label)
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=600)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
