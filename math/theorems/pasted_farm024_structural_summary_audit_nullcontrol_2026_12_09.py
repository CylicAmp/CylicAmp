# CLASS: AUDIT
"""
Null-control for pasted_farm024_structural_summary_audit_2026_12_09.py (same date): each mutant changes ONE constant of that audit to a wrong value (the offset, a count, a ratio, a
straddling pair, a digital root, a residue, an integral, the record-prime counts, ...) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_farm024_structural_summary_audit_2026_12_09.py").read_text()
MUTANTS = [
    ("offset 0.63458831003 -> 0.63458839", 'abs(offset - mp.mpf("0.63458831003265186439")) < mp.mpf(10) ** -19', 'abs(offset - mp.mpf("0.63458839003265186439")) < mp.mpf(10) ** -19'),
    ("paste offset taken as right", 'abs(offset - mp.mpf("0.6345883908")) > mp.mpf("8.0e-8")', 'abs(offset - mp.mpf("0.6345883908")) < mp.mpf("8.0e-8")'),
    ("count 1226 -> 1227", "(10 ** 4, 1226)", "(10 ** 4, 1227)"),
    ("step-down 0.12246 -> 0.13246", '(mp.li(7) - li5) - 1 - mp.mpf("0.12246345596495420490")', '(mp.li(7) - li5) - 1 - mp.mpf("0.13246345596495420490")'),
    ("peak prime 8597 -> 8599", "[967, 8597, 88789]", "[967, 8599, 88789]"),
    ("ratio 2.1129 -> 2.1329", '(10 ** 4, "22.94189", "2.1129")', '(10 ** 4, "22.94189", "2.1329")'),
    ("straddling pair (53, 59) -> (53, 61)", "(7, 11), (53, 59), (401, 409), (2971, 2999), (22013, 22027)]\nassert all(inc_", "(7, 11), (53, 61), (401, 409), (2971, 2999), (22013, 22027)]\nassert all(inc_"),
    ("integral 7..11: 1.8340 -> 1.8384", "round(float(ints[(7, 11)]), 4) == 1.8340", "round(float(ints[(7, 11)]), 4) == 1.8384"),
    ("digital root of 967: 4 -> 5", "967: (4, 1)", "967: (5, 1)"),
    ("residue of 8597 mod 6: 5 -> 1", "8597: (2, 5)", "8597: (2, 1)"),
    ("record primes 99 -> 100", "len(records) == 99", "len(records) == 100"),
    ("record residues (40, 59) -> (59, 40)", "(res.count(1), res.count(5)) == (40, 59)", "(res.count(1), res.count(5)) == (59, 40)"),
    ("alternation chance 1/4 -> 1/2", "alternating / 8 == 0.25", "alternating / 8 == 0.5"),
    ("RH-bound ratio window", "assert 0.96 < worst < 1", "assert 0.5 < worst < 0.9"),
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
        _, err = p.communicate(timeout=240)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    d = tmp / "unchanged"
    (d / "math" / "theorems").mkdir(parents=True)
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=240)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
