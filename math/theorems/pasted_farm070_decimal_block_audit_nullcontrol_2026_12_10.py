# CLASS: AUDIT
"""
Null-control for pasted_farm070_decimal_block_audit_2026_12_10.py (same date): each mutant changes ONE constant of that audit (45, 145, 65, the block law, the roots, the general law, the step after 99,
770, the residual 4, the base-b law) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_farm070_decimal_block_audit_2026_12_10.py").read_text()
MUTANTS = [
    ("45 = 14 + 15 + 16 -> 13 + 15 + 16", "== 14 + 15 + 16 ==", "== 13 + 15 + 16 =="),
    ("running number sum 145 -> 146", "108, 126, 145]", "108, 126, 146]"),
    ("65 = 20 + 45 -> 19 + 45", "== 65 == 20 + 45 ==", "== 65 == 19 + 45 =="),
    ("F(t) = 10t + 45 -> 10t + 44", "== [10 * t + 45 for t in range(10)]", "== [10 * t + 44 for t in range(10)]"),
    ("digital roots: 9 first -> 0", "== [9, 1, 2, 3, 4, 5, 6, 7, 8, 9]", "== [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]"),
    ("general law 10 s(t) -> 10 t", "all(F(t) == 10 * s(t) + 45 for t in range(10000))", "all(F(t) == 10 * t + 45 for t in range(10000))"),
    ("step after 99: -80 -> +10", "F(10) - F(9) == -80", "F(10) - F(9) == 10"),
    ("770 -> 771", "== 14 * 55 == 770", "== 14 * 55 == 771"),
    ("residual 4 -> 5", "55 - 51 == 4", "55 - 51 == 5"),
    ("any base: b(b-1)/2 -> b(b+1)/2", "base * t + base * (base - 1) // 2", "base * t + base * (base + 1) // 2"),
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
        _, err = p.communicate(timeout=120)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    d = tmp / "unchanged"
    (d / "math" / "theorems").mkdir(parents=True)
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
