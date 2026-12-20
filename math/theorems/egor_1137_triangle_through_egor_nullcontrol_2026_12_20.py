# CLASS: AUDIT
"""
Null-control for egor_1137_triangle_through_egor_2026_12_20.py: one change per mutant (shift from row 16, shell without the bottom
edge, stream digit 9 for 7 in the SQL check, mean-3 shells 1 and 6 only, shell 7 sum 44, 20-row shell 2 sum 145, 15-row core in rows
10 - 12, row-23 residue 212142213, dr period 12, R_6 with five blocks, 29-row diamond minus 14, row-24 shifted prime 467, block sum
13, shifted row 22 1 mod 37); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_1137_triangle_through_egor_2026_12_20.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ('shift from row 16', '(1 if tri == "shifted" and r >= 15 else 0)', '(1 if tri == "shifted" and r >= 16 else 0)'),
    ('shell without the bottom edge', 'return 1 + min((r - 1) // 2, N - r, c - 1, r - c)', 'return 1 + min((r - 1) // 2, c - 1, r - c)'),
    ('stream digit 9 for 7', 'WHEN 2 THEN 3 ELSE 7 END', 'WHEN 2 THEN 3 ELSE 9 END'),
    ('mean-3 shells 1 and 6 only', 'assert MEAN3 == [1, 6, 8]', 'assert MEAN3 == [1, 6]'),
    ('shell 7 sum 44', '(7, 15, 43)', '(7, 15, 44)'),
    ('20-row shell 2 sum 145', '(2, 48, 144)', '(2, 48, 145)'),
    ('15-row core in rows 10 - 12', '[9, 10, 11])', '[10, 11, 12])'),
    ('row-23 residue 212142213', '[(212142212,)]', '[(212142213,)]'),
    ('dr period 12', 'DRS[r] == DRS[r + 24] for r in range(1, 73)', 'DRS[r] == DRS[r + 12] for r in range(1, 73)'),
    ('R_6 with five blocks', 'R6 = sum(10 ** (4 * j) for j in range(6))', 'R6 = sum(10 ** (4 * j) for j in range(5))'),
    ('29-row diamond minus 14', '2 * 120 - 15, 2 * D15', '2 * 120 - 14, 2 * D15'),
    ('row-24 shifted prime 467', 'str(457 * F * 9901 * 99990001)', 'str(467 * F * 9901 * 99990001)'),
    ('block sum 13', 'assert s == 12 * full +', 'assert s == 13 * full +'),
    ('shifted row 22 1 mod 37', '(15, 1), (21, 35), (22, 0), (23, 11)]', '(15, 1), (21, 35), (22, 1), (23, 11)]'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_tri1137egor_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new), encoding="utf-8")
        r = subprocess.run([sys.executable, "-B", str(f)], capture_output=True, text=True, timeout=600)
    finally:
        f.unlink()
    return label, r.returncode != 0 and "AssertionError" in r.stderr


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
r = subprocess.run([sys.executable, "-B", str(SRC)], capture_output=True, text=True, timeout=600)
assert r.returncode == 0 and "EGOR_1137_TRIANGLE released" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
