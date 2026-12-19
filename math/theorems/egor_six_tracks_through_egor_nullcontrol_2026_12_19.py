# CLASS: AUDIT
"""
Null-control for egor_six_tracks_through_egor_2026_12_19.py: one change per mutant (100 left out of T_R = 10, one more seed in the full
branch classes, one more (3n+1)/4 step, 1371's residue read as 3, the 1ab1 gap with ab - 12, 027's digit sum read as 10, 1371371 read as
0 mod 73, d = 9 left out of the all-divisible bricks, the brick mirror dropped, 34123 left out of 1234's primes, one more inherited row,
a dropping by 1 for 2 on each step); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_six_tracks_through_egor_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ("100 left out", "assert TR10 == [19, 28, 37, 46, 55, 64, 73, 82, 91, 100]", "assert TR10 == [19, 28, 37, 46, 55, 64, 73, 82, 91]"),
    ("5833 seeds", "(4920, 4374, 5832)", "(4920, 4374, 5833)"),
    ("1641 steps", "WHERE a >= 2\")[0][0] == 1640", "WHERE a >= 2\")[0][0] == 1641"),
    ("1371 residue 3", "1371: (138, 372, 234, 2)", "1371: (138, 372, 234, 3)"),
    ("ab - 12", "all(g == 9 * ((n - 1001) // 10 - 11)", "all(g == 9 * ((n - 1001) // 10 - 12)"),
    ("027 sum 10", "(37, 3, \"027\", 9)", "(37, 3, \"027\", 10)"),
    ("1371371 = 0 mod 73", "(\"1371371\", 66)", "(\"1371371\", 0)"),
    ("d = 9 left out", "assert ALL3 == [0, 3, 6, 9]", "assert ALL3 == [0, 3, 6]"),
    ("mirror dropped", "GRID[6] == [r[::-1] for r in GRID[3]]", "GRID[6] == [r for r in GRID[3]]"),
    ("34123 left out", "1234: [23, 34123]", "1234: [23]"),
    ("one more inherited row", "assert checked == (18, 4, 45921), checked", "assert checked == (18, 4, 45922), checked"),
    ("a drops by 1", "BRANCH[nx][0] == BRANCH[n][0] - 2", "BRANCH[nx][0] == BRANCH[n][0] - 1"),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_egor_six_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new), encoding="utf-8")
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=280)
    finally:
        f.unlink()
    return label, r.returncode != 0 and "AssertionError" in r.stderr


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:                    # four at a time (CI allows 300 s per file)
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=280)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
