# CLASS: AUDIT
"""
Null-control for pasted_p36_crt333_channels_farm059_audit_2026_12_10.py (same date): each mutant changes ONE constant of that audit (the hash, the cell shifts, the order of 12, the prime and prime-power counts,
the Euler factor of 37, the tail, the character sign, the Michael cells, and the FARM 059 algebra and counts) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_p36_crt333_channels_farm059_audit_2026_12_10.py").read_text()
import shutil
MUTANTS = [
    ("hash of p36/run.py", '.hexdigest() == "9996970de15b37d82ab6450af734f3ea6911c34e5afe65936079d12d57bacdcc"', '.hexdigest() == "9996970de15b37d82ab6450af734f3ea6911c34e5afe65936079d12d57bacdcd"'),
    ("shift of -x (3, 2) -> (3, 1)", "all(C[-x % M] == add(C[x], (3, 2)) for x in U)", "all(C[-x % M] == add(C[x], (3, 1)) for x in U)"),
    ("order of 12 mod 37 9 -> 12", "sympy.n_order(12, 37) == 9", "sympy.n_order(12, 37) == 12"),
    ("primes in cells 78496 -> 78497", "int(cnt.sum()) == 78496", "int(cnt.sum()) == 78497"),
    ("prime powers 78734 -> 78735", "npow == 78734", "npow == 78735"),
    ("Euler factor of 37: 1368 -> 1369", "removed = mp.log(3) / 8 + mp.log(37) / 1368", "removed = mp.log(3) / 8 + mp.log(37) / 1369"),
    ("tail 1.0004e-6 -> 1.1e-6", "(float(ZLD) - total) - 1.0004e-6", "(float(ZLD) - total) - 1.1e-6"),
    ("channel sign convention", "chi[x] = mp.exp(2j * mp.pi *", "chi[x] = mp.exp(-2j * mp.pi *"),
    ("Michael cell of 64 (0, 2) -> (0, 1)", "{C[x] for x in HM} == {(0, 0), (0, 2)}", "{C[x] for x in HM} == {(0, 0), (0, 1)}"),
    ("FARM: C - B = 3A - 8 -> 3A - 7", "c - b == 3 * a - 8 and", "c - b == 3 * a - 7 and"),
    ("FARM: minimum energy 1 -> 2", "assert m == 1 and", "assert m == 2 and"),
    ("FARM: six free gaps 462 -> 28", "splits(6, 6) == 462 ==", "splits(6, 6) == 28 =="),
    ("FARM: 840 share 1.9969 -> 1.997", "round(840 / 42066 * 100, 4) == 1.9969", "round(840 / 42066 * 100, 4) == 1.997"),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        d = tmp / ("m%d" % i)
        (d / "math" / "theorems").mkdir(parents=True)
        shutil.copytree(ROOT / "records" / "p_files", d / "records" / "p_files")
        shutil.copy(ROOT / "records" / "sha256sums_p36_p42_as_given_2026_12_10.txt", d / "records")
        (d / "math" / "theorems" / "a.py").write_text(AUDIT.replace(old, new))
        procs.append((label, subprocess.Popen([sys.executable, str(d / "math" / "theorems" / "a.py")], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)))
    survived = []
    for label, p in procs:
        _, err = p.communicate(timeout=900)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    d = tmp / "unchanged"
    (d / "math" / "theorems").mkdir(parents=True)
    shutil.copytree(ROOT / "records" / "p_files", d / "records" / "p_files")
    shutil.copy(ROOT / "records" / "sha256sums_p36_p42_as_given_2026_12_10.txt", d / "records")
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=900)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
