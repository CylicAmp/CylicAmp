# CLASS: AUDIT
"""
Null-control for pasted_harvest051_rh_grh_bridge_audit_2026_12_10.py (same date): each mutant changes ONE constant of that audit (the energy factor 37, the Gram
factor 32, the Parseval factor 36, the edge count 666, li(5), the Schoenfeld constant 8 pi, the line ratios 154 / 204, the modulus 18480, the inert primes of
Q(sqrt(-9239)), the splitting of 2 in Q(sqrt(-3)), the measured ratios) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_harvest051_rh_grh_bridge_audit_2026_12_10.py").read_text()
MUTANTS = [
    ("energy factor 37 -> 36", "assert sum(E) == 37 * S2", "assert sum(E) == 36 * S2"),
    ("edges 666 -> 667", "assert math.comb(37, 2) == 666 == 6 * 111 == 18 * 37", "assert math.comb(37, 2) == 667 == 6 * 111 == 18 * 37"),
    ("Gram factor 32 -> 33", "assert sum(f) == 0 and quad == 32 * S2", "assert sum(f) == 0 and quad == 33 * S2"),
    ("Parseval factor 36 -> 35", "assert abs(nonprincipal - 36 * float(S2))", "assert abs(nonprincipal - 35 * float(S2))"),
    ("8/9 -> 7/9", "assert abs(float(v @ v) - 8 / 9 * nonprincipal)", "assert abs(float(v @ v) - 7 / 9 * nonprincipal)"),
    ("li(5) digits", 'mp.mpf("3.63458831003265")', 'mp.mpf("3.63458831013265")'),
    ("Schoenfeld 8 pi -> 9 pi", "np.log(x0) / (8 * math.pi)", "np.log(x0) / (9 * math.pi)"),
    ("like-with-like 154 -> 229", "assert round(ALL_ORIG / ALL_COMPACT) == 154", "assert round(ALL_ORIG / ALL_COMPACT) == 229"),
    ("modulus 18480 -> 18490", "assert Q == 18480 == 1680 * 11", "assert Q == 18490 == 1680 * 11"),
    ("inert primes of Q(sqrt(-9239))", "== [19, 23, 29, 31]", "== [19, 23, 29, 31, 37]"),
    ("2 split in Q(sqrt(-3))", '(splitting(2, 3), splitting(3, 3)) == ("inert", "ramified")', '(splitting(2, 3), splitting(3, 3)) == ("split", "ramified")'),
    ("measured ratio 0.0055 -> 0.0056", "== [0.0075, 0.0055, 0.0034, 0.0024, 0.0016]", "== [0.0075, 0.0056, 0.0034, 0.0024, 0.0016]"),
    ("f_0 = 5 does not break the identity", "assert Eg == 37 * sum(v * v for v in g) - 25 != 37", "assert Eg == 37 * sum(v * v for v in g) - 0 != 37"),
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
        _, err = p.communicate(timeout=300)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    d = tmp / "unchanged"
    (d / "math" / "theorems").mkdir(parents=True)
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=300)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
