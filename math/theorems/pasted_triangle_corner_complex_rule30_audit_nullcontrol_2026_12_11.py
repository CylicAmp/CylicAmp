# CLASS: AUDIT
"""
Null-control for pasted_triangle_corner_complex_rule30_audit_2026_12_11.py (same date): each mutant changes ONE rule or constant of that audit (the corner rule, the regime thresholds, the hole side, the three-piece counts,
Rule 30 itself, the corner cones, the boundary phase, the live counts, the center column, 703) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_triangle_corner_complex_rule30_audit_2026_12_11.py").read_text()
MUTANTS = [
    ("corner rule a >= n - w -> a > n - w", "corner = lambda v, k: v[k] >= n - w", "corner = lambda v, k: v[k] > n - w"),
    ("full iff 3w >= 2n -> 3w >= 2n + 1", "assert (mF == 0) == (3 * w >= 2 * n)", "assert (mF == 0) == (3 * w >= 2 * n + 1)"),
    ("hole side k = 2n - 3w -> 2n - 3w + 1", "k = 2 * n - 3 * w\n        assert", "k = 2 * n - 3 * w + 1\n        assert"),
    ("three pieces: F = 3w^2 -> 3w^2 + 1", "3 * w * w, n * n - 3 * w * w)", "3 * w * w + 1, n * n - 3 * w * w)"),
    ("Rule 30 -> Rule 90 (drop the OR)", "g(x - 1) ^ (g(x) | g(x + 1))", "g(x - 1) ^ g(x + 1)"),
    ("right corner cone shifted", "(b >= n - w) == (t >= n - w and x >= (n - w) - (t - (n - w)))", "(b >= n - w) == (t >= n - w and x >= (n - w) - (t - (n - w)) + 1)"),
    ("right depth-1 diagonal phase", "all(G[t][t - 1] == t % 2 for t in range(1, n))", "all(G[t][t - 1] == 1 - t % 2 for t in range(1, n))"),
    ("live counts at w = 18", '"right": [324, 171]', '"right": [324, 172]'),
    ("center column: from row w + 1", "assert all(not region(t, 0, w) for t in range(w, n))", "assert all(not region(t, 0, w) for t in range(w - 1, n)) and w > 0"),
    ("703 = 19 x 37 -> 18 x 37", "703 == 19 * 37", "703 == 18 * 37"),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        d = tmp / ("m%d" % i)
        (d / "math" / "theorems").mkdir(parents=True)
        (d / "records").mkdir()
        shutil.copy(ROOT / "records" / "pasted_triangle_corner_complex_as_given_2026_12_11.csv", d / "records")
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
    (d / "records").mkdir()
    shutil.copy(ROOT / "records" / "pasted_triangle_corner_complex_as_given_2026_12_11.csv", d / "records")
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=600)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
