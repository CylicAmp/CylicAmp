# CLASS: AUDIT
"""
Null-control for pasted_farm121d_holonomy_trace_audit_2026_12_15.py: one change per mutant (the trace law with 31, the q recurrence with 3,
x^2 - 13x + 1, Q = 3I - J, M_i = S_i^2, the fixed vector (0,1,0,-1), the last d one more, d without the factor 2, squareclass rank 21,
chi_6 = chi_2, 301 pairs, Q^2 = 2I, rank(H - I) = 1, and q_a^2 over 11); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_farm121d_holonomy_trace_audit_2026_12_15.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("trace law with 31", "== (32 * q(a) ** 2 * q(b) ** 2 - 2) ** 2, (a, b)", "== (31 * q(a) ** 2 * q(b) ** 2 - 2) ** 2, (a, b)"),
    ("recurrence with 3", "y0, y1 = y1, 4 * y1 - y0", "y0, y1 = y1, 3 * y1 - y0"),
    ("x^2 - 13x + 1", "(x ** 2 - 14 * x + 1)) == 0", "(x ** 2 - 13 * x + 1)) == 0"),
    ("Q = 3I - J", "Q = 2 * I4 - sp.ones(4, 4)", "Q = 3 * I4 - sp.ones(4, 4)"),
    ("M_i = S_i^2", "M1, M2 = S[0] * S[0].T, S[1] * S[1].T", "M1, M2 = S[0] * S[0], S[1] * S[1]"),
    ("fixed vector (0,1,0,-1)", "v = sp.Matrix([0, 0, 1, -1])", "v = sp.Matrix([0, 1, 0, -1])"),
    ("last d + 1", "5922408959998]", "5922408959999]"),
    ("d without 2", "assert d == 2 * math.prod(", "assert d == math.prod("),
    ("rank 21", "== (22, 38)", "== (21, 38)"),
    ("chi_6 = chi_2", "6: lambda g: g[0] * g[1]}", "6: lambda g: g[0]}"),
    ("301 pairs", "== (22, 25, 26, 300)", "== (22, 25, 26, 301)"),
    ("Q^2 = 2I", "assert Q * Q == 4 * I4", "assert Q * Q == 2 * I4"),
    ("rank(H - I) = 1", "(h - I4).rank() == 2", "(h - I4).rank() == 1"),
    ("q^2 over 11", "(u ** a + u ** -a - 2) / 12", "(u ** a + u ** -a - 2) / 11"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_farm121d_m%d.py" % i)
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
