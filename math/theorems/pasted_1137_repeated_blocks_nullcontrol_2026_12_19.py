# CLASS: AUDIT
"""
Null-control for pasted_1137_repeated_blocks_audit_2026_12_19.py: one change per mutant (the k = 2 residue mod 37 read as 2, 1137 mod 73
read as 43, the 73/137 lock at 4 | k, the four-way lock at 12 | k, the width-2 period read as 8, the width-6 period read as 3, the width-8
period for 73 read as 8, 37 counted as width-free, 6k for 3k mod 9, the recurrence with 10^(m+1), the r = 1 case read as period 1, 25
digits for the first four-way lock); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_1137_repeated_blocks_audit_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ("k = 2 residue 2", "assert [N(1137, 4, k) % 37 for k in (3, 1, 2)] == [0, 27, 1]",
     "assert [N(1137, 4, k) % 37 for k in (3, 1, 2)] == [0, 27, 2]"),
    ("1137 mod 73 = 43", "1137 % 73 == 42", "1137 % 73 == 43"),
    ("lock at 4 | k", "(k % 2 == 0) for k in range(1, K + 1))", "(k % 4 == 0) for k in range(1, K + 1))"),
    ("four-way at 12 | k", "assert ALL4 == list(range(6, 61, 6))", "assert ALL4 == list(range(12, 61, 12))"),
    ("width 2 period 8", "period(37, 2, 73) == period(37, 2, 137) == 4", "period(37, 2, 73) == period(37, 2, 137) == 8"),
    ("width 6 period 3", "assert period(1137, 6, 37) == 37", "assert period(1137, 6, 37) == 3"),
    ("width 8 period 8", "73: [2, 8, 4, 8, 73, 8, 4, 8, 2]", "73: [2, 8, 4, 8, 8, 8, 4, 8, 2]"),
    ("37 width-free", "if len(set(row)) == 1] == [9]", "if len(set(row)) == 1] == [9, 37]"),
    ("6k mod 9", "N(1137, m, k) % 9 == 3 * k % 9", "N(1137, m, k) % 9 == 6 * k % 9"),
    ("recurrence 10^(m+1)", "R = (pow(10, m, q) * R + B) % q", "R = (pow(10, m + 1, q) * R + B) % q"),
    ("r = 1 period 1", "return q if r == 1 else n_order(r, q)", "return 1 if r == 1 else n_order(r, q)"),
    ("25 digits", "len(str(N(1137, 4, 6))) == 24", "len(str(N(1137, 4, 6))) == 25"),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_1137_blocks_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new), encoding="utf-8")
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=250)
    finally:
        f.unlink()
    return label, r.returncode != 0 and "AssertionError" in r.stderr


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=250)
assert r.returncode == 0 and "faults that change a number: none" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
