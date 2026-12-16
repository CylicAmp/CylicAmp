# CLASS: AUDIT
"""
Null-control for egor_farm109_through_egor_2026_12_15.py: one change per mutant (one more inherited row, a seventh fixed case, k_bound without the
division by L, the repetition loop stopping one short, r_L without the minus sign, the census at L = 14 one more, A076227(16) = 2115, lifting by
2^(L+1), the factor with the seventh power, the integer bound without (a + 1), 567,645 prefix checks, the longest prefix at 6170, and 9,996 equal
prefixes); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_farm109_through_egor_2026_12_15.py"
RUN = SRC.read_text()
MUTANTS = [
    ("one more inherited row", "assert checked == (21, 7, 52525)", "assert checked == (21, 7, 52526)"),
    ("seven fixed", 'farm109_repetition WHERE fixed = 0")[0][0] == 65018', 'farm109_repetition WHERE fixed = 0")[0][0] == 65017'),
    ("k_bound without / L", "None if val == 0 else nu2(val) // L, k))", "None if val == 0 else nu2(val), k))"),
    ("loop one short", "while k < 64 and follows(z, w):", "while k < 64 and follows(z, w) and follows(T(z), w):"),
    ("r_L = +B/A", "r = (-B2 * pow(A2, -1, D2)) % D2 or D2", "r = (B2 * pow(A2, -1, D2)) % D2 or D2"),
    ("census 15,650", "14: (16384, 15649, 734)", "14: (16384, 15650, 734)"),
    ("A076227(16) = 2115", "1295, 2114]", "1295, 2115]"),
    ("lift by 2^(L+1)", "assert R[word + c] - r in (0, 2 ** L)", "assert R[word + c] - r in (0, 2 ** (L + 1))"),
    ("seventh power", "(6 * j + 4) ** 6 * j <= (6 * j + 3) ** 6 * (j + 1)", "(6 * j + 4) ** 7 * j <= (6 * j + 3) ** 7 * (j + 1)"),
    ("no (a + 1)", "x0 ** 6 * 3 ** (6 * a) * (a + 1)", "x0 ** 6 * 3 ** (6 * a)"),
    ("567,645 checks", "assert checks == 567644", "assert checks == 567645"),
    ("longest at 6170", "== (165, 6171)", "== (165, 6170)"),
    ("9,996 equal", "assert EQUAL == 9995", "assert EQUAL == 9996"),
]
def one(i):
    label, old, new = MUTANTS[i]
    f = SRC.parent / ("_nc_egor109_m%d.py" % i)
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
