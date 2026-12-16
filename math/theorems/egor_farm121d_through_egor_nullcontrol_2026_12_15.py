# CLASS: AUDIT
"""
Null-control for egor_farm121d_through_egor_2026_12_15.py: one change per mutant (one more inherited row, Q = 2I + J, M_1^-1 taken as S_1 S_1,
the trace law with -1, t stored as t + 1, the last d off by one, a = 0 or b = 0 rows with trace 2, the a -> -a symmetry shifted by one, d = 3 present,
the d-grid to a = 9, d from 8Q^2 + 1, rank 57, the Pell family with 930, 325 log pairs, log u at t = 28, R with a 3 in the corner, and the
order law without the p^-1); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_farm121d_through_egor_2026_12_15.py"
RUN = SRC.read_text()
MUTANTS = [
    ("one more inherited row", "assert checked == (18, 4, 45921)", "assert checked == (18, 4, 45922)"),
    ("Q = 2I + J", "2 * int(i == j) - 1 for j", "2 * int(i == j) + 1 for j"),
    ("M_1^-1 = S_1 S_1", 'gM1i, gM2i = mm(tr_(G["S1"]), G["S1"])', 'gM1i, gM2i = mm(G["S1"], G["S1"])'),
    ("trace law with -1", "(32 * qa * qa * qb * qb - 2) ** 2, (a, b)", "(32 * qa * qa * qb * qb - 1) ** 2, (a, b)"),
    ("t stored as t + 1", "WRD.append((a, b, str(t), d,", "WRD.append((a, b, str(t + 1), d,"),
    ("last d + 1", "5922408959998]", "5922408959999]"),
    ("zero rows trace 2", "AND tr = '4'", "AND tr = '2'"),
    ("a -> -a + 1", "y.a = -x.a AND y.b = x.b", "y.a = -x.a + 1 AND y.b = x.b"),
    ("d = 3 present", "sum(d = 3) FROM farm121d_words\")[0] == (21, 0, 0)", "sum(d = 3) FROM farm121d_words\")[0] == (21, 0, 1)"),
    ("d-grid to a = 9", "for a in range(1, 11):", "for a in range(1, 10):"),
    ("d from 8Q^2 + 1", "str(2 * sqfree(8 * Qp * Qp - 1)[0])", "str(2 * sqfree(8 * Qp * Qp + 1)[0])"),
    ("rank 57", "assert RANK == 56", "assert RANK == 57"),
    ("Pell with 930", "for y in (1, 31, 929)]", "for y in (1, 31, 930)]"),
    ("325 log pairs", "ON x.k < y.k", "ON x.k <= y.k"),
    ("log u at t = 28", "math.acosh(7)))", "math.acosh(14)))"),
    ("R corner 3", "R = ((13, 6), (2, 1))", "R = ((13, 6), (2, 3))"),
    ("order law p^k", "oR == 18 * p ** (k - 1)", "oR == 18 * p ** k"),
]
def one(i):
    label, old, new = MUTANTS[i]
    f = SRC.parent / ("_nc_egor121d_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=280)
    finally:
        f.unlink()
    return label if (r.returncode == 0 or "AssertionError" not in r.stderr) else None


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:                                           # four mutants at a time (CI allows 300 s per file;
    survived = [x for x in ex.map(one, range(len(MUTANTS))) if x]                       # run one at a time this timed out in Tests #854)
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=280)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
