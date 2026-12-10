# CLASS: AUDIT
"""
Null-control for pasted_even_metric_lattice_2x2_audit_2026_12_10.py (same date): each mutant changes ONE constant of that audit (the order of M, the order of G_48, the coordinates of M in the basis I, S, J, B,
the polynomial mod 10, the units mod 10, M_sym, ...) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_even_metric_lattice_2x2_audit_2026_12_10.py").read_text()
MUTANTS = [
    ("order of M 6 -> 4", "assert order == 6", "assert order == 4"),
    ("order of G_48 48 -> 47", "assert len(G) == 48 and M9 not in G", "assert len(G) == 47 and M9 not in G"),
    ("M in G_48", "assert len(G) == 48 and M9 not in G", "assert len(G) == 48 and M9 in G"),
    ("coordinates of M", "assert coef == [5, 8, 8, 6]", "assert coef == [5, 8, 8, 7]"),
    ("polynomial mod 10 x^2 + 2 -> x^2 + 8", "assert [c % 10 for c in coeffs] == [1, 0, 2]", "assert [c % 10 for c in coeffs] == [1, 0, 8]"),
    ("units mod 10 include 5", "assert units == [1, 3, 7, 9] and 5 not in units", "assert units == [1, 3, 5, 7, 9] and 5 not in units"),
    ("M_sym", "assert Msym == ((2, 5), (5, 8))", "assert Msym == ((2, 5), (5, 7))"),
    ("det of the basis 49 -> 50", "assert V.det() == 49", "assert V.det() == 50"),
    ("det M mod 37 29 -> 28", "(det % 10, det % 9, det % 37) == (2, 1, 29)", "(det % 10, det % 9, det % 37) == (2, 1, 28)"),
    ("root mod 3 2 -> 1", "if (r * r - r + 1) % 3 == 0] == [2]", "if (r * r - r + 1) % 3 == 0] == [1]"),
    ("order of J 4 -> 2", "(orders[S], orders[J], orders[B]) == (2, 4, 4)", "(orders[S], orders[J], orders[B]) == (2, 2, 4)"),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        d = tmp / ("m%d" % i)
        (d / "math" / "theorems").mkdir(parents=True)
        (d / "math" / "theorems" / "a.py").write_text(AUDIT.replace(old, new))
        procs.append((label, subprocess.Popen([sys.executable, str(d / "math" / "theorems" / "a.py")], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)))
    survived = []
    for label, p in procs:
        _, err = p.communicate(timeout=120)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    d = tmp / "unchanged"
    (d / "math" / "theorems").mkdir(parents=True)
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
