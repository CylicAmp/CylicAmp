# CLASS: AUDIT
"""
Null-control for pasted_ai_value_chain_collage_audit_2026_12_13.py: one change per mutant (a mineral word counted once in the
profile, the EV share, the DRC share, a collage verdict); each copy must fail with an AssertionError; the unchanged file passes.
(The recount against the fetched Time pages runs only where those pages are given; they are not committed.)
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_ai_value_chain_collage_audit_2026_12_13.py").read_text()
MUTANTS = [
    ("cobalt once in the profile", 'PROFILE_COUNTS = {"mineral": 0, "cobalt": 0,', 'PROFILE_COUNTS = {"mineral": 0, "cobalt": 1,'),
    ("EV share 43%", "EV_KT, EV_SHARE = 113, 39", "EV_KT, EV_SHARE = 113, 43"),
    ("DRC 77%", "MINED_KT, DRC_PCT = 270, 73", "MINED_KT, DRC_PCT = 270, 77"),
    ("Bartz date wrong", '("Bartz v. Anthropic PBC order of June 23, 2025", "right",', '("Bartz v. Anthropic PBC order of June 23, 2025", "wrong",'),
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
