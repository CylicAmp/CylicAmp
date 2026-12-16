# CLASS: AUDIT
"""
Null-control for egor_farm110_seed_through_egor_2026_12_15.py: one change per mutant (one more inherited row, A076227(24) = 286,582, ghosts cut
at r >= U, lifting by 2^L, growth tested against 2^(6N + 6), repetition rigidity with one more power of D, m(L) allowing n = 1, the record scan
from 3, the fixed point with the wrong sign, 138 purely periodic branches, the growth count without (a + 1), and m = 1126015 only to L = 222);
each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_farm110_seed_through_egor_2026_12_15.py"
RUN = SRC.read_text()
MUTANTS = [
    ("one more inherited row", "assert checked == (25, 11, 358618)", "assert checked == (25, 11, 358619)"),
    ("A076227(24) = 286,582", "168807, 286581]", "168807, 286582]"),
    ("ghost at r >= U", "if U2 is not None and r > U2:", "if U2 is not None and r >= U2:"),
    ("lift by 2^L", "r - r_par not in (0, 2 ** (L - 1))", "r - r_par not in (0, 2 ** L)"),
    ("growth vs 2^(6N+6)", "gfail += 3 ** (6 * a2) * (a2 + 1) < 2 ** (6 * L)", "gfail += 3 ** (6 * a2) * (a2 + 1) < 2 ** (6 * L + 6)"),
    ("rigidity D^(k+1)", "val % D ** k != 0", "val % D ** (k + 1) != 0"),
    ("m allows 1", "low = r if r >= 2 else r + D2", "low = r"),
    ("records from 3", "for n in range(2, 2 * 10 ** 6 + 1):", "for n in range(3, 2 * 10 ** 6 + 1):"),
    ("x* positive", "xs = Fraction(-Bw, Aw - Dw)", "xs = Fraction(Bw, Aw - Dw)"),
    ("138 periodic", "(NPER, NPURE) == (504, 137)", "(NPER, NPURE) == (504, 138)"),
    ("growth without (a + 1)", "if 3 ** (6 * (a + s)) * (a + s + 1) >= 2 ** (6 * L)]", "if 3 ** (6 * (a + s)) >= 2 ** (6 * L)]"),
    ("m to 222", "(1126015, 183, 223)]", "(1126015, 183, 222)]"),
]
def one(i):
    label, old, new = MUTANTS[i]
    f = SRC.parent / ("_nc_egor110_m%d.py" % i)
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
