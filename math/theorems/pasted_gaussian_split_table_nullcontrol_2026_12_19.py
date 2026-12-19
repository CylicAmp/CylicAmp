# CLASS: AUDIT
"""
Null-control for pasted_gaussian_split_table_audit_2026_12_19.py: one change per mutant (the axis rule read as 1 mod 4, the
retained rule inverted, the component rule keeping composites, the count 29 read as 28, 27 up to units read as 29, 97 dropped
from the two-square list, the both-parts-prime Gaussian rows read as 16, the agreeing rows read as 40, the Gaussian kept total
read as 120, the norm total read as 5701); each must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_gaussian_split_table_audit_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ("axis rule 1 mod 4", "return isprime(x) and x % 4 == 3", "return isprime(x) and x % 4 == 1"),
    ("retained inverted", "a if g else 0, b if g else 0, 0 if g else a, 0 if g else b", "0 if g else a, 0 if g else b, a if g else 0, b if g else 0"),
    ("component keeps composites", "ka, kb = (a if isprime(a) else 0), (b if isprime(b) else 0)", "ka, kb = (a if a > 1 else 0), (b if isprime(b) else 0)"),
    ("29 read as 28", "assert len(GP) == 29\n", "assert len(GP) == 28\n"),
    ("27 up to units read as 29", "for a, b in GP}) == 27", "for a, b in GP}) == 29"),
    ("97 dropped", "assert P1 == [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97]", "assert P1 == [5, 13, 17, 29, 37, 41, 53, 61, 73, 89]"),
    ("both-prime Gaussian rows 16", "assert sorted(BOTH_GP) == [(2, 3), (2, 5), (2, 7), (3, 2), (5, 2), (7, 2)]", "assert len(BOTH_GP) == 16"),
    ("agreeing rows 40", "assert len(SAME) == 39", "assert len(SAME) == 40"),
    ("kept total 120", 'tot("gaussian_retained_" + part) == 119', 'tot("gaussian_retained_" + part) == 120'),
    ("norm total 5701", 'assert tot("norm") == 5700 ==', 'assert tot("norm") == 5701 =='),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_gauss_split_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new), encoding="utf-8")
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=200)
    finally:
        f.unlink()
    return label, r.returncode != 0 and "AssertionError" in r.stderr


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=200)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
