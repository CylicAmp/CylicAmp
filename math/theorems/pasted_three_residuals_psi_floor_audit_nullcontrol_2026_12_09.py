# CLASS: AUDIT
"""
Null-control for pasted_three_residuals_psi_floor_audit_2026_12_09.py (same date): each mutant changes ONE constant of that audit (the ratio maximum, the last x where the bound fails, the maximum of R and
where it occurs, the sums of the smooth terms, E and RR at n = 10^6, the E_smooth + log n range, ...) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_three_residuals_psi_floor_audit_2026_12_09.py").read_text()
MUTANTS = [
    ("ratio maximum 0.8824 -> 0.9124", "abs(ratio[hi].max() - 0.8824) < 1e-3", "abs(ratio[hi].max() - 0.9124) < 1e-3"),
    ("last failure below 101: 100 -> 98", "assert below.max() == 100 and", "assert below.max() == 98 and"),
    ("max of R 0.12148629 -> 0.1315", "abs(R.max() - 0.12148629) < 1e-7", "abs(R.max() - 0.1315) < 1e-7"),
    ("RR at 3e5", "3 * 10 ** 5: (-340.057, -327.811)", "3 * 10 ** 5: (-340.057, -337.811)"),
    ("E_smooth + log n minimum", "-1.05 < min(dev) < -1.03", "-0.95 < min(dev) < -0.93"),
    ("lcm identity checked up to 300 -> a wrong value", "assert Fraction(num, den) == math.lcm(*range(1, x + 1))                   # prod", "assert Fraction(num, den) == math.lcm(*range(1, x + 1)) + 1                   # prod"),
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
        _, err = p.communicate(timeout=280)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    d = tmp / "unchanged"
    (d / "math" / "theorems").mkdir(parents=True)
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=280)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
