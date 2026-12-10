# CLASS: AUDIT
"""
Null-control for pasted_erdos_straus_840_audit_2026_12_10.py (same date): each mutant changes ONE choice or constant (the start of x, least m, y = p m, the six classes, the any-split depths,
the Chebyshev count, the deepest witness) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_erdos_straus_840_audit_2026_12_10.py").read_text()
GIVEN_NAME = "pasted_erdos_straus_840_as_given_2026_12_10.json"
GIVEN_TEXT = (ROOT / "records" / GIVEN_NAME).read_text()
MUTANTS = [
    ("x = ceil(p/4) -> floor(p/4) + 1 for all", "x = -(-p // 4) + k", "x = p // 4 + 2 + k"),
    ("least m -> largest m", "m, n = pairs[0]", "m, n = pairs[-1]"),
    ("y = p m -> y = m", "rec[p] = [p, x, p * m, p * n, k]", "rec[p] = [p, x, m, p * n, k]"),
    ("classes: squares -> squares plus 841", "SQUARES = sorted({r * r % 840 for r in UNITS})", "SQUARES = sorted({r * r % 840 for r in UNITS} | {11})"),
    ("any-split deepest 14 -> 15", "assert max(hist_any) == 14 and", "assert max(hist_any) == 15 and"),
    ("87481 any-split offset 7 -> 15", "k_any[87481] == 7", "k_any[87481] == 15"),
    ("first any-split depth-14 prime", "== 14) == 118801", "== 14) == 87481"),
    ("Chebyshev count 78494 -> 78498", "assert coprime == 78494", "assert coprime == 78498"),
    ("deepest witness z", "[87481, 21886, 30880793, 1914609166, 15]", "[87481, 21886, 30880793, 1914609167, 15]"),
    ("bias: only 121 above average", "== [409]", "== []"),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        d = tmp / ("m%d" % i)
        (d / "math" / "theorems").mkdir(parents=True)
        (d / "records").mkdir()
        (d / "records" / GIVEN_NAME).write_text(GIVEN_TEXT)
        shutil.copytree(ROOT / "records" / "p_files", d / "records" / "p_files")
        shutil.copy(ROOT / "records" / "sha256sums_p36_p42_as_given_2026_12_10.txt", d / "records")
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
    (d / "records").mkdir()
    (d / "records" / GIVEN_NAME).write_text(GIVEN_TEXT)
    shutil.copytree(ROOT / "records" / "p_files", d / "records" / "p_files")
    shutil.copy(ROOT / "records" / "sha256sums_p36_p42_as_given_2026_12_10.txt", d / "records")
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
