# CLASS: AUDIT
"""
Null-control for pasted_egor_boundary_core_audit_report_audit_2026_12_16.py: one change per mutant (303 for 304, 37 for 38 as
Y/33, a cut row 213 -> 231, the total 2532 -> 2523, a position weight 4B + 4 -> 4B + 3, (B - 1)(B^2 - 4) -> (B - 1)(B^2 - 3),
ord_7(3) = 6 -> 3^3 = 1 mod 7, the resonance 2L = a mod 6 -> 2L = a mod 3, 4,840 -> 4,850, 32,661 -> 32,616, the (1,1) split count, the
patched D doubled only on E, T428's B on one word, 14 certified words -> 15, 7 | B on none); each must fail with an
AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_egor_boundary_core_audit_report_audit_2026_12_16.py"
RUN = SRC.read_text()
MUTANTS = [
    ("303", "assert X == 11 * (303 - 111) == 11 * 192", "assert X == 11 * (304 - 111) == 11 * 192"),
    ("Y/33", "== (64, 37, 101, 27)", "== (64, 38, 101, 27)"),
    ("cut row", "assert rx == [2112, 213, 33,", "assert rx == [2112, 231, 33,"),
    ("2532", "== (2532, 1668, 864, 4200)", "== (2523, 1668, 864, 4200)"),
    ("weight", "2 * B ** 2 + 2 * B + 4, 4 * B + 4, 8], (B, W)", "2 * B ** 2 + 2 * B + 4, 4 * B + 3, 8], (B, W)"),
    ("B^2 - 3", "== (B - 1) * (B ** 2 - 4)\n", "== (B - 1) * (B ** 2 - 3)\n"),
    ("ord 3", "assert 3 ** 2 % 7 == 2 and pow(3, 6, 7) == 1", "assert 3 ** 2 % 7 == 2 and pow(3, 3, 7) == 1"),
    ("mod 3 resonance", "    for a in range(0, 600, 7):\n        assert (pow(2, L, 7) == pow(3, a, 7)) == ((2 * L - a) % 6 == 0)",
     "    for a in range(0, 600, 7):\n        assert (pow(2, L, 7) == pow(3, a, 7)) == ((2 * L - a) % 3 == 0)"),
    ("4850", "for s in range(len(first_zero))) == 4840", "for s in range(len(first_zero))) == 4850"),
    ("32616", "assert sum(x * x for x in c19) == 32661", "assert sum(x * x for x in c19) == 32616"),
    ("(1,1) split", "(1, 1): 69195, (2, 0): 23465}\n", "(1, 1): 69159, (2, 0): 23465}\n"),
    ("D on E only", "            B = 3 * B + D\n        D *= 2\n    return A, B, D",
     "            B = 3 * B + D\n        else:\n            D *= 2\n    return A, B, D\n\n\ndef _unused():\n    D = 1\n    D *= 2\n    return D"),
    ("T428 B", "assert (A, B) == t428.coeffs([s == \"O\" for s in w], 3)", "assert (A, B + (w == 'OOEEEEE')) == t428.coeffs([s == \"O\" for s in w], 3)"),
    ("15 certified", "assert len(certified) == 14 and len(sevens) == 7", "assert len(certified) == 15 and len(sevens) == 7"),
    ("119 | B", "assert not any(build_affine(w)[1] % 119 == 0 for w in a2)", "assert not any(build_affine(w)[1] % 7 == 0 for w in a2)"),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_egor_boundary_core_m%d.py" % i)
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
