# CLASS: AUDIT
"""
Null-control for pasted_palindrome_abccba_mod37_audit_2026_12_10.py (same date): each mutant changes ONE constant of that audit (the coefficients mod 37, the exact identity, the inverse 11, the range -18..18,
the condition a + c = 2b, the counts 50 / 950 / 900 / 45, the a = 0 values, the factor 407, 222b) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_palindrome_abccba_mod37_audit_2026_12_10.py").read_text()
MUTANTS = [
    ("coefficient of b 20 -> 21", "(100001 % 37, 10010 % 37, 1100 % 37) == (27, 20, 27)", "(100001 % 37, 10010 % 37, 1100 % 37) == (27, 21, 27)"),
    ("exact identity 2703 -> 2704", "(100001 + 10, 10010 - 20, 1100 + 10) == (37 * 2703, 37 * 270, 37 * 30)", "(100001 + 10, 10010 - 20, 1100 + 10) == (37 * 2704, 37 * 270, 37 * 30)"),
    ("inverse of -10 11 -> 12", "assert (-10 * 11) % 37 == 1", "assert (-10 * 12) % 37 == 1"),
    ("range of a + c - 2b to 19", "assert deltas == set(range(-18, 19))", "assert deltas == set(range(-19, 20))"),
    ("condition a + c = 2b -> a + c = b", "assert all((p(a, b, c) % 37 == 0) == (a + c == 2 * b) for a, b, c in TRIPLES)", "assert all((p(a, b, c) % 37 == 0) == (a + c == b) for a, b, c in TRIPLES)"),
    ("50 -> 51 solutions", "assert len(SOL) == 50 and", "assert len(SOL) == 51 and"),
    ("950 -> 949", ") == 950", ") == 949"),
    ("six-digit count 45 -> 50", "if p(*t) % 37 == 0) == 45", "if p(*t) % 37 == 0) == 50"),
    ("900 -> 1000 six-digit", "assert len(six) == 900 and", "assert len(six) == 1000 and"),
    ("a = 0 values", "== [0, 12210, 24420, 36630, 48840]", "== [0, 2220, 4440, 6660, 8880]"),
    ("407 -> 403", "(p(*t) % 407 == 0) == (t in SOL)", "(p(*t) % 403 == 0) == (t in SOL)"),
    ("222 b -> 221 b", "== 222 * b for a, b, c in SOL)", "== 221 * b for a, b, c in SOL)"),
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
