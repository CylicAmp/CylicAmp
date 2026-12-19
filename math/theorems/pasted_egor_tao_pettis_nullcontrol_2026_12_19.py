# CLASS: AUDIT
"""
Null-control for pasted_egor_tao_pettis_audit_2026_12_19.py: one change per mutant (19 cycle words for s = 1, the 3n - 1 cycle (5, 7, 11),
32,105 starts in its basin, a record of 136, 17 left out of the starts that never drop, the A060413 record read as 134, 1,250 survivors
at L = 2 for 3n - 1, A076227(12) read as 227, the Geom(2) weights doubled, the mirror dropped, the mod-3 bias reversed, the k = 3 distance
read as 181410/524286, Tao's 11/63 read as 10/63); each must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_egor_tao_pettis_audit_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ("19 words for s = 1", "((1, 18), (-1, 47))", "((1, 19), (-1, 47))"),
    ("cycle (5, 7, 11)", "(5, 7, 10), (17, 25, 37", "(5, 7, 11), (17, 25, 37"),
    ("basin 32105", "(5, 7, 10): 32104", "(5, 7, 10): 32105"),
    ("record 136", "(1, 135, 35655, [])", "(1, 136, 35655, [])"),
    ("17 dropped", "(-1, 130, 54081, [5, 17])", "(-1, 130, 54081, [5])"),
    ("A060413 134", "A060413 = [1, 4, 7, 59, 81, 105, 135]", "A060413 = [1, 4, 7, 59, 81, 105, 134]"),
    ("1250 at L = 2 for 3n - 1", "-1: [2499, 1249,", "-1: [2499, 1250,"),
    ("A076227(12) 227", "64, 128, 226]", "64, 128, 227]"),
    ("Geom weights doubled", "F(2 ** (p - r), 2 ** p - 1)", "F(2 ** (p - r + 1), 2 ** p - 1)"),
    ("mirror dropped", "y == {(-i) % m: p", "y == {i % m: p"),
    ("mod-3 bias reversed", "== [0, F(1, 3), F(2, 3)]", "== [0, F(2, 3), F(1, 3)]"),
    ("k = 3 distance", "F(181409, 524286)", "F(181410, 524286)"),
    ("Tao 10/63", "F(11, 63)", "F(10, 63)"),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_egor_tao_m%d.py" % i)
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
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
