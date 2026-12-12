# CLASS: AUDIT
"""
Null-control for pipeline_widget_video_audit_2026_12_12.py (same date): each mutant changes ONE thing (a value read from the recording, one of the widget's
definitions, a tie to the repo) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pipeline_widget_video_audit_2026_12_12.py").read_text()
MUTANTS = [
    ("579 read as 245 mod 333", '(51.0, 579, (14, 4, 2, 2, 7, "975", 396, 3, 24, 246)),', '(51.0, 579, (14, 4, 2, 2, 7, "975", 396, 3, 24, 245)),'),
    ("alternating sum as L + C + R", '"AS": L - C + R,', '"AS": L + C + R,'),
    ("displacement signed", '"MD": abs(n - rev),', '"MD": n - rev,'),
    ("reversal without leading zeros", '"MR": "%d%d%d" % (R, C, L),', '"MR": str(100 * R + 10 * C + L),'),
    ("outer difference as L - R", '"OD": R - L,', '"OD": L - R,'),
    ("digital root as n mod 9", "return 0 if n == 0 else 1 + (n - 1) % 9", "return n % 9"),
    ("946 read as 22 mod 37", '(58.5, 946, (15, -3, -5, 2, 11, "649", 297, 1, 21, None)),', '(58.5, 946, (15, -3, -5, 2, 11, "649", 297, 1, 22, None)),'),
    ("mod 11 identity -> mod 7", "(w[\"AS\"] - n) % 11 == 0", "(w[\"AS\"] - n) % 7 == 0"),
    ("seed class with 580", "== [246, 579, 912]", "== [246, 580, 912]"),
    ("FARM 124 word 99a + 10b + 8", "N = 99 * a + 10 * b + 9\n", "N = 99 * a + 10 * b + 8\n"),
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
