# CLASS: AUDIT
"""
Null-control for pasted_concatenation_closure_3alpha_audit_2026_12_10.py (same date): each mutant changes ONE constant or rule of that audit (|S|, the generator, d_b, the decoupling rule, the fixed-point count, the orbit
period, the equivalence modulus, the mod-9 grid, the m = 29 widths, the m = 21 row, the 2784 count, the prime trichotomy) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_concatenation_closure_3alpha_audit_2026_12_10.py").read_text()
MUTANTS = [
    ("|S| = m -> m + 1", "assert len(s) == m and", "assert len(s) == m + 1 and"),
    ("generator (3, 1 - 3a) -> (3, 1 - 2a)", "((1 - 3 * al) * t) % m) for t in range(m)}", "((1 - 2 * al) * t) % m) for t in range(m)}"),
    ("d_b = gcd(3a - 1) -> gcd(3a + 1)", "db, dd = gcd(3 * al - 1, m), gcd(3 * al + 2, m)", "db, dd = gcd(3 * al + 1, m), gcd(3 * al + 2, m)"),
    ("decoupling: drop the congruence", "== (r == 1) == (m % 9 != 0 and (3 * al - 1) % (m // da) == 0)", "== (r == 1) == (m % 9 != 0)"),
    ("fixed points d_b -> d_b + 1", "assert fp == sorted((a0 + k * q) % m for k in range(db))", "assert fp == sorted((a0 + k * q) % m for k in range(db + 1))"),
    ("orbit period multiple of d_b/gcd -> of d_b", "need = db // gcd(db, b)", "need = db"),
    ("equivalence 9 -> 3", "((9 * (a1 - a2)) % m == 0)", "((3 * (a1 - a2)) % m == 0)"),
    ("mod-9 grid", "(3, 1), (3, 4), (3, 7), (6, 2)", "(3, 2), (3, 4), (3, 7), (6, 2)"),
    ("m = 29 collapse widths [1, 26] -> [1, 25]", "or (3 * pow(10, w, 29) + 2) % 29 == 0] == [1, 26]", "or (3 * pow(10, w, 29) + 2) % 29 == 0] == [1, 25]"),
    ("m = 21 row w = 4 d_diag 7 -> 1", "4: (1, 7, 7)", "4: (1, 7, 1)"),
    ("2784 pairs -> 2785", "assert cnt == 2784", "assert cnt == 2785"),
    ("prime trichotomy allows (p, p)", "in {(p, 1), (1, p), (1, 1)}", "in {(p, 1), (1, p), (1, 1), (p, p)} and False"),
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
