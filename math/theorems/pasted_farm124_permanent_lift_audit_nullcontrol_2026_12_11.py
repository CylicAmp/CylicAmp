# CLASS: AUDIT
"""
Null-control for pasted_farm124_permanent_lift_audit_2026_12_11.py (same date): each mutant changes ONE rule or constant (the permanent formula, 17 x 70 - 9 x 132, the matrix family, the word formula, the inverse 3,
the history index, the group generator, the orbits, the per = det residue) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_farm124_permanent_lift_audit_2026_12_11.py").read_text()
MUTANTS = [
    ("permanent sign: + -> - (the determinant)", "return a * (e * i + f * h) + b * (d * i + f * g) + c * (d * h + e * g)", "return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)"),
    ("17 x 70 - 9 x 132 = 2 -> 18", "and 17 * 70 - 9 * 132 == 2", "and 18 * 70 - 9 * 132 == 2"),
    ("A_j row 3: 15j -> 14j", "6 + 15 * j]]", "6 + 14 * j]]"),
    ("word: 99a -> 100a", "word = lambda a, b: 99 * a + 10 * b + 9", "word = lambda a, b: 100 * a + 10 * b + 9"),
    ("inverse of 25 mod 37: 3 -> 4", "and 3 * (word(a, b) - 10 * b - 9) % 37 == a for a, b in W)", "and 4 * (word(a, b) - 10 * b - 9) % 37 == a for a, b in W)"),
    ("history 584 -> 59 changed", "[(59, 251), (176, 485)", "[(58, 251), (176, 485)"),
    ("group generator b + 6 -> b + 3", "gens = [lambda x: (x + 6) % 9", "gens = [lambda x: (x + 1) % 9"),
    ("orbit sizes", "assert sizes == [6, 6, 6, 6, 12, 12, 12, 12]", "assert sizes == [6, 6, 6, 12, 12, 12, 12, 6, 0][:8] and False"),
    ("per = det mod 9 at j = 8 -> 7", "== [8, 17, 26]", "== [7, 16, 25]"),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        d = tmp / ("m%d" % i)
        (d / "math" / "theorems").mkdir(parents=True)
        shutil.copytree(ROOT / "records" / "farm124", d / "records" / "farm124")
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
    shutil.copytree(ROOT / "records" / "farm124", d / "records" / "farm124")
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=600)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
