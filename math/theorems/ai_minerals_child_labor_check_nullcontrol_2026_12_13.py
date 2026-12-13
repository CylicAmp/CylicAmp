# CLASS: AUDIT
"""
Null-control for ai_minerals_child_labor_check_2026_12_13.py: one change per mutant (covered-country smelters, compliant
smelters, year listed, a verdict); each copy must fail with an AssertionError; the unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "ai_minerals_child_labor_check_2026_12_13.py").read_text()
MUTANTS = [
    ("32 covered", "SUPPLIERS, COMPLIANT, COVERED = 164, 206, 31", "SUPPLIERS, COMPLIANT, COVERED = 164, 206, 32"),
    ("164 compliant", "SUPPLIERS, COMPLIANT, COVERED = 164, 206, 31", "SUPPLIERS, COMPLIANT, COVERED = 206, 164, 31"),
    ("listed 2010", "LISTED, NOW = 2009, 2026", "LISTED, NOW = 2010, 2026"),
    ("third parties wrong", '("bought through third parties", "right",', '("bought through third parties", "wrong",'),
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
print("null-control: %d of %d mutants make the check fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
