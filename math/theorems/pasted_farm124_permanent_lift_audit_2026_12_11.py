# CLASS: AUDIT
"""
Audit of the pasted "FARM 124 -- Permanent-driven mirror reconstruction" (owner's message, 2026-12-11) and its archive FARM124_permanent_lift.zip (uploaded by the
owner; replay.py, results.json and SHA256SUMS.txt kept byte for byte in records/farm124/). The pasted text lost its row-operation table and some inline symbols in
the copy; the archive's code fixes them.

THE ARCHIVE: both files match the manifest; replay.py (standard library only) run here reproduces results.json byte for byte.

RIGHT (re-checked with separate code):
  * the 72 words N = 99a + 10b + 9, a = 1..8, b = 1..9, are the 3-digit numbers a b (9 - a); mirror = reversal = 99(9 - a) + 10b + 9; N - mirror = 99(2a - 9).
  * N = b (mod 9), so b = dr(N); N = 25a + 10b + 9 (mod 37); 3 x 25 = 75 = 1 (mod 37), so a = 3(N - 10b - 9) mod 37; the 72 residues mod 333 are distinct and so
    are the 72 signatures (N mod 37, mirror mod 37). Table: 584 -> 251, 29, 8; 485 -> 152, 4, 8; 178 -> 178, 30, 7; 871 -> 205, 20, 7.
  * A = [[1,2,3],[2,5,4],[3,1,6]]: perm 133, det -13. The dropped row operations are R3 + R1 (permanent + 70) and R3 + R2 (permanent + 132); 17 x 70 - 9 x 132 = 2.
    A_j = A with row 3 plus j(17 R1 - 9 R2) = [[1,2,3],[2,5,4],[3 - j, 1 - 11j, 6 + 15j]]: det -13 for every j (row 3 changes by a combination of rows 1 and 2) and
    perm 133 + 2j (the permanent is linear in row 3) -- checked for j = -400..799. 2 is a unit mod 333, so j = 0..332 gives every residue once.
  * j(N) = 167(N - 133) mod 333 (167 = 1/2): 584 -> 59 (perm 251), 485 -> 176 (485), 178 -> 189 (511), 871 -> 36 (205); 133 -> 139 -> 145 -> 151, roots 7 -> 4 -> 1 -> 7.
  * the transformations: b -> b + 6 and b -> 2b (on digital roots) generate the 18 affine maps x -> u x + t of Z/9 (u a unit, t in {0, 3, 6}); that group is
    non-abelian with a centre of order 3, which among the five groups of order 18 is S3 x C3 only; with the mirror a -> 9 - a it is S3 x C3 x C2 (order 36).
    Orbits on the 72 words: {a, 9 - a} x {3, 6, 9} (size 6) and {a, 9 - a} x {1, 2, 4, 5, 7, 8} (size 12), four of each; 72 x 3 = 216 transitions.
ADDED (the owner's permanent work, owner_egor_permanent_determinant_mod9_2026_11_28.py, asks when per = det by 9): for A_j that happens exactly when j = 8 (mod 9);
  A itself (133 against -13: 7 against 5) is not one of them.

FALSIFICATION: any assertion failing.
"""
import hashlib
import pathlib
import subprocess
import sys
from itertools import permutations, product

ROOT = pathlib.Path(__file__).resolve().parents[2]
ARC = ROOT / "records" / "farm124"
for line in (ARC / "SHA256SUMS.txt").read_text().split("\n"):
    if line.strip():
        h, name = line.split()
        assert hashlib.sha256((ARC / name).read_bytes()).hexdigest() == h
out = subprocess.run([sys.executable, "-I", str(ARC / "replay.py")], capture_output=True, text=True, timeout=300)
assert out.returncode == 0 and out.stdout == (ARC / "results.json").read_text()


def det3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def per3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a * (e * i + f * h) + b * (d * i + f * g) + c * (d * h + e * g)


A = [[1, 2, 3], [2, 5, 4], [3, 1, 6]]
R1, R2 = A[0], A[1]
assert (per3(A), det3(A)) == (133, -13)
assert per3([R1, R2, R1]) == 70 and per3([R1, R2, R2]) == 132 and 17 * 70 - 9 * 132 == 2
assert [17 * x - 9 * y for x, y in zip(R1, R2)] == [-1, -11, 15]
Aj = lambda j: [R1, R2, [3 - j, 1 - 11 * j, 6 + 15 * j]]
assert all(per3(Aj(j)) == 133 + 2 * j and det3(Aj(j)) == -13 for j in range(-400, 800))
assert len({per3(Aj(j)) % 333 for j in range(333)}) == 333 and 2 * 167 % 333 == 1

word = lambda a, b: 99 * a + 10 * b + 9
dr = lambda x: (x - 1) % 9 + 1
W = [(a, b) for a in range(1, 9) for b in range(1, 10)]
assert all(word(a, b) == int(f"{a}{b}{9 - a}") and int(str(word(a, b))[::-1]) == word(9 - a, b) for a, b in W)
assert all(word(a, b) - word(9 - a, b) == 99 * (2 * a - 9) for a, b in W)
assert all(dr(word(a, b)) == b and word(a, b) % 37 == (25 * a + 10 * b + 9) % 37 and 3 * (word(a, b) - 10 * b - 9) % 37 == a for a, b in W)
assert 3 * 25 % 37 == 1 and len({word(a, b) % 333 for a, b in W}) == 72 and len({(word(a, b) % 37, word(9 - a, b) % 37) for a, b in W}) == 72
assert [(w % 333, w % 37, dr(w)) for w in (584, 485, 178, 871)] == [(251, 29, 8), (152, 4, 8), (178, 30, 7), (205, 20, 7)]
jN = lambda N: 167 * (N - 133) % 333
assert [(jN(w), per3(Aj(jN(w)))) for w in (584, 485, 178, 871)] == [(59, 251), (176, 485), (189, 511), (36, 205)]
assert all(per3(Aj(jN(word(a, b)))) % 333 == word(a, b) % 333 for a, b in W)
assert [133 + 6 * k for k in range(4)] == [133, 139, 145, 151] and [dr(133 + 6 * k) for k in range(4)] == [7, 4, 1, 7]

# the group
gens = [lambda x: (x + 6) % 9, lambda x: (2 * x) % 9]
G = {tuple(range(9))}
frontier = list(G)
while frontier:
    nxt = []
    for g in frontier:
        for s in gens:
            h = tuple(s(g[x]) for x in range(9))
            if h not in G:
                G.add(h)
                nxt.append(h)
    frontier = nxt
assert len(G) == 18 and G == {tuple((u * x + t) % 9 for x in range(9)) for u in (1, 2, 4, 5, 7, 8) for t in (0, 3, 6)}
comp = lambda g, h: tuple(g[h[x]] for x in range(9))
centre = [g for g in G if all(comp(g, h) == comp(h, g) for h in G)]
assert len(centre) == 3 and any(comp(g, h) != comp(h, g) for g in G for h in G)        # non-abelian, centre C3: S3 x C3 among the groups of order 18
orbit_sets = set()
for a, b in W:
    orb = frozenset((aa, (g[b % 9] or 9)) for g in G for aa in (a, 9 - a))
    orbit_sets.add(orb)
sizes = sorted(len(o) for o in orbit_sets)
assert sizes == [6, 6, 6, 6, 12, 12, 12, 12] and sum(sizes) == 72 and 72 * 3 == 216

# per = det (mod 9) for A_j
assert [j for j in range(27) if (per3(Aj(j)) - det3(Aj(j))) % 9 == 0] == [8, 17, 26] and (133 % 9, -13 % 9) == (7, 5)
print("FARM 124: archive verified and replayed byte for byte; every statement right; S3 x C3 (x C2) and the 8 orbits confirmed; per = det mod 9 iff j = 8 mod 9")
print("all assertions passed")
