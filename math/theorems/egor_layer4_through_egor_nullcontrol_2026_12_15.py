# CLASS: AUDIT
"""
Null-control for egor_layer4_through_egor_2026_12_15.py: one change per mutant (the census at L = 12 one more, the longest stopping time at 704,
one more inherited row, B = 349 on the E-start control, odd run nu_2(n) for nu_2(n + 1), 10 O self-loops, the B recurrence with 2^(j+1), the stored
cutoff one more, the census window sigma >= L, and the self-loop looked for on an E edge); each copy must fail with an AssertionError; the unchanged
file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_layer4_through_egor_2026_12_15.py"
RUN = SRC.read_text()
MUTANTS = [
    ("census 228", "{4: 4, 8: 20, 12: 227}, CENSUS", "{4: 4, 8: 20, 12: 228}, CENSUS"),
    ("sigma max at 704", "== (81, 703)", "== (81, 704)"),
    ("one more inherited row", "assert checked == (18, 4, 45921)", "assert checked == (18, 4, 45922)"),
    ("B = 349", 'ctl[(8, "E")] == (4, "350", "2", 1)', 'ctl[(8, "E")] == (4, "349", "2", 1)'),
    ("odd run nu_2(n)", "assert orun == nu2(n + 1)", "assert orun == nu2(n)"),
    ("10 self-loops", 'WHERE o_selfloop = 1")[0][0] == 11', 'WHERE o_selfloop = 1")[0][0] == 10'),
    ("B with 2^(j+1)", "        B = 3 ** s * B + s * 2 ** j\n        a += s\n        j += 1",
     "        B = 3 ** s * B + s * 2 ** (j + 1)\n        a += s\n        j += 1"),
    ("cutoff + 1", "str(B // (2 ** j - 3 ** a))", "str(B // (2 ** j - 3 ** a) + 1)"),
    ("census sigma >= L", "(sigma IS NULL OR sigma > ?)", "(sigma IS NULL OR sigma >= ?)"),
    ("E self-loop", "(2 ** k - 1, 2 ** k - 1, 1) in edges", "(2 ** k - 1, 2 ** k - 1, 0) in edges"),
]
def one(i):
    label, old, new = MUTANTS[i]
    f = SRC.parent / ("_nc_egorl4_m%d.py" % i)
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
