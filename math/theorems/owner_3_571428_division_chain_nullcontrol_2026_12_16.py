# CLASS: AUDIT
"""
Null-control for owner_3_571428_division_chain_audit_2026_12_16.py: one change per mutant (6 x 4 -> 25, 0.510204 -> 0.510205,
714 -> 715, 3.571428 as 25/7 x (1 - 0.0000016), 1.9600003136 -> 1.9600003163, 3136 -> 3163, 24.999996 -> 24.999969, 41.714244 ->
41.714424, 127.7501277501 -> 127.7501277510, the typed divisor giving the owner's result, 0.0816325714 -> 0.0816325741, 13 + 44 ->
58, 571428 without the factor 37); each must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "owner_3_571428_division_chain_audit_2026_12_16.py"
RUN = SRC.read_text()
MUTANTS = [
    ("6 x 4", "assert 6 * 4 == 24 and 2 + 4 == 6", "assert 6 * 4 == 25 and 2 + 4 == 6"),
    ("0.510205", 'assert D("3.571428") / 7 == D("0.510204")', 'assert D("3.571428") / 7 == D("0.510205")'),
    ("715", "assert 510 + 204 == 714 and", "assert 510 + 204 == 715 and"),
    ("25/7 factor", 'F(25, 7) * (1 - F(16, 10 ** 8))', 'F(25, 7) * (1 - F(16, 10 ** 7))'),
    ("1.9600003163", 'assert trunc(q, 10) == D("1.9600003136")', 'assert trunc(q, 10) == D("1.9600003163")'),
    ("3163", "assert 196 * 16 == 3136 == 56 * 56", "assert 196 * 16 == 3163 == 56 * 56"),
    ("24.999969", 'D("24.999996") == 25 - D("0.000004")', 'D("24.999969") == 25 - D("0.000004")'),
    ("41.714424", 'assert 73 * D("0.571428") == D("41.714244")', 'assert 73 * D("0.571428") == D("41.714424")'),
    ("127.75...10", 'assert trunc(r, 10) == D("127.7501277501")', 'assert trunc(r, 10) == D("127.7501277510")'),
    ("typed divisor gives it", 'trunc(r_typed, 10) != D("127.7501277501")', 'trunc(r_typed, 10) == D("127.7501277501")'),
    ("0.0816325741", 'assert trunc(s, 10) == D("0.0816325714")', 'assert trunc(s, 10) == D("0.0816325741")'),
    ("58", "and 13 + 44 == 57", "and 13 + 44 == 58"),
    ("no 37", "2 ** 2 * 3 ** 3 * 11 * 13 * 37", "2 ** 2 * 3 ** 3 * 11 * 13 * 41"),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_owner_3_571428_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new))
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
