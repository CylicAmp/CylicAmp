# CLASS: AUDIT
"""
Null-control for egor_v6_8_migration_through_egor_2026_12_14.py: one change per mutant (700 inherited rows for 701, the second
publication allowed, the type probe expected to pass, four distinct tau values for five, the plain copy expected to hold the 101 seeds,
the WITHOUT ROWID probe expecting another error); each copy must fail with an AssertionError; the unchanged file passes.
The probes carry their own null model as well: the V4.5 check, run on the same damaged children, passes 8 of them.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "egor_v6_8_migration_through_egor_2026_12_14.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("700 rows", "assert checked == (18, 4, 701), checked", "assert checked == (18, 4, 700), checked"),
    ("second publication allowed", 'assert outcome(publish, other, final) == "caught"', 'assert outcome(publish, other, final) == "passed"'),
    ("type change expected to pass", 'assert R[5] == ("caught", "passed")', 'assert R[5] == ("passed", "passed")'),
    ("four tau values", "assert len(set(tau[:5])) == 5", "assert len(set(tau[:5])) == 4"),
    ("plain copy holds 101", 'assert count(td / "plain_copy.sqlite", "seeds") == 0', 'assert count(td / "plain_copy.sqlite", "seeds") == 101'),
    ("WITHOUT ROWID other error", '"error: OperationalError")', '"error: KeyError")'),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_v68_m%d.py" % i)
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
