# CLASS: AUDIT
"""
Null-control for pasted_project_panama_cartoon_audit_2026_12_13.py: each mutant changes one number or verdict in a scratch copy
(data-center total, education total, vendor upper bound, settlement works count, the 'rare books' verdict, the seller's weekly count); the copy must fail
with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_project_panama_cartoon_audit_2026_12_13.py").read_text()
MUTANTS = [
    ("data centers $40B", "INFRA = 50_000_000_000", "INFRA = 40_000_000_000"),
    ("education $1M only", "EDU = 1_000_000 + 500_000", "EDU = 1_000_000"),
    ("vendor upper 1.5 million", "lo, hi, days = 500_000, 2_000_000, 182", "lo, hi, days = 500_000, 1_500_000, 182"),
    ("700,000 works", "WORKS, PAID = 482_460, 1_500_000_000", "WORKS, PAID = 700_000, 1_500_000_000"),
    ("rare books back to 'not shown'", '("\'rare books\'", "right",', '("\'rare books\'", "not shown",'),
    ("seller before 40 a week", "BEFORE, AFTER = 20, 200", "BEFORE, AFTER = 40, 200"),
]
with tempfile.TemporaryDirectory() as tmp:
    survived = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, label
        f = pathlib.Path(tmp) / ("m%d.py" % i)
        f.write_text(AUDIT.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=60)
        if r.returncode == 0 or "AssertionError" not in r.stderr:
            survived.append(label)
    assert not survived, survived
    f = pathlib.Path(tmp) / "same.py"
    f.write_text(AUDIT)
    r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
