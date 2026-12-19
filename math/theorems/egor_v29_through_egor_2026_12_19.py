# CLASS: COMPUTATION
"""
The owner, 2026-12-19: "run the V29 record through EGOR" (with the recovery message, audited in
pasted_egor_v29_recovery_audit_2026_12_19.py). The recovered V29 Physarum record
(records/supplied/egor_v29_physarum_recovery_2026_12_19/) is written into EGOR's ledger and read back from the published release.

1. THROUGH EGOR. The engine walk 1 .. 9^4 is frozen, pinned by SHA-256 and migrated into a release with six tables (inheriting the walk's
   18 objects and 45,921 typed rows), then manifest, package, publish once (a second publish is refused):
     v29_files(name, bytes, sha256, manifest_sha256)       the three recovered files; the .py beside OPTIMA's manifest entry
     v29_events(round, family, task_index, grade, credit, probability, draw, residual, residual_recorded, body, event_sha256, chain,
                recorded)                              residual = this replay's Kirchhoff residual, residual_recorded = the record's
                                                         rounds 1 .. 32 as recorded (event body, hash, running chain); rounds 33 .. 60
                                                         the rest of the run (recorded = 0, see 3)
     v29_choice(round, family, open, d_source, flux, p_code, p_reduced, p_all8)   every family every round: the V29 probability,
                                                         0.82 D_i / sum D_open + 0.18/m, and the normaliser summed over all eight
     v29_edges(round, k, u, v, length, d_before, q, d_after)   all 23 edges every round: Kirchhoff flow and the update
     v29_witness(round, family, task_index, witness, source)   'record' (rounds 1 .. 32), 'computed' (later tasks this file can compute),
                                                         'module' (later tasks whose value needs a module not uploaded)
     v29_cap(q, n, gap_exact, d_round9, d_float)           one edge, no evidence, constant |Q| = 2/3 and 7/10
2. FROM THE LEDGER (read back by SQL from the published release), every one right:
   the three files hash to their SHA256SUMS; the .py is the file in the owner's egor_v29_project (OPTIMA's manifest);
   32 recorded rounds: 25 PROVED_KNOWN_METHOD + 5 REFUTED_WITH_WITNESS + 2 FINITE_VERIFIED; families 5 4 3 4 6 1 4 5;
   every event body hashes to its event_sha256 and the chain folded from the table is b2fa69e7... ; every recorded probability comes
   back from the replay exactly; every recorded residual (max 5.551115123125783e-16) is stored exactly and the replay's residual is
   within 1e-15 of it (see RESIDUAL below); round-32 source-edge D = the record's conductances;
   each family's two edges equal in every one of the 60 rounds; the 7 bridges carry no current (|Q| < 1e-15) and decay together;
   p_code = 0.82 D_i / sum D_open + 0.18/m in all 348 open family-rounds of 480 (to 1e-12);
   the normaliser over all eight families changes the chosen probability from round 16 on (spectral closed in round 15);
   at |Q| = 2/3: 4 - D_n = 3 (189/200)^n > 0 for n = 0 .. 800, round9 stops at 3.999999991 (from round 345; 800 rounds checked), floats at
   3.999999999999996; at |Q| = 7/10 the cap 4 comes at round 50.
3. THE REST OF THE RUN (rounds 33 .. 60). After round 32 the record says 28 tasks remain. The keyed draw and the flow decide the order;
   the grades are the ones the code gives each family when its evaluator returns (hierarchy, fibonacci, wheel, evidence:
   PROVED_KNOWN_METHOD; langton: FINITE_VERIFIED; falsification: REFUTED_WITH_WITNESS; no EXECUTION_FAILURE). Under that condition:
     33 hierarchy, 34 evidence, 35 fibonacci, 36 evidence, 37 falsification, 38 wheel, 39 falsification, 40 - 42 wheel,
     43 falsification, 44 langton, 45 - 47 hierarchy, 48 fibonacci, 49 - 50 evidence, 51 langton, 52 - 54 fibonacci, 55 langton,
     56 - 59 fibonacci, 60 langton (the only family left, probability 1);
   every family ends exactly at its task limit (5 8 12 8 6 5 8 8 = 60) and nothing is open after round 60; grades of the 28:
   21 PROVED_KNOWN_METHOD + 3 REFUTED_WITH_WITNESS + 4 FINITE_VERIFIED, so 46 + 8 + 6 = 60 for the whole run. The bridges reach the floor
   0.035 in round 60, the last round there is -- the no-flow floor round of the slime-mold audit (pasted_egor_rsl_slime_mold_audit:
   t == 60). Computed witnesses: Fibonacci cubic 3ab(a+b) for all 12 tasks (360, 1560, 6552, 27846, 117810, ..., 2884517370), the
   four remaining Frechet cases,
   falsifications 5 (8 != 5) and 7 (covariance -0.0052 != 0). Hierarchy L = 7 .. 10, wheel N = 24 .. 256, langton 11120 .. 100000
   and falsification 6 need igor_dual_reflection_v24, igor_wheel_zeom_v28, igor_langton_mask_v18 (in the owner's egor_v29_project).

RESIDUAL. The flux residual max|A p - b| is the round-off of numpy.linalg.solve; its last bits depend on the numpy / BLAS build. Round 27
   is 2.220446049250313e-16 in the record and under Python 3.13 + numpy 2.5.3, 3.3306690738754696e-16 under Python 3.11 + numpy 2.4.6 (the
   CI runner): this file first compared them exactly and failed CI (Tests #880/#881, 2026-12-19). The record's value is now kept in its own
   column and checked exactly; the replay's is checked against it within 1e-15 and below 1e-15 in all 60 rounds.

FALSIFICATION: any assertion failing.
"""
import ast
import hashlib
import json
import pathlib
import random
import sqlite3
import sys
import tempfile
import zipfile
from collections import Counter
from fractions import Fraction

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402
from tools.egor_release import ReleaseBlocked, freeze, migrate, package, publish, sha256, verify_manifest  # noqa: E402

N4 = 9 ** 4
SUP = ROOT / "records" / "supplied" / "egor_v29_physarum_recovery_2026_12_19"
OPT_RECEIPT = ROOT / "records" / "supplied" / "egor_rsl_optima_v0_1_2026_12_19" / "run_002" / "receipt.json"


def q(path, sql, args=()):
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


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"), allow_nan=False)


# ---- the recovered V29: constants from its source (not imported: its imports are not uploaded), the record ---------------
src = (SUP / "igor_physarum_direction_v29.py").read_text()
C = {}
for node in ast.parse(src).body:
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
        try:
            C[node.targets[0].id] = ast.literal_eval(node.value)
        except ValueError:
            pass
FAM, BRIDGES, LIM, W = C["FAMILIES"], C["BRIDGES"], C["TASK_LIMITS"], C["WEIGHTS"]
DECAY, GAIN, FLOOR, CEIL = C["DECAY"], C["GAIN"], C["FLOOR"], C["CEILING"]
rec = json.loads((SUP / "igor_physarum_audit_v29.json").read_text())
EDGES = [e for f in FAM for e in (("source", f, 1.0), (f, "sink", 1.0))] + [(a, b, 3.0) for a, b in BRIDGES]
NODES = ("source",) + FAM
IX = {n: i for i, n in enumerate(NODES)}
GRADE_OF = {"hierarchy": "PROVED_KNOWN_METHOD", "fibonacci": "PROVED_KNOWN_METHOD", "wheel": "PROVED_KNOWN_METHOD",
            "evidence": "PROVED_KNOWN_METHOD", "langton": "FINITE_VERIFIED", "falsification": "REFUTED_WITH_WITNESS"}
CREDIT = {"PROVED_KNOWN_METHOD": "0.110", "FINITE_VERIFIED": "0.090", "REFUTED_WITH_WITNESS": "0.132", "UNRESOLVED": "0.008",
          "EXECUTION_FAILURE": "0.000"}
assert all(Fraction(CREDIT[g]) == Fraction(str(w)) / 5 for g, w in W.items())


def kirchhoff(D):
    A = np.zeros((9, 9))
    b = np.zeros(9)
    b[0] = 1
    for (u, v, L), c in zip(EDGES, D):
        g = c / L
        if u != "sink":
            A[IX[u], IX[u]] += g
        if v != "sink":
            A[IX[v], IX[v]] += g
        if u != "sink" and v != "sink":
            A[IX[u], IX[v]] -= g
            A[IX[v], IX[u]] -= g
    p = np.linalg.solve(A, b)
    res = float(np.max(np.abs(A @ np.asarray(p, dtype=np.float64) - b)))
    P = {n: float(p[IX[n]]) for n in NODES}
    P["sink"] = 0.0
    return [c / L * (P[u] - P[v]) for (u, v, L), c in zip(EDGES, D)], res


A_ = (.74, .60, .45, .30, .55, .20, .85, .40)
B_ = (.98, .70, .90, .50, .80, .65, .30, .60)


def computed_witness(family, cursor):
    if family == "fibonacci":
        a, b = 1, 1
        for _ in range(cursor + 3):
            a, b = b, a + b
        c = a + b
        return {"lhs": c ** 3 - a ** 3 - b ** 3, "rhs": 3 * a * b * c}
    if family == "evidence":
        a, b = A_[cursor], B_[cursor]
        lo, hi = max(0, a + b - 1), min(a, b)
        return {"marginals": [a, b], "joint_bounds": [lo, hi], "covariance_bounds": [lo - a * b, hi - a * b]}
    if family == "falsification" and cursor == 5:
        return {"observed_counterexample": 8, "asserted_value": 5}
    if family == "falsification" and cursor == 7:
        return {"observed_counterexample": max(0, .74 + .98 - 1) - .74 * .98, "asserted_value": 0.0}
    return None


# ---- the run: 32 recorded rounds replayed, then the rest of the 60 tasks ---------------------------------------------------
D = [1.0] * len(EDGES)
cur = {f: 0 for f in FAM}
chain = "0" * 64
EV, CH, ED, WI = [], [], [], []
r = 0
while True:
    Q, res = kirchhoff(D)
    avail = [f for f in FAM if cur[f] < LIM[f]]
    if not avail:
        break
    flux = {f: abs(Q[2 * FAM.index(f)]) for f in FAM}
    s_open = sum(flux[f] for f in avail)
    s_all = sum(flux.values())
    dsum = sum(D[2 * FAM.index(f)] for f in avail)
    pr = {f: 0.82 * flux[f] / s_open + 0.18 / len(avail) for f in avail}
    x = random.Random(int.from_bytes(hashlib.sha256(f"{rec['seed']}/{r}/physarum".encode()).digest()[:8], "big")).random()
    run, ch = 0.0, None
    for f in FAM:
        if f in pr:
            run += pr[f]
            if x < run:
                ch = f
                break
    if ch is None:
        ch = avail[-1]
    for f in FAM:
        o = f in avail
        CH.append((r + 1, f, int(o), D[2 * FAM.index(f)], flux[f], pr.get(f),
                   0.82 * D[2 * FAM.index(f)] / dsum + 0.18 / len(avail) if o else None,
                   0.82 * flux[f] / s_all + 0.18 / len(avail) if o else None))
    if r < 32:
        e = rec["events"][r]
        assert (e["family"], e["task_index"]) == (ch, cur[ch])
        grade = e["grade"]
        body = {k: v for k, v in e.items() if k != "event_sha256"}
        chain = hashlib.sha256((chain + e["event_sha256"]).encode()).hexdigest()
        EV.append((r + 1, ch, cur[ch], grade, CREDIT[grade], round(pr[ch], 8), x, res, e["flux_residual"], canon(body), e["event_sha256"],
                   chain, 1))
        WI.append((r + 1, ch, cur[ch], canon(e["witness"]), "record"))
    else:
        grade = GRADE_OF[ch]
        EV.append((r + 1, ch, cur[ch], grade, CREDIT[grade], round(pr[ch], 8), x, res, None, None, None, None, 0))
        w = computed_witness(ch, cur[ch])
        WI.append((r + 1, ch, cur[ch], canon(w) if w is not None else None, "computed" if w is not None else "module"))
    fi = 2 * FAM.index(ch)
    new = []
    for k, (c, qq) in enumerate(zip(D, Q)):
        u = c * (1 - DECAY) + GAIN * abs(qq)
        if k in (fi, fi + 1):
            u += 0.20 * W[grade]
            if grade == "EXECUTION_FAILURE":
                u *= 0.85
        new.append(round(min(CEIL, max(FLOOR, u)), 9))
    for k, ((a, b, L), c, qq, d2) in enumerate(zip(EDGES, D, Q, new)):
        ED.append((r + 1, k, a, b, L, c, qq, d2))
    D = new
    cur[ch] += 1
    r += 1
assert r == 60 and cur == LIM

CAP = []
for qname, qf, qx, n_max in (("2/3", Fraction(2, 3), 2 / 3, 800), ("7/10", Fraction(7, 10), 0.7, 800)):
    dx, d9, dfl = Fraction(1), 1.0, 1.0
    for n in range(n_max + 1):
        CAP.append((qname, n, str(qf * 6 - dx), d9, dfl))
        dx = Fraction(945, 1000) * dx + Fraction(33, 100) * qf
        d9 = round(min(CEIL, max(FLOOR, d9 * (1 - DECAY) + GAIN * qx)), 9)
        dfl = min(CEIL, dfl * (1 - DECAY) + GAIN * qx)

manifest = json.loads(OPT_RECEIPT.read_text())["core_sha256_manifest"]
FILES = []
for name in sorted(p.name for p in SUP.iterdir() if p.is_file()):
    FILES.append((name, (SUP / name).stat().st_size, sha256(SUP / name),
                  manifest.get("egor_v29_project/" + name)))

with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)
    live = td / "egor.sqlite"
    e = Engine(live)
    e.plant(1)
    assert e.run(N4 - 1) == N4 - 1
    e.db.commit()
    e.close()
    TB = [("v29_files", [("name", "TEXT PRIMARY KEY"), ("bytes", "INTEGER"), ("sha256", "TEXT"), ("manifest_sha256", "TEXT")], FILES),
          ("v29_events", [("round", "INTEGER PRIMARY KEY"), ("family", "TEXT"), ("task_index", "INTEGER"), ("grade", "TEXT"),
                          ("credit", "TEXT"), ("probability", "REAL"), ("draw", "REAL"), ("residual", "REAL"), ("residual_recorded", "REAL"),
                          ("body", "TEXT"),
                          ("event_sha256", "TEXT"), ("chain", "TEXT"), ("recorded", "INTEGER")], EV),
          ("v29_choice", [("round", "INTEGER"), ("family", "TEXT"), ("open", "INTEGER"), ("d_source", "REAL"), ("flux", "REAL"),
                          ("p_code", "REAL"), ("p_reduced", "REAL"), ("p_all8", "REAL")], CH),
          ("v29_edges", [("round", "INTEGER"), ("k", "INTEGER"), ("u", "TEXT"), ("v", "TEXT"), ("length", "REAL"),
                         ("d_before", "REAL"), ("q", "REAL"), ("d_after", "REAL")], ED),
          ("v29_witness", [("round", "INTEGER PRIMARY KEY"), ("family", "TEXT"), ("task_index", "INTEGER"), ("witness", "TEXT"),
                           ("source", "TEXT")], WI),
          ("v29_cap", [("q", "TEXT"), ("n", "INTEGER"), ("gap_exact", "TEXT"), ("d_round9", "REAL"), ("d_float", "REAL")], CAP)]
    db, checked, files = release(live, td, TB, "EGOR_V29")
    CHECKED = checked
    assert checked == (18, 4, 45921), checked
    assert files == ["egor.sqlite", "v29_cap.csv", "v29_choice.csv", "v29_edges.csv", "v29_events.csv", "v29_files.csv",
                     "v29_witness.csv"], files
    w = sqlite3.connect(str(td / "probe.sqlite"))
    sqlite3.connect(str(db)).backup(w)
    try:
        w.execute("DELETE FROM edges")
        stopped = False
    except sqlite3.DatabaseError:
        stopped = True
    w.close()
    assert stopped                                                                  # EGOR's triggers came through the release

    # ---- files ----
    sums = dict(reversed(line.split("  ", 1)) for line in (SUP / "SHA256SUMS.txt").read_text().splitlines())
    rows = q(db, "SELECT name, bytes, sha256, manifest_sha256 FROM v29_files ORDER BY name")
    assert [(n, b) for n, b, _, _ in rows] == [("EGOR_V29_PHYSARUM_DIRECTED_RESEARCH_THEOREM.md", 3956), ("SHA256SUMS.txt", 305),
                                              ("igor_physarum_audit_v29.json", 22023), ("igor_physarum_direction_v29.py", 17827)]
    assert all(h == sums[n] for n, _, h, _ in rows if n in sums) and len(sums) == 3
    assert q(db, "SELECT sha256 = manifest_sha256 FROM v29_files WHERE name = 'igor_physarum_direction_v29.py'") == [(1,)]

    # ---- the 32 recorded rounds ----
    assert q(db, "SELECT grade, count(*) FROM v29_events WHERE recorded = 1 GROUP BY grade ORDER BY grade") == [
        ("FINITE_VERIFIED", 2), ("PROVED_KNOWN_METHOD", 25), ("REFUTED_WITH_WITNESS", 5)]
    assert dict(q(db, "SELECT family, count(*) FROM v29_events WHERE recorded = 1 GROUP BY family")) == rec["selected_families"]
    REC = q(db, "SELECT round, body, event_sha256, chain, probability, residual, residual_recorded FROM v29_events WHERE recorded = 1 "
                "ORDER BY round")
    assert len(REC) == 32
    fold = "0" * 64
    for rnd, body, h, chn, p, res, res_rec in REC:
        assert hashlib.sha256(body.encode()).hexdigest() == h
        fold = hashlib.sha256((fold + h).encode()).hexdigest()
        assert fold == chn
        b = json.loads(body)
        assert b["probability"] == p and b["flux_residual"] == res_rec and abs(res - res_rec) < 1e-15 and b["round"] == rnd
    assert fold == rec["event_chain"] == "b2fa69e791ef5cafbb4687f481c11134910a07b3ab5b437407fc9f87201d838f"
    assert q(db, "SELECT max(residual_recorded) FROM v29_events WHERE recorded = 1") == [(5.551115123125783e-16,)]
    assert q(db, "SELECT count(*), max(residual) < 1e-15 FROM v29_events") == [(60, 1)]          # the replay: round-off in every round
    assert q(db, "SELECT count(*) FROM v29_events WHERE recorded = 0 AND residual_recorded IS NOT NULL") == [(0,)]
    assert dict(q(db, "SELECT u, d_after FROM v29_edges WHERE round = 32 AND v = 'sink'")) == rec["conductances"]
    assert q(db, "SELECT credit, count(*) FROM v29_events WHERE recorded = 1 GROUP BY credit ORDER BY credit") == [
        ("0.090", 2), ("0.110", 25), ("0.132", 5)]

    # ---- structure in every round ----
    assert q(db, """SELECT count(*) FROM v29_edges a JOIN v29_edges b ON a.round = b.round AND b.k = a.k + 1
                    WHERE a.k < 16 AND a.k % 2 = 0 AND (a.d_before != b.d_before OR a.d_after != b.d_after)""") == [(0,)]
    assert q(db, "SELECT max(abs(q)) < 1e-15 FROM v29_edges WHERE k >= 16") == [(1,)]
    assert q(db, "SELECT count(*) FROM (SELECT round FROM v29_edges WHERE k >= 16 GROUP BY round HAVING min(d_after) != max(d_after))") == [(0,)]
    assert q(db, "SELECT d_after FROM v29_edges WHERE round = 32 AND k = 16") == [(0.163613023,)]
    assert q(db, "SELECT min(round) FROM v29_edges WHERE k >= 16 AND d_after = 0.035") == [(60,)]
    assert q(db, "SELECT d_after FROM v29_edges WHERE round = 59 AND k = 16")[0][0] > 0.035
    slime = (ROOT / "math" / "theorems" / "pasted_egor_rsl_slime_mold_audit_2026_12_19.py").read_text()
    assert "assert t == 60" in slime                                                # the same no-flow floor round
    assert q(db, "SELECT count(*), max(abs(p_code - p_reduced)) < 1e-12 FROM v29_choice WHERE open = 1") == [(348, 1)]
    ALT = [rnd for (rnd,) in q(db, """SELECT e.round FROM v29_events e JOIN v29_choice c ON c.round = e.round AND c.family = e.family
                                      WHERE e.recorded = 1 AND round(c.p_all8, 8) != e.probability ORDER BY e.round""")]
    assert ALT == list(range(16, 33))
    assert q(db, "SELECT max(round) FROM v29_events WHERE family = 'spectral'") == [(15,)]

    # ---- the rest of the run ----
    REST = q(db, "SELECT round, family, task_index, grade, probability FROM v29_events WHERE recorded = 0 ORDER BY round")
    assert [f for _, f, _, _, _ in REST] == (["hierarchy", "evidence", "fibonacci", "evidence", "falsification", "wheel", "falsification"]
                                            + ["wheel"] * 3 + ["falsification", "langton"] + ["hierarchy"] * 3
                                            + ["fibonacci", "evidence", "evidence", "langton"] + ["fibonacci"] * 3 + ["langton"]
                                            + ["fibonacci"] * 4 + ["langton"])
    assert REST[0][0] == 33 and REST[-1][0] == 60 and REST[-1][4] == 1.0
    assert q(db, "SELECT grade, count(*) FROM v29_events WHERE recorded = 0 GROUP BY grade ORDER BY grade") == [
        ("FINITE_VERIFIED", 4), ("PROVED_KNOWN_METHOD", 21), ("REFUTED_WITH_WITNESS", 3)]          # 60 = 6 + 46 + 8 in all
    assert dict(q(db, "SELECT family, count(*) FROM v29_events GROUP BY family")) == LIM
    assert q(db, "SELECT family, count(*) FROM v29_events GROUP BY family HAVING count(*) != max(task_index) + 1") == []
    assert q(db, "SELECT count(*) FROM v29_choice WHERE round = 60 AND open = 1") == [(1,)]
    FIB = [json.loads(wt)["lhs"] for (wt,) in q(db, "SELECT witness FROM v29_witness WHERE family = 'fibonacci' ORDER BY round")]
    assert FIB == [360, 1560, 6552, 27846, 117810, 499290, 2114640, 8958384, 37947312, 160749030, 680941170, 2884517370]
    for k in range(12):
        a, b = 1, 1
        for _ in range(k + 3):
            a, b = b, a + b
        assert FIB[k] == 3 * a * b * (a + b)
    assert q(db, "SELECT source, count(*) FROM v29_witness GROUP BY source ORDER BY source") == [
        ("computed", 15), ("module", 13), ("record", 32)]
    assert sorted(set(f for (f,) in q(db, "SELECT family FROM v29_witness WHERE source = 'module'"))) == [
        "falsification", "hierarchy", "langton", "wheel"]

    # ---- the cap ----
    G = q(db, "SELECT n, gap_exact FROM v29_cap WHERE q = '2/3' ORDER BY n")
    assert all(Fraction(g) == 3 * Fraction(189, 200) ** n and Fraction(g) > 0 for n, g in G)
    assert q(db, "SELECT min(n) FROM v29_cap WHERE q = '2/3' AND d_round9 = 3.999999991") == [(345,)]
    assert q(db, "SELECT count(*) FROM v29_cap WHERE q = '2/3' AND (d_round9 >= 4.0 OR d_float >= 4.0)") == [(0,)]
    assert q(db, "SELECT d_float FROM v29_cap WHERE q = '2/3' AND n = 800") == [(3.999999999999996,)]
    assert q(db, "SELECT min(n) FROM v29_cap WHERE q = '7/10' AND d_round9 = 4.0") == [(50,)]

FINAL = {f: D[2 * i] for i, f in enumerate(FAM)}
print("EGOR_V29 released (checked %s): 32 recorded rounds read back -- hashes, chain b2fa69e7..., probabilities, residuals; bridges idle; "
      "rounds 33..60 %s; final D %s" % (CHECKED, " ".join(f[:4] for _, f, _, _, _ in REST), FINAL))
