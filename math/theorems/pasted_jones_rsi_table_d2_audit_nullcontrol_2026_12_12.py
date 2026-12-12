# CLASS: AUDIT
"""
Null-control for pasted_jones_rsi_table_d2_audit_2026_12_12.py (same date): each mutant changes ONE thing (the weights of g_kappa, the explosion rule, a
table cell, the settled-slope formula, a count, a date) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_jones_rsi_table_d2_audit_2026_12_12.py").read_text()
MUTANTS = [
    ("g_kappa weights swapped", "return s * L5 + (1 - s) * L2", "return s * L2 + (1 - s) * L5"),
    ("constant-elasticity rule (b0 > 0)", "return c * b0 + lam * (1 - s) > 0", "return c * b0 > 0"),
    ("225 -> 224", "(-0.032, 1.68, (3435, 225))", "(-0.032, 1.68, (3435, 224))"),
    ("b0 -0.032 -> -0.031", "(-0.032, 1.68, (3435, 225))", "(-0.031, 1.68, (3435, 225))"),
    ("settled slope with ln 2", "return c * lam * L5 / (beta(lam, s, c, b0) - lam)", "return c * lam * L2 / (beta(lam, s, c, b0) - lam)"),
    ("D3 740 cell marked infinity", "(-0.009, (740, 48))", "(-0.009, INF)"),
    ("a 0.35 -> 0.34", "(0.25, 0.35, [(0.009", "(0.25, 0.34, [(0.009"),
    ("6 negative beta -> 5", "assert len(neg) == 6 and", "assert len(neg) == 5 and"),
    ("gamma 1.08 -> 1.09", "round(1 / beta(1, 0.75, 6, -0.029), 2) == 1.08", "round(1 / beta(1, 0.75, 6, -0.029), 2) == 1.09"),
    ("58 days -> 59", "datetime.date(2026, 10, 13)).days == 58", "datetime.date(2026, 10, 13)).days == 59"),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        f = tmp / ("m%d.py" % i)
        f.write_text(AUDIT.replace(old, new))
        procs.append((label, subprocess.Popen([sys.executable, str(f)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)))
    survived = []
    for label, p in procs:
        _, err = p.communicate(timeout=600)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    f = tmp / "unchanged.py"
    f.write_text(AUDIT)
    r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=600)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
