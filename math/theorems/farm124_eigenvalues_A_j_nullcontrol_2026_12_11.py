# CLASS: AUDIT
"""
Null-control for farm124_eigenvalues_A_j_2026_12_11.py (same date): each mutant changes ONE constant (the 137 in c2, the value at 137/15, the discriminant, p_j(1), the j = 0 eigenvalues, the bracket,
the asymptote) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "farm124_eigenvalues_A_j_2026_12_11.py").read_text()
MUTANTS = [
    ("c2 coefficient 137 -> 136", "(24 + 137 * j) * L + 13)) == 0", "(24 + 136 * j) * L + 13)) == 0"),
    ("value at 137/15", "sp.Rational(-23392, 3375)", "sp.Rational(-23391, 3375)"),
    ("discriminant leading coefficient", "== [4223025, -1873472,", "== [4223026, -1873472,"),
    ("discriminant has a real root", "sp.Poly(D, j).count_roots() == 0", "sp.Poly(D, j).count_roots() == 1"),
    ("p_j(1) = 26 + 122j -> 27", "[122 * j + 26, -152 * j - 24", "[122 * j + 27, -152 * j - 24"),
    ("eigenvalues at j = 0", "== [-0.4409, 3.18585, 9.25505]", "== [-0.4409, 3.18585, 9.25506]"),
    ("bracket 137/15 -> 136/15", "assert a < 0 < b < mp.mpf(137) / 15 < c and abs", "assert a < 0 < b < mp.mpf(136) / 15 < c and abs"),
    ("asymptote -13/137 -> -13/136", "big[0] * 10 ** 6 + mp.mpf(13) / 137", "big[0] * 10 ** 6 + mp.mpf(13) / 136"),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        d = tmp / ("m%d" % i)
        (d / "math" / "theorems").mkdir(parents=True)
        (d / "records").mkdir()
        shutil.copy(ROOT / "records" / "farm124_eigenvalues_A_j_2026_12_11.csv", d / "records")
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
    shutil.copy(ROOT / "records" / "farm124_eigenvalues_A_j_2026_12_11.csv", d / "records")
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=600)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
