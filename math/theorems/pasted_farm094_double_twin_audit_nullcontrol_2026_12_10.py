# CLASS: AUDIT
"""
Null-control for pasted_farm094_double_twin_audit_2026_12_10.py (same date): each mutant changes ONE constant of that audit (428, M = 213, 4714, the excluded counts, the 18-classes, 421, the inward t = 15,
the census 372 / 224 and its five midpoints, the first seam) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_farm094_double_twin_audit_2026_12_10.py").read_text()
MUTANTS = [
    ("L + R = 428 -> 427", "L(d) + R(d) == 428", "L(d) + R(d) == 427"),
    ("M = c - 1 -> c", "c, M0 = 214, 213", "c, M0 = 214, 214"),
    ("exclusion count 4714 -> 4713", "assert checks == 4714", "assert checks == 4713"),
    ("excluded at M = +-1: 3 -> 4", "else 3 if M in (1, p - 1) else 4)", "else 4 if M in (1, p - 1) else 4)"),
    ("odd M class 9 -> 0 mod 18", "(0 if M % 2 == 0 else 9)", "(0 if M % 2 == 0 else 0)"),
    ("t = 207 quadruple 421 -> 423", "== (5, 7, 419, 421) and all", "== (5, 7, 419, 423) and all"),
    ("four-prime t for 213: drop 15", "assert four == [15, 207]", "assert four == [207]"),
    ("census 372 -> 373", "assert len(conf) == 372", "assert len(conf) == 373"),
    ("census midpoints 224 -> 242", "len(per) == 224", "len(per) == 242"),
    ("maximizing midpoints", "== [825, 840, 924, 969, 975]", "== [825, 840, 924, 969, 976]"),
    ("first seam t 666 -> 333", "assert first == (2664, 666)", "assert first == (2664, 333)"),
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
        _, err = p.communicate(timeout=600)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    d = tmp / "unchanged"
    (d / "math" / "theorems").mkdir(parents=True)
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=600)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
