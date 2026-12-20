# CLASS: AUDIT
"""
Null-control for pasted_1137_triangle_rows_16_24_audit_2026_12_20.py: one change per mutant (shift at row 16, stream 1371, pure row 18
dr 6, shifted row 22 1 -> 2 mod 137, R_6 with 9091, pure sum ending 523, dr period 12, perimeter 3N - 2, shell 2 sum 145, shifted
interior 696, core 1/17/711, brick d = 4, row-15 sum 48, frame residue 667 mod 999, row-23 residue 212142213); each copy must fail with
an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_1137_triangle_rows_16_24_audit_2026_12_20.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ('shift at row 16', 'triangle(24, shift_at=15)', 'triangle(24, shift_at=16)'),
    ('stream 1371', 'SEED = "1137"', 'SEED = "1371"'),
    ('pure row 18 dr 6', '18: (7, {73: 13', '18: (6, {73: 13'),
    ('shifted row 22 2 mod 137', '{37: 0, 137: 1}', '{37: 0, 137: 2}'),
    ('R_6 with 9091', 'assert R6 == 3 * 7 * 13 * 37 * 73 * 137 * 9901 * 99990001', 'assert R6 == 3 * 7 * 13 * 37 * 73 * 137 * 9091 * 99990001'),
    ('pure sum ending 523', 'SP == 134951968016186346828522', 'SP == 134951968016186346828523'),
    ('dr period 12', 'assert period == 24', 'assert period == 12'),
    ('perimeter 3N - 2', 'PER[k][0] == 3 * len(TRI[k]) - 3', 'PER[k][0] == 3 * len(TRI[k]) - 2'),
    ('shell 2 sum 145', '(48, 144)', '(48, 145)'),
    ('shifted interior 696', '"24s": (231, 697)}', '"24s": (231, 696)}'),
    ('core 1/17/711', '"24": ["1", "71", "711"]', '"24": ["1", "17", "711"]'),
    ('brick d = 4', 'S(10, 3) == 693', 'S(10, 4) == 693'),
    ('row-15 sum 48', 'assert row15 == 47', 'assert row15 == 48'),
    ('frame residue 667', '% 999 == 666', '% 999 == 667'),
    ('row-23 residue 212142213', '== 212142212', '== 212142213'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_tri1137_m%d.py" % i)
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
assert r.returncode == 0 and "1137 triangle rows 15 .. 24" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
