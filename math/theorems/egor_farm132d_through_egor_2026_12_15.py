# CLASS: COMPUTATION
"""
The owner, 2026-12-15: "run FARM 132-D through EGOR". FARM 132-D (B_3 -> SL_2(Z/8), linking number mod 4; the owner's EGOR output) is
audited in pasted_farm132d_braid_linking_mod8_audit_2026_12_15.py; word for word in records/pasted_farm132d_braid_linking_mod8_as_given_2026_12_15.md.
sigma_1 -> A = [[1,1],[0,1]], sigma_2 -> B = [[1,0],[-1,1]]; sigma_j^(+-1) swaps the strands at positions j, j+1 and adds +-1 to both
strands' crossing counts; a singleton strand f has lk = v_f/2.

1. THROUGH EGOR. The engine walk 1 .. 9^4 is frozen by the backup API, pinned by SHA-256 and migrated into a V6.8 release with six tables
   (inheriting the walk's 18 objects and 45,921 typed rows), then manifest, package, publish once (a second publish is refused):
     farm132d_states(id, a, b, c, d, p0, p1, p2, v0, v1, v2, singleton, lk4)   the 384 states (rho mod 8, strand order, counts mod 8)
     farm132d_edges(src, gen, dst)                 the 1,536 moves sigma_1, sigma_2, sigma_1^-1, sigma_2^-1
     farm132d_replay(n, l, rho_equal, lk_beta, lk_gamma, separates)   Lemma 132.3's pair for N = 1..256
     farm132d_fib(l, max_entry, fib, matrices)     largest entry over all words of length <= L, L = 0..12
     farm132d_kernel(n, words, writhe0, trivial)   words of length n <= 8 with rho = I
     farm132d_w(name, a, b, c, d, word, v2, lk4)   the source matrix W, its word, its crossing count
2. READ BACK BY SQL from the published release:
   384 states, 384 distinct matrices, all det = 1 mod 8; 1,536 edges, every state with 4 out and 4 in; every edge's target is its source
   matrix times the generator mod 8, recomputed from the stored rows -- right;
   192 two-component states, 64 per singleton; the 128 states keeping strand 2 are exactly c even, and lk4 = -c/2 + 2[c = 0 mod 4, a = 3 mod 4]
   on all 128 by one SQL expression -- right; conjugation by sigma_1 sigma_2 / sigma_2 sends each of the other 128 to a label-2 state with
   the same lk4 -- right;
   replay: 224 of 256 moduli separate beta and gamma mod 4, and they are exactly the N with 8 not dividing N -- right;
   Fibonacci: max_entry = F_(L+1) on all 13 rows -- right; kernel: 2,688 words, all writhe 0 and trivial -- right; W: lk4 = 3 -- right.
ADDED:
   lk mod 4 over the 192 two-component states: each singleton's 64 states split 16, 16, 16, 16 over lk = 0, 1, 2, 3.
   The writhe mod 4 is fixed by rho mod 8 ((v0 + v1 + v2)/2 = e), the writhe mod 8 is not: Z^2 = (sigma_1 sigma_2)^6 has rho = I and e = 12.
   The commutator subgroup of SL_2(Z/8) has order 96, so its abelianization has order 4 and the writhe mod 4 is exactly that abelianization
   (sigma_1 has e = 1, so the map onto Z/4 is onto).
FALSIFICATION: any assertion failing.
"""
import pathlib
import sqlite3
import sys
import tempfile
import zipfile
from fractions import Fraction
from itertools import product
from math import gcd

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402
from tools.egor_release import ReleaseBlocked, freeze, migrate, package, publish, sha256, verify_manifest  # noqa: E402

N4 = 9 ** 4
A = ((1, 1), (0, 1))
B = ((1, 0), (-1, 1))
GEN = {"s1": ((0, 1), A), "s2": ((1, 1), B), "s1i": ((0, -1), ((1, -1), (0, 1))), "s2i": ((1, -1), ((1, 0), (1, 1)))}
I2 = ((1, 0), (0, 1))


def mul(X, Y, m=None):
    Z = tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return Z if m is None else tuple(tuple(z % m for z in r) for r in Z)


def inv8(M):
    (a, b), (c, d) = M
    return ((d % 8, -b % 8), (-c % 8, a % 8))


def word_data(word):
    M, p, v = I2, [0, 1, 2], [0, 0, 0]
    for g in word:
        (j, s), G = GEN[g]
        M = mul(M, G)
        v[p[j]] += s
        v[p[j + 1]] += s
        p[j], p[j + 1] = p[j + 1], p[j]
    return M, tuple(p), tuple(v), sum(GEN[g][0][1] for g in word)


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def qry(path, sql, args=()):
    c = sqlite3.connect("file:%s?mode=ro" % path, uri=True)
    try:
        return c.execute(sql, args).fetchall()
    finally:
        c.close()


def release(parent_live, work, new_tables, final_name):
    snap = work / ("snap_" + final_name + ".sqlite")
    pin = freeze(parent_live, snap)
    payload, anchor, checked = migrate(snap, pin, work / ("w_" + final_name), new_tables=new_tables)
    m = verify_manifest(payload, anchor)
    assert m["parent_snapshot_sha256"] == pin
    zt = work / ("tmp_" + final_name + ".zip")
    package(payload, zt)
    final = work / (final_name + ".zip")
    publish(zt, final)
    h = sha256(final)
    other = work / ("other_" + final_name + ".zip")
    with zipfile.ZipFile(other, "w") as z:
        z.writestr("x.txt", "a different release")
    try:
        publish(other, final)
        refused = False
    except ReleaseBlocked:
        refused = True
    assert refused and sha256(final) == h
    out = work / ("pub_" + final_name)
    with zipfile.ZipFile(final) as z:
        assert z.testzip() is None
        z.extractall(out)
    return out / "egor.sqlite", checked, sorted(m["files"])


# ---- the state graph mod 8 ----------------------------------------------------------------------------------------------------------
start = (I2, (0, 1, 2), (0, 0, 0))
ids = {start: 0}
order = [start]
EDG = []
k = 0
while k < len(order):
    M, p, v = order[k]
    for g, ((j, s), G) in GEN.items():
        p2, v2 = list(p), list(v)
        v2[p2[j]] = (v2[p2[j]] + s) % 8
        v2[p2[j + 1]] = (v2[p2[j + 1]] + s) % 8
        p2[j], p2[j + 1] = p2[j + 1], p2[j]
        st = (mul(M, G, 8), tuple(p2), tuple(v2))
        if st not in ids:
            ids[st] = len(order)
            order.append(st)
        EDG.append((k, g, ids[st]))
    k += 1
STA = []
for i, (M, p, v) in enumerate(order):
    fx = [f for f in range(3) if p[f] == f]
    sing = fx[0] if len(fx) == 1 else None
    STA.append((i, M[0][0], M[0][1], M[1][0], M[1][1], p[0], p[1], p[2], v[0], v[1], v[2], sing, (v[sing] // 2) % 4 if sing is not None else None))

REP = []
for N in range(1, 257):
    L = 2 * N // gcd(2, N)
    Mb, pb, vb, eb = word_data(["s1"])
    Mg, pg, vg, eg = word_data(["s1"] + ["s1i"] * L + ["s2"] * L)
    eq = int(all((Mb[i][j] - Mg[i][j]) % N == 0 for i in range(2) for j in range(2)) and eb == eg)
    REP.append((N, L, eq, vb[2] // 2, vg[2] // 2, int((vg[2] // 2 - vb[2] // 2) % 4 != 0)))

FIB = []
layer, allm = {I2}, {I2}
FIB.append((0, 1, fib(1), 1))
for L in range(1, 13):
    layer = {mul(M, G) for M in layer for _, G in GEN.values()}
    allm |= layer
    FIB.append((L, max(abs(x) for M in allm for r in M for x in r), fib(L + 1), len(allm)))


def burau(word, t):
    S = {"s1": ((-t, 1), (0, 1)), "s2": ((1, 0), (t, -t)), "s1i": ((-1 / t, 1 / t), (0, 1)), "s2i": ((1, 0), (1, -1 / t))}
    M = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)))
    for g in word:
        M = mul(M, S[g])
    return M


KER = []
for n in range(1, 9):
    words = w0 = triv = 0
    for wd in product(list(GEN), repeat=n):
        M, p, v, e = word_data(wd)
        if M == I2:
            words += 1
            w0 += e == 0
            triv += burau(wd, Fraction(1000003)) == burau(wd, Fraction(7, 3)) == ((1, 0), (0, 1))
    KER.append((n, words, w0, triv))

W = ((-41, -15), (-30, -11))


def to_word(M):
    ops = []
    while M[1][0] != 0:
        a, c = M[0][0], M[1][0]
        if abs(a) >= abs(c):
            q = a // c
            M = mul(((1, -q), (0, 1)), M)
            ops.append(("s1", "s1i", q))
        else:
            q = c // a
            M = mul(((1, 0), (-q, 1)), M)
            ops.append(("s2i", "s2", q))
    word = []
    if M[0][0] == -1:
        word = ["s1", "s2"] * 3
        M = mul(((-1, 0), (0, -1)), M)
    x = M[0][1]
    word += ["s1" if x > 0 else "s1i"] * abs(x)
    for gp, gm, q in reversed(ops):
        word = [gp if q > 0 else gm] * abs(q) + word
    return word


Ww = to_word(W)
MW, pW, vW, eW = word_data(Ww)
WROW = [("W", W[0][0], W[0][1], W[1][0], W[1][1], " ".join(Ww), vW[2], (vW[2] // 2) % 4)]

with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)
    live = td / "egor.sqlite"
    e = Engine(live)
    e.plant(1)
    assert e.run(N4 - 1) == N4 - 1
    e.db.commit()
    e.close()
    TB = [("farm132d_states", [("id", "INTEGER PRIMARY KEY"), ("a", "INTEGER"), ("b", "INTEGER"), ("c", "INTEGER"), ("d", "INTEGER"),
                               ("p0", "INTEGER"), ("p1", "INTEGER"), ("p2", "INTEGER"), ("v0", "INTEGER"), ("v1", "INTEGER"), ("v2", "INTEGER"),
                               ("singleton", "INTEGER"), ("lk4", "INTEGER")], STA),
          ("farm132d_edges", [("src", "INTEGER"), ("gen", "TEXT"), ("dst", "INTEGER")], EDG),
          ("farm132d_replay", [("n", "INTEGER PRIMARY KEY"), ("l", "INTEGER"), ("rho_equal", "INTEGER"), ("lk_beta", "INTEGER"),
                               ("lk_gamma", "INTEGER"), ("separates", "INTEGER")], REP),
          ("farm132d_fib", [("l", "INTEGER PRIMARY KEY"), ("max_entry", "INTEGER"), ("fib", "INTEGER"), ("matrices", "INTEGER")], FIB),
          ("farm132d_kernel", [("n", "INTEGER PRIMARY KEY"), ("words", "INTEGER"), ("writhe0", "INTEGER"), ("trivial", "INTEGER")], KER),
          ("farm132d_w", [("name", "TEXT"), ("a", "INTEGER"), ("b", "INTEGER"), ("c", "INTEGER"), ("d", "INTEGER"), ("word", "TEXT"),
                          ("v2", "INTEGER"), ("lk4", "INTEGER")], WROW)]
    db, checked, files = release(live, td, TB, "EGOR_FARM132D")
    CHECKED = checked
    assert checked == (18, 4, 45921), checked                                                 # the walk's 18 objects and 45,921 typed rows inherited
    assert files == ["egor.sqlite", "farm132d_edges.csv", "farm132d_fib.csv", "farm132d_kernel.csv", "farm132d_replay.csv",
                     "farm132d_states.csv", "farm132d_w.csv"], files
    w = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db)).backup(w)
    try:
        w.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w.close()
    assert stopped                                                                             # EGOR's triggers came through the release

    # ---- the state graph, from the ledger ----------------------------------------------------------------------------------------
    assert qry(db, "SELECT count(*), count(DISTINCT a || ',' || b || ',' || c || ',' || d) FROM farm132d_states")[0] == (384, 384)
    assert qry(db, "SELECT count(*) FROM farm132d_states WHERE ((a * d - b * c) % 8 + 8) % 8 != 1")[0][0] == 0
    assert qry(db, "SELECT count(*) FROM farm132d_edges")[0][0] == 1536
    assert qry(db, "SELECT count(*) FROM (SELECT src FROM farm132d_edges GROUP BY src HAVING count(*) = 4)")[0][0] == 384
    assert qry(db, "SELECT count(*) FROM (SELECT dst FROM farm132d_edges GROUP BY dst HAVING count(*) = 4)")[0][0] == 384
    S = {r[0]: r[1:] for r in qry(db, "SELECT * FROM farm132d_states")}
    for src, g, dst in qry(db, "SELECT src, gen, dst FROM farm132d_edges"):
        a, b, c, d = S[src][:4]
        assert mul(((a, b), (c, d)), GEN[g][1], 8) == ((S[dst][0], S[dst][1]), (S[dst][2], S[dst][3])), (src, g)
    assert qry(db, "SELECT singleton, count(*) FROM farm132d_states WHERE singleton IS NOT NULL GROUP BY singleton") == [(0, 64), (1, 64), (2, 64)]
    assert qry(db, "SELECT count(*) FROM farm132d_states WHERE p2 = 2")[0][0] == 128
    assert qry(db, "SELECT count(*) FROM farm132d_states WHERE p2 = 2 AND c % 2 = 0 AND a % 2 = 1")[0][0] == 128
    assert qry(db, "SELECT count(*) FROM farm132d_states WHERE c % 2 = 0")[0][0] == 128
    assert qry(db, "SELECT count(*) FROM farm132d_states WHERE p2 = 2 AND (v2 / 2) % 4 = ((8 - c) / 2 + 2 * (c % 4 = 0 AND a % 4 = 3)) % 4")[0][0] == 128
    BYM = {(r[0], r[1], r[2], r[3]): r for r in S.values()}
    C = {0: mul(A, B), 1: B}
    nconj = 0
    for a, b, c, d, p0, p1, p2, v0, v1, v2, sing, lk4 in S.values():
        if sing in (0, 1):
            Cm = tuple(tuple(x % 8 for x in r) for r in C[sing])
            M2 = mul(mul(inv8(Cm), ((a, b), (c, d)), 8), Cm, 8)
            r2 = BYM[(M2[0][0], M2[0][1], M2[1][0], M2[1][1])]
            assert r2[10] == 2 and r2[11] == lk4
            nconj += 1
    assert nconj == 128
    LKD = qry(db, "SELECT singleton, lk4, count(*) FROM farm132d_states WHERE singleton IS NOT NULL GROUP BY singleton, lk4")
    assert LKD == [(f, l, 16) for f in range(3) for l in range(4)], LKD                         # 16 of each lk mod 4, per singleton
    WR = {}
    for a, b, c, d, p0, p1, p2, v0, v1, v2, sing, lk4 in S.values():
        assert (v0 + v1 + v2) % 2 == 0
        WR[(a, b, c, d)] = ((v0 + v1 + v2) // 2) % 4                                            # writhe mod 4, a function of the matrix
    Z2 = word_data(["s1", "s2"] * 6)
    assert Z2[0] == I2 and Z2[3] == 12 and 12 % 8 != 0 and 12 % 4 == 0                          # writhe mod 8 is not
    assert sorted(set(WR.values())) == [0, 1, 2, 3] and WR[(1, 1, 0, 1)] == 1
    SL8 = [((a, b), (c, d)) for a, b, c, d in BYM]
    comm = {mul(mul(x, y, 8), mul(inv8(x), inv8(y), 8), 8) for x in SL8 for y in SL8}
    G, fr = set(comm), list(comm)
    while fr:
        nx = []
        for x in fr:
            for y in comm:
                z = mul(x, y, 8)
                if z not in G:
                    G.add(z)
                    nx.append(z)
        fr = nx
    assert len(G) == 96 and 384 // len(G) == 4
    assert all(WR[(M[0][0], M[0][1], M[1][0], M[1][1])] == 0 for M in G)                         # writhe mod 4 kills the commutators

    # ---- the replay, the bound, the kernel, W ----------------------------------------------------------------------------------------
    assert qry(db, "SELECT count(*) FROM farm132d_replay WHERE rho_equal = 1 AND lk_beta = 0 AND lk_gamma = l / 2")[0][0] == 256
    assert qry(db, "SELECT count(*) FROM farm132d_replay WHERE separates = 1")[0][0] == 224
    assert qry(db, "SELECT count(*) FROM farm132d_replay WHERE separates = (n % 8 != 0)")[0][0] == 256
    assert qry(db, "SELECT count(*) FROM farm132d_fib WHERE max_entry = fib")[0][0] == 13
    assert [f for (f,) in qry(db, "SELECT fib FROM farm132d_fib ORDER BY l")] == [fib(L + 1) for L in range(13)]
    assert qry(db, "SELECT sum(words), sum(writhe0), sum(trivial) FROM farm132d_kernel")[0] == (2688, 2688, 2688)
    name, a, b, c, d, word, v2, lk4 = qry(db, "SELECT * FROM farm132d_w")[0]
    assert word_data(word.split())[0] == ((a, b), (c, d)) == W and lk4 == 3 == (v2 // 2) % 4
    assert BYM[(a % 8, b % 8, c % 8, d % 8)][11] == 3                                             # the state graph agrees

print("EGOR: walk 1 .. 9^4 -> release EGOR_FARM132D (states, edges, replay, fib, kernel, w); checked", CHECKED)
print("384 states, 1,536 edges, 4 in and 4 out each; lk formula right on all 128 by SQL; conjugation right on 128; lk mod 4: 16 of each per singleton")
print("replay: 224 of 256 moduli separate = exactly 8 not dividing N; max entry = F_(L+1) on 13 rows; 2,688 kernel words trivial; W lk = 3")
print("writhe mod 4 = a function of rho mod 8, mod 8 not (Z^2: e = 12); commutator subgroup of SL_2(Z/8) has order 96 -> abelianization 4")
print("all assertions passed")
