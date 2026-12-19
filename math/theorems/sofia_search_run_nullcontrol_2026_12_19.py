# CLASS: AUDIT
"""
Null-control for sofia_search_run_audit_2026_12_19.py: one change per mutant (a k of the n = 500 list changed, 308 digits read as
309, q read as 17 mod 37, p built as k x 2^n + 1, the baseline 90 read as 91, the excluded classes read as 0 and 26, the n = 500 tie
read as with class 30, the mean 3.71 read as 3.72, the summary read as 8 found, the record's k read as 12 mod 37, the record read as
388343 digits); each must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "sofia_search_run_audit_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ("a k changed", "4766550], 1000: [2506077]", "4766551], 1000: [2506077]"),
    ("308 digits read as 309", "2506077: 308}", "2506077: 309}"),
    ("q read as 17", "q % 37 == 16 and", "q % 37 == 17 and"),
    ("p as k 2^n + 1", "        p = k * 2 ** n - 1\n        q = 2 * p + 1", "        p = k * 2 ** n + 1\n        q = 2 * p + 1"),
    ("baseline 90 read as 91", "{500: 90, 1000: 34, 2000: 6}", "{500: 91, 1000: 34, 2000: 6}"),
    ("excluded classes 0 and 26", "not in (0, 18)", "not in (0, 26)"),
    ("tie with class 30", "== classes[(500, 34)]", "== classes[(500, 30)]"),
    ("mean 3.72", "round(130 / 35, 2) == 3.71", "round(130 / 35, 2) == 3.72"),
    ("summary 8 found", '"SUMMARY: 7 Sofia primes found" in OUT', '"SUMMARY: 8 Sofia primes found" in OUT'),
    ("record k 12 mod 37", "assert K % 37 == 11 and", "assert K % 37 == 12 and"),
    ("record 388343 digits", "N * math.log10(2)) + 1 == 388342", "N * math.log10(2)) + 1 == 388343"),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_sofia_run_m%d.py" % i)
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
