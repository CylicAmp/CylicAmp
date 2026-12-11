# CLASS: AUDIT
"""
Null-control for rule30_center_column_missing_region_2026_12_11.py (same date): each mutant changes ONE rule or constant (the center column, the hole and three-piece rows, the d = 18 count, the two strip cycles,
the left strip rule, Rule 30 itself) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "rule30_center_column_missing_region_2026_12_11.py").read_text()
MUTANTS = [
    ("center column bit flipped", '== "110111001100010110010011101011100111"', '== "110111001100010110010011101011100110"'),
    ("hole holds k + 1 center cells", "and len(cc) == 2 * n - 3 * w", "and len(cc) == 2 * n - 3 * w + 1"),
    ("three pieces: rows w + 1 .. n - 1", "assert cc == list(range(w, n)) and len(cc) == d", "assert cc == list(range(w + 1, n)) and len(cc) == d"),
    ("d = 18 live 169 -> 170", "[324, 169, 18, 11,", "[324, 170, 18, 11,"),
    ("right period 16384 -> 8192", "cycle(step_right, 37) == (0, 16384)", "cycle(step_right, 37) == (0, 8192)"),
    ("left transient 46 -> 45", "cycle(step_left, 37) == (46, 8)", "cycle(step_left, 37) == (45, 8)"),
    ("left strip rule mirrored wrong", "return [(s[j - 2] if j >= 2 else 0) ^ ((s[j - 1] if j >= 1 else 0) | s[j])", "return [s[j] ^ ((s[j - 1] if j >= 1 else 0) | (s[j - 2] if j >= 2 else 0))"),
    ("Rule 30 -> Rule 90", "rows.append({x: g(x - 1) ^ (g(x) | g(x + 1)) for x in range(-t, t + 1)})", "rows.append({x: g(x - 1) ^ g(x + 1) for x in range(-t, t + 1)})"),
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
        shutil.copy(ROOT / "records" / "rule30_center_column_missing_region_2026_12_11.csv", d / "records")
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
    shutil.copy(ROOT / "records" / "rule30_center_column_missing_region_2026_12_11.csv", d / "records")
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=600)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
