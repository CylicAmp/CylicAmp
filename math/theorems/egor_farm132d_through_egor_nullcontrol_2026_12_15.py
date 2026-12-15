# CLASS: AUDIT
"""
Null-control for egor_farm132d_through_egor_2026_12_15.py: one change per mutant (one more inherited row, det = 3, 1,537 edges, every edge
read as sigma_1, 63 states for singleton 2, the formula with a = 1 mod 4, C_0 = sigma_2 sigma_1, 15 states per lk residue, writhe 12 read as
0 mod 8, a commutator subgroup of 48, writhe mod 4 = 1 on the commutators, 225 separating moduli, the rule 4 | N, the bound F_(L+2), one
kernel word not trivial, W with lk 1); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_farm132d_through_egor_2026_12_15.py"
RUN = SRC.read_text()
MUTANTS = [
    ("one more inherited row", "assert checked == (18, 4, 45921)", "assert checked == (18, 4, 45922)"),
    ("det = 3", "% 8 + 8) % 8 != 1", "% 8 + 8) % 8 != 3"),
    ("1,537 edges", "SELECT count(*) FROM farm132d_edges\")[0][0] == 1536", "SELECT count(*) FROM farm132d_edges\")[0][0] == 1537"),
    ("every edge sigma_1", "assert mul(((a, b), (c, d)), GEN[g][1], 8) ==", "assert mul(((a, b), (c, d)), A, 8) =="),
    ("63 for singleton 2", "[(0, 64), (1, 64), (2, 64)]", "[(0, 64), (1, 64), (2, 63)]"),
    ("formula a = 1 mod 4", "a % 4 = 3)) % 4\")[0][0] == 128", "a % 4 = 1)) % 4\")[0][0] == 128"),
    ("C_0 = sigma_2 sigma_1", "C = {0: mul(A, B), 1: B}", "C = {0: mul(B, A), 1: B}"),
    ("15 per residue", "assert LKD == [(f, l, 16) for", "assert LKD == [(f, l, 15) for"),
    ("writhe 12 = 0 mod 8", "Z2[3] == 12 and 12 % 8 != 0", "Z2[3] == 12 and 12 % 8 == 0"),
    ("commutators 48", "assert len(G) == 96 and", "assert len(G) == 48 and"),
    ("writhe 1 on commutators", "WR[(M[0][0], M[0][1], M[1][0], M[1][1])] == 0 for M in G", "WR[(M[0][0], M[0][1], M[1][0], M[1][1])] == 1 for M in G"),
    ("225 separating", "WHERE separates = 1\")[0][0] == 224", "WHERE separates = 1\")[0][0] == 225"),
    ("rule 4 | N", "WHERE separates = (n % 8 != 0)", "WHERE separates = (n % 4 != 0)"),
    ("bound F_(L+2)", "ORDER BY l\")] == [fib(L + 1) for L in range(13)]", "ORDER BY l\")] == [fib(L + 2) for L in range(13)]"),
    ("a kernel word not trivial", "(2688, 2688, 2688)", "(2688, 2688, 2687)"),
    ("W lk 1", "lk4 == 3 == (v2 // 2) % 4", "lk4 == 1 == (v2 // 2) % 4"),
]


def one(i):
    label, old, new = MUTANTS[i]
    assert RUN.count(old) == 1, label
    f = SRC.parent / ("_nc_egor132d_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=280)
    finally:
        f.unlink()
    return label if (r.returncode == 0 or "AssertionError" not in r.stderr) else None


with ThreadPoolExecutor(max_workers=4) as ex:                                           # four mutants at a time (CI allows 300 s per file)
    survived = [s for s in ex.map(one, range(len(MUTANTS))) if s]
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=280)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
