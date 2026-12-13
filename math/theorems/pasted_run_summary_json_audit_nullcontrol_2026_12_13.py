# CLASS: AUDIT
"""
Null-control for pasted_run_summary_json_audit_2026_12_13.py: one change per mutant (a new-record count, an inherited-table count,
a distinct-carrier count, the shared carrier); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "math" / "theorems" / "pasted_run_summary_json_audit_2026_12_13.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("48 new records", '"new_records": 47,', '"new_records": 48,'),
    ("101 inherited tables", '"inherited_tables": 102,', '"inherited_tables": 101,'),
    ("16 distinct carriers", '"distinct_carriers": 17,', '"distinct_carriers": 16,'),
    ("shared carrier 222", '"shared_carrier": 333,', '"shared_carrier": 222,'),
]
with tempfile.TemporaryDirectory() as tmp:
    survived = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, label
        f = SRC.parent / ("_nc_run_summary_m%d.py" % i)
        try:
            f.write_text(AUDIT.replace(old, new))
            r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=60)
        finally:
            f.unlink()
        if r.returncode == 0 or "AssertionError" not in r.stderr:
            survived.append(label)
    assert not survived, survived
    r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
