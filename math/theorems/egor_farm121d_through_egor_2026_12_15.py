# CLASS: COMPUTATION
"""
The owner, 2026-12-15: "run FARM 121-D through EGOR". FARM 121-D (the RSL holonomy trace and logarithm theorem, the owner's EGOR output) is
audited in pasted_farm121d_holonomy_trace_audit_2026_12_15.py; word for word in records/pasted_farm121d_holonomy_trace_as_given_2026_12_15.md.
Q = 2I - J (J = all-ones, 4 x 4), S_i = I - 2 e_i e_i^T Q, M_i = S_i S_i^T, H_ab = M_1^a M_2^b M_1^-a M_2^-b, q_0 = 0, q_1 = 1, q_(a+1) = 4 q_a - q_(a-1).

1. THROUGH EGOR. The engine walk 1 .. 9^4 (plant 1, run 6,560; population 6,561) is frozen by the backup API, pinned by SHA-256 and migrated
   into a V6.8 release with six tables (inheriting the walk's 18 objects and 45,921 typed rows), then manifest, package, publish once (a second
   publish is refused). FARM 121-D's parents (114-D, 118-D, 120-D) are not in the repository as EGOR releases, so this is its own branch of
   EGOR's ledger, released from the walk, like EGOR_LAYER4:
     farm121d_generators(name, i, j, v)          the entries of Q, S_1..S_4, M_1, M_2 (112 rows)
     farm121d_trace(a, b, qa, qb, tr)            tr(H_ab) for a, b = -7..7 (225 rows), computed by multiplying the integer matrices
     farm121d_words(a, b, t, d, s, factorization) the paste's 21 words 1 <= b <= a <= 6: t = tr H - 2, t^2 - 4 = d s^2, d squarefree
     farm121d_dgrid(a, b, qprod, d)              d = squarefree part of t^2 - 4 for 1 <= b <= a <= 10 (55 rows), beyond the paste's grid
     farm121d_logs(k, name, kind, d, value)      the paste's 25 logarithms: 22 holonomy logs (the 21 words and d = 3, the single holonomy
                                                 u = 7 + 4 sqrt3), log 37, log 73, i pi (stored as pi)
     farm121d_order(p, k, ord_m1, ord_m2, ord_r) orders of M_1, M_2 and FARM 116-D's R = [[13, 6], [2, 1]] mod p^k, p = 37, 73, k = 1, 2
2. FARM 121-D FROM THE LEDGER (read back by SQL from the published release; every matrix rebuilt from the stored generator entries):
   Q^2 = 4I, S_i^2 = I, S_i^T Q S_i = Q, M_i = S_i S_i^T, M_i^-1 = S_i^T S_i (integer); S_1 = [[-1, 2, 2, 2], e_2, e_3, e_4] -- right;
   tr(H_ab) rebuilt from the stored M_i equals the stored trace and (32 q_a^2 q_b^2 - 2)^2 on all 225 pairs -- right; tr = 4 on the 29 pairs
   with a = 0 or b = 0 (H = I); the trace is unchanged under a <-> b, a -> -a, b -> -b (all 225 by self-join);
   the 21 words: t + 2 joins to the trace table, d s^2 = t^2 - 4, the stored factorizations reconstruct t^2 - 4, 21 distinct d, all even,
   none 3 -- right, the paste's list;
   300 = the self-join count of the 25 logs (x.k < y.k), 25 distinct values; e^v + e^-v = t on every word, log 37, log 73, pi to 1e-12.
ADDED:
   d stays distinct beyond the paste's grid: 55 distinct d on 1 <= b <= a <= 10, and the 55 with d = 3 are independent mod squares
   (F_2-rank 56). The paste says "Distinctness of discriminants outside the finite grid is not claimed"; this extends the check, not a proof.
   The formula d = 2 x squarefree(8Q^2 - 1), Q = q_a q_b, does not force distinctness by itself: Q = 1, 29, 869 all give d = 14
   (8 x 29^2 - 1 = 6727 = 7 x 31^2, 8 x 869^2 - 1 = 6041287 = 7 x 929^2, the Pell family 8Q^2 - 7y^2 = 1); none of 29, 869 is a product
   q_a q_b, so distinctness is a property of the q-products.
   FARM 116-D's R = [[13, 6], [2, 1]] has trace 14 and det 1: its characteristic polynomial x^2 - 14x + 1 is the nontrivial factor of
   chi(M_i) = (x - 1)^2 (x^2 - 14x + 1). So M_1, M_2 and R have the same order mod p^k: 18, 666 at 37 and 18, 1314 at 73 = 18 p^(k-1), FARM
   116-D's order law -- the two FARMs share the unit u = 7 + 4 sqrt3, and log 37, log 73 in FARM 121-D's 25 logs are FARM 116-D's primes.

FALSIFICATION: any assertion failing.
"""
import math
import pathlib
import sqlite3
import sys
import tempfile
import zipfile

import sympy as sp

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402
from tools.egor_release import ReleaseBlocked, freeze, migrate, package, publish, sha256, verify_manifest  # noqa: E402

N4 = 9 ** 4
I4 = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))


def mm(A, B, M=None):
    n = len(A)
    C = tuple(tuple(sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)) for i in range(n))
    return C if M is None else tuple(tuple(c % M for c in r) for r in C)


def tr_(A):
    return tuple(zip(*A))


def pw(A, Ai, n):
    X = I4
    for _ in range(abs(n)):
        X = mm(X, A if n >= 0 else Ai)
    return X


def q(a):
    if a < 0:
        return -q(-a)
    y0, y1 = 0, 1
    for _ in range(a):
        y0, y1 = y1, 4 * y1 - y0
    return y0


def sqfree(n):
    f = sp.factorint(n)
    return math.prod(p for p, k in f.items() if k % 2), f


def order(A, M):
    one = I4 if len(A) == 4 else ((1, 0), (0, 1))
    X, n = mm(A, one, M), 1
    while X != one:
        X, n = mm(X, A, M), n + 1
    return n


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


# ---- FARM 121-D, computed --------------------------------------------------------------------------------------------------------
Q = tuple(tuple(2 * int(i == j) - 1 for j in range(4)) for i in range(4))
S = [tuple(tuple(int(r == c) - (2 * Q[i][c] if r == i else 0) for c in range(4)) for r in range(4)) for i in range(4)]
M1, M2 = mm(S[0], tr_(S[0])), mm(S[1], tr_(S[1]))
R = ((13, 6), (2, 1))
GEN = [(name, i, j, X[i][j]) for name, X in (("Q", Q), ("S1", S[0]), ("S2", S[1]), ("S3", S[2]), ("S4", S[3]), ("M1", M1), ("M2", M2))
       for i in range(4) for j in range(4)]
M1i, M2i = mm(tr_(S[0]), S[0]), mm(tr_(S[1]), S[1])
TRC = []
for a in range(-7, 8):
    for b in range(-7, 8):
        h = mm(mm(pw(M1, M1i, a), pw(M2, M2i, b)), mm(pw(M1, M1i, -a), pw(M2, M2i, -b)))
        TRC.append((a, b, q(a), q(b), str(sum(h[i][i] for i in range(4)))))
WRD, LOGS = [], []
for a in range(1, 7):
    for b in range(1, a + 1):
        t = (32 * q(a) ** 2 * q(b) ** 2 - 2) ** 2 - 2
        d, f = sqfree(t * t - 4)
        s = math.isqrt((t * t - 4) // d)
        WRD.append((a, b, str(t), d, str(s), " ".join("%d^%d" % (p, k) for p, k in sorted(f.items()))))
        LOGS.append((len(LOGS) + 1, "log lambda(%d,%d)" % (a, b), "holonomy", d, math.acosh(t / 2)))
LOGS.append((22, "log u", "holonomy", 3, math.acosh(7)))                                      # u = 7 + 4 sqrt3, t = 14, 192 = 3 x 8^2
LOGS += [(23, "log 37", "prime", None, math.log(37)), (24, "log 73", "prime", None, math.log(73)), (25, "i pi", "i pi", None, math.pi)]
DGR = []
for a in range(1, 11):
    for b in range(1, a + 1):
        Qp = q(a) * q(b)
        DGR.append((a, b, str(Qp), str(2 * sqfree(8 * Qp * Qp - 1)[0])))
ORD = [(p, k, order(M1, p ** k), order(M2, p ** k), order(R, p ** k)) for p in (37, 73) for k in (1, 2)]

with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)
    live = td / "egor.sqlite"
    e = Engine(live)
    e.plant(1)
    assert e.run(N4 - 1) == N4 - 1
    e.db.commit()
    assert [v for (v,) in e.db.execute("SELECT value FROM seeds ORDER BY seq")] == list(range(1, N4 + 1))
    e.close()

    TB = [("farm121d_generators", [("name", "TEXT"), ("i", "INTEGER"), ("j", "INTEGER"), ("v", "INTEGER")], GEN),
          ("farm121d_trace", [("a", "INTEGER"), ("b", "INTEGER"), ("qa", "INTEGER"), ("qb", "INTEGER"), ("tr", "TEXT")], TRC),
          ("farm121d_words", [("a", "INTEGER"), ("b", "INTEGER"), ("t", "TEXT"), ("d", "INTEGER"), ("s", "TEXT"), ("factorization", "TEXT")], WRD),
          ("farm121d_dgrid", [("a", "INTEGER"), ("b", "INTEGER"), ("qprod", "TEXT"), ("d", "TEXT")], DGR),
          ("farm121d_logs", [("k", "INTEGER PRIMARY KEY"), ("name", "TEXT"), ("kind", "TEXT"), ("d", "INTEGER"), ("value", "REAL")], LOGS),
          ("farm121d_order", [("p", "INTEGER"), ("k", "INTEGER"), ("ord_m1", "INTEGER"), ("ord_m2", "INTEGER"), ("ord_r", "INTEGER")], ORD)]
    db, checked, files = release(live, td, TB, "EGOR_FARM121D")
    CHECKED = checked
    assert checked == (18, 4, 45921), checked                                                 # the walk's 18 objects and 45,921 typed rows inherited
    assert files == ["egor.sqlite", "farm121d_dgrid.csv", "farm121d_generators.csv", "farm121d_logs.csv", "farm121d_order.csv",
                     "farm121d_trace.csv", "farm121d_words.csv"], files
    w = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db)).backup(w)
    try:
        w.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w.close()
    assert stopped                                                                             # EGOR's triggers came through the release

    # ---- the generators, rebuilt from the stored entries ----------------------------------------------------------------------
    G = {}
    for name, i, j, v in qry(db, "SELECT name, i, j, v FROM farm121d_generators"):
        G.setdefault(name, [[0] * 4 for _ in range(4)])[i][j] = v
    G = {k: tuple(tuple(r) for r in X) for k, X in G.items()}
    assert len(G) == 7 and qry(db, "SELECT count(*) FROM farm121d_generators")[0][0] == 112
    assert G["S1"] == ((-1, 2, 2, 2), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))              # the Apollonian reflection
    assert mm(G["Q"], G["Q"]) == tuple(tuple(4 * c for c in r) for r in I4)
    for n in ("S1", "S2", "S3", "S4"):
        assert mm(G[n], G[n]) == I4 and mm(mm(tr_(G[n]), G["Q"]), G[n]) == G["Q"]
    assert G["M1"] == mm(G["S1"], tr_(G["S1"])) and G["M2"] == mm(G["S2"], tr_(G["S2"]))
    gM1i, gM2i = mm(tr_(G["S1"]), G["S1"]), mm(tr_(G["S2"]), G["S2"])
    assert mm(G["M1"], gM1i) == I4 and mm(G["M2"], gM2i) == I4

    # ---- the trace law, from the ledger ---------------------------------------------------------------------------------------
    rows = qry(db, "SELECT a, b, qa, qb, tr FROM farm121d_trace")
    assert len(rows) == 225
    for a, b, qa, qb, tr in rows:
        h = mm(mm(pw(G["M1"], gM1i, a), pw(G["M2"], gM2i, b)), mm(pw(G["M1"], gM1i, -a), pw(G["M2"], gM2i, -b)))
        assert int(tr) == sum(h[i][i] for i in range(4)) == (32 * qa * qa * qb * qb - 2) ** 2, (a, b)
    QS = dict(qry(db, "SELECT DISTINCT a, qa FROM farm121d_trace"))
    assert all(QS[a + 1] == 4 * QS[a] - QS[a - 1] for a in range(-6, 7)) and QS[0] == 0 and QS[1] == 1
    assert qry(db, "SELECT count(*) FROM farm121d_trace WHERE a = 0 OR b = 0")[0][0] == 29
    assert qry(db, "SELECT count(*) FROM farm121d_trace WHERE (a = 0 OR b = 0) AND tr = '4'")[0][0] == 29
    for sw in ("y.a = x.b AND y.b = x.a", "y.a = -x.a AND y.b = x.b", "y.a = x.a AND y.b = -x.b"):
        assert qry(db, "SELECT count(*) FROM farm121d_trace x JOIN farm121d_trace y ON %s AND x.tr = y.tr" % sw)[0][0] == 225

    # ---- the 21 words -------------------------------------------------------------------------------------------------------------
    W = qry(db, "SELECT w.a, w.b, w.t, w.d, w.s, w.factorization, x.tr FROM farm121d_words w JOIN farm121d_trace x ON x.a = w.a AND x.b = w.b "
                "ORDER BY w.a, w.b")
    assert len(W) == 21
    DS = []
    for a, b, t, d, s, fac, tr in W:
        t, s = int(t), int(s)
        assert t == int(tr) - 2 and d * s * s == t * t - 4
        assert math.prod(int(p) ** int(k) for p, k in (pk.split("^") for pk in fac.split())) == t * t - 4
        assert d == math.prod(int(p) for p, k in (pk.split("^") for pk in fac.split()) if int(k) % 2)
        DS.append(d)
    assert DS == [14, 254, 4094, 3598, 57598, 809998, 50174, 802814, 11289598, 157351934, 698894, 11182334, 297262, 2191737854, 623030126,
                  9734398, 155750398, 2190239998, 30527078398, 425208326398, 5922408959998]
    assert qry(db, "SELECT count(DISTINCT d), sum(d % 2), sum(d = 3) FROM farm121d_words")[0] == (21, 0, 0)

    # ---- the d-grid beyond the paste's ---------------------------------------------------------------------------------------------
    DG = qry(db, "SELECT a, b, qprod, d FROM farm121d_dgrid ORDER BY a, b")
    assert len(DG) == 55 and qry(db, "SELECT count(DISTINCT d) FROM farm121d_dgrid")[0][0] == 55
    assert qry(db, "SELECT count(*) FROM farm121d_dgrid g JOIN farm121d_words w ON g.a = w.a AND g.b = w.b AND g.d = CAST(w.d AS TEXT)")[0][0] == 21
    for a, b, qp, d in DG:
        assert int(qp) == q(a) * q(b) and int(d) == 2 * sqfree(8 * int(qp) ** 2 - 1)[0] and int(d) % 2 == 0
    ALLD = [int(d) for _, _, _, d in DG] + [3]
    primes = sorted({p for dd in ALLD for p in sp.factorint(dd)})
    basis = []
    for dd in ALLD:
        vv = sum(1 << primes.index(p) for p, k in sp.factorint(dd).items() if k % 2)
        for bv in basis:
            vv = min(vv, vv ^ bv)
        if vv:
            basis.append(vv)
    RANK = len(basis)
    assert RANK == 56                                                                          # the 55 and d = 3 independent mod squares
    PELL = [1, 29, 869]
    assert [8 * Qp * Qp - 1 for Qp in PELL] == [7 * y * y for y in (1, 31, 929)] and all(2 * sqfree(8 * Qp * Qp - 1)[0] == 14 for Qp in PELL)
    assert PELL[2] == 15 * PELL[1] + 14 * 31 and 929 == 16 * PELL[1] + 15 * 31                # (Q, y) -> (15Q + 14y, 16Q + 15y)
    assert qry(db, "SELECT count(*) FROM farm121d_dgrid WHERE qprod IN ('29', '869')")[0][0] == 0
    assert all(29 not in (q(a) * q(b) for b in range(1, a + 1)) and 869 not in (q(a) * q(b) for b in range(1, a + 1)) for a in range(1, 11))

    # ---- the 25 logs ------------------------------------------------------------------------------------------------------------
    assert qry(db, "SELECT count(*), count(DISTINCT value) FROM farm121d_logs")[0] == (25, 25)
    assert qry(db, "SELECT count(*) FROM farm121d_logs x JOIN farm121d_logs y ON x.k < y.k")[0][0] == 300 == math.comb(25, 2)
    assert qry(db, "SELECT count(*), count(DISTINCT d) FROM farm121d_logs WHERE kind = 'holonomy'")[0] == (22, 22)
    tw = {k: int(t) for k, t in zip(range(1, 22), (r[2] for r in W))}
    tw[22] = 14
    for k, name, kind, d, v in qry(db, "SELECT k, name, kind, d, value FROM farm121d_logs"):
        if kind == "holonomy":
            assert abs((math.exp(v) + math.exp(-v)) / tw[k] - 1) < 1e-12 and v > 0
        else:
            assert abs(v - {"log 37": math.log(37), "log 73": math.log(73), "i pi": math.pi}[name]) < 1e-12
    N_HOL = qry(db, "SELECT count(*) FROM farm121d_logs WHERE kind = 'holonomy'")[0][0]
    assert (N_HOL, N_HOL + 3, N_HOL + 4, 2 + N_HOL + 2) == (22, 25, 26, 26)

    # ---- FARM 116-D's R and the M_i: same unit, same order ----------------------------------------------------------------------
    assert R[0][0] + R[1][1] == 14 and R[0][0] * R[1][1] - R[0][1] * R[1][0] == 1               # chi_R = x^2 - 14x + 1
    x = sp.symbols("x")
    for n in ("M1", "M2"):
        assert sp.expand(sp.Matrix(G[n]).charpoly(x).as_expr() - (x - 1) ** 2 * (x ** 2 - 14 * x + 1)) == 0
    OR = qry(db, "SELECT p, k, ord_m1, ord_m2, ord_r FROM farm121d_order ORDER BY p, k")
    assert OR == [(37, 1, 18, 18, 18), (37, 2, 666, 666, 666), (73, 1, 18, 18, 18), (73, 2, 1314, 1314, 1314)], OR
    assert all(o1 == o2 == oR == 18 * p ** (k - 1) for p, k, o1, o2, oR in OR)                 # FARM 116-D's order law

print("EGOR: walk 1 .. 9^4 -> release EGOR_FARM121D (generators, trace, words, dgrid, logs, order); checked", CHECKED)
print("trace law rebuilt from the stored M_i: right on all 225 pairs; 21 words: d s^2 = t^2 - 4, d =", DS)
print("beyond the paste's grid: 55 distinct d on 1 <= b <= a <= 10, F_2-rank %d with d = 3; Q = 1, 29, 869 all give d = 14 (Pell)" % RANK)
print("25 logs, 300 pairs by self-join; ord M_1 = ord M_2 = ord R (FARM 116-D) =", [r[2] for r in OR])
print("all assertions passed")
