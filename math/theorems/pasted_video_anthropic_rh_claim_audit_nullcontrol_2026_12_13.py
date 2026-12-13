# CLASS: AUDIT
"""
Null-control for pasted_video_anthropic_rh_claim_audit_2026_12_13.py: one change per mutant (the start date, the Harvard verdict,
the Riemann count in Time's profile, the Subway verdict, p36's weight log p / n^2 -> log p / n); each copy must fail with an
AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_video_anthropic_rh_claim_audit_2026_12_13.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("start 10-05", "date(2026, 10, 6), date(2026, 11, 16)", "date(2026, 10, 5), date(2026, 11, 16)"),
    ("Harvard wrong", '"he went to Harvard": "right"', '"he went to Harvard": "wrong"'),
    ("Riemann once in the profile", 'PROFILE_COUNTS = {"riemann": 0,', 'PROFILE_COUNTS = {"riemann": 1,'),
    ("Subway right", '"Subway comparison has any basis": "wrong"', '"Subway comparison has any basis": "right"'),
    ("weight log p / n", "S += log(p) / n ** 2", "S += log(p) / n"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_video_rh_m%d.py" % i)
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
