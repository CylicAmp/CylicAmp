# CLASS: AUDIT
"""
Null-control for pasted_farm135d_pure_braid_lattice_audit_2026_12_16.py: one change per mutant (saturation at t >= 3, h = 1, the mod 3
condition only for 9 | N, the derived-subgroup row with 16 for 32, the Smith form (2, 4, 8) at t = 4, Delta e = 8 for c = 3, the 2-adic
commutator one level short, the filtration started at j = 3, the 3-adic X wrong, Z = (sigma_1 sigma_2)^2, the pairs l13 and l23 swapped,
the image of P_3 a third of SL_2 instead of a sixth, |SL_2(Z/2^t)| halved, [sl2, sl2] = sl2, trace 0 mod 8, e mod 8 splitting four ways,
no mod 3 factor in the index, e = l12 + l13 + l23, [A12, A23] = I mod 8, G_3' = {I, 3I}, U(1/2) for U(1/3), writhe mod 4 for writhe mod 3);
each copy must fail with an AssertionError; the unchanged file passes. Four mutants at a time (CI allows 300 s per file).
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_farm135d_pure_braid_lattice_audit_2026_12_16.py"
RUN = SRC.read_text()
MUTANTS = [
    ("saturation at t >= 3", "m = 2 ** min(t - 1, 3)", "m = 2 ** min(t - 1, 2)"),
    ("h = 1", "    h = gcd(2, m)\n", "    h = gcd(1, m)\n"),
    ("mod 3 only for 9 | N", "three = N % 3 == 0", "three = N % 9 == 0"),
    ("derived row 16 for 32", "assert DER == [1, 1, 2, 4, 32, 256, 2048]", "assert DER == [1, 1, 2, 4, 16, 256, 2048]"),
    ("Smith (2, 4, 8) at t = 4", "(2, 4, 4), (2, 8, 8)", "(2, 4, 4), (2, 4, 8)"),
    ("Delta e = 8 for c = 3", "== [0, 12, 8, 4]", "== [0, 12, 8, 8]"),
    ("2-adic commutator one level short", "U(2 ** (j - 3), q)", "U(2 ** (j - 2), q)"),
    ("filtration from j = 3", "for j in range(4, t):", "for j in range(3, t):"),
    ("3-adic X wrong", "== (1, 2, 0, 2)", "== (1, 1, 0, 2)"),
    ("Z = (sigma_1 sigma_2)^2", "[(0, 1), (1, 1)] * 3", "[(0, 1), (1, 1)] * 2"),
    ("l13 and l23 swapped", "PAIR = {(0, 1): 0, (0, 2): 1, (1, 2): 2}", "PAIR = {(0, 1): 0, (0, 2): 2, (1, 2): 1}"),
    ("image a third", "return r if N % 2 else r // 6", "return r if N % 2 else r // 3"),
    ("|SL_2(Z/2^t)| halved", "== 3 * 2 ** (3 * t - 2)", "== 3 * 2 ** (3 * t - 3)"),
    ("[sl2, sl2] = sl2", "assert abs(coords.det()) == 4", "assert abs(coords.det()) == 1"),
    ("trace 0 mod 8", "% 8 == 2 for g in G", "% 8 == 0 for g in G"),
    ("e mod 8 four ways", "assert len(by8) == 2", "assert len(by8) == 4"),
    ("no mod 3 factor", "(3 if three else 1)", "(1 if three else 1)"),
    ("e = sum l", "assert e == 2 * sum(lv)", "assert e == sum(lv)"),
    ("[A12, A23] = I mod 8", "cAB8 == (5, 0, 0, 5)", "cAB8 == (1, 0, 0, 1)"),
    ("G_3' = {I, 3I}", "sub == {(1, 0, 0, 1), (5, 0, 0, 5)}", "sub == {(1, 0, 0, 1), (3, 0, 0, 3)}"),
    ("U(1/2) for U(1/3)", "U(i3, q)", "U(i2, q)"),
    ("writhe mod 4", "(B3pot[g] + w - B3pot[h]) % 3 == 0", "(B3pot[g] + w - B3pot[h]) % 4 == 0"),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_farm135d_m%d.py" % i)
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
