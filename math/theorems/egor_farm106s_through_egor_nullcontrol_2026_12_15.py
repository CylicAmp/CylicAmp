# CLASS: AUDIT
"""
Null-control for egor_farm106s_through_egor_2026_12_15.py: one change per mutant (FARM 106-S's printed C(6561) one unit in the last digit,
G_81/81^2 one unit off, one more inherited row, the null sequence's lower middle block set to +1, cosines in place of sines, S(6561) = -23,
a(24) = 1, 6,561 scales, and S_g(6561) = 0); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_farm106s_through_egor_2026_12_15.py"
RUN = SRC.read_text()
MUTANTS = [
    ("printed C(6561)", "4: (-6.650924, 0.00674208)}", "4: (-6.650923, 0.00674208)}"),
    ("G_81 off", "81: 0.935064", "81: 0.935065"),
    ("one more inherited row", "assert checked3 == (21, 7, 52548)", "assert checked3 == (21, 7, 52549)"),
    ("null block +1", "g[(Mx + 1) // 2:Mx - lo_ + 1] = -1", "g[(Mx + 1) // 2:Mx - lo_ + 1] = 1"),
    ("cos for sin", "lo, hi = ival(av[:n_], SL, SH, idx)", "lo, hi = ival(av[:n_], CL, CH, idx)"),
    ("S(6561) = -23", "assert s_ == [-1, -5, -7, -24][r - 1]", "assert s_ == [-1, -5, -7, -23][r - 1]"),
    ("a(24) = 1", "av[23] == -1", "av[23] == 1"),
    ("6,561 scales", "== (6560, 6560)", "== (6561, 6561)"),
    ("S_g(6561) = 0", 'WHERE n = 6561")[0][0] == 1', 'WHERE n = 6561")[0][0] == 0'),
]
def one(i):
    label, old, new = MUTANTS[i]
    f = SRC.parent / ("_nc_egor106s_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=280)
    finally:
        f.unlink()
    return label if (r.returncode == 0 or "AssertionError" not in r.stderr) else None


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:                                           # four mutants at a time (CI allows 300 s per file;
    survived = [x for x in ex.map(one, range(len(MUTANTS))) if x]                       # one at a time this took 252 s / 178 s in Tests #854)
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=280)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
