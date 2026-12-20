# CLASS: COMPUTATION
"""
The owner, 2026-12-19: "run the OPTIMA and Skill Evolution packages through EGOR". The two uploaded packages
(records/supplied/egor_rsl_optima_v0_1_2026_12_19/, records/supplied/egor_rsl_skill_evolution_v0_1_2026_12_19/; audited in
pasted_egor_rsl_optima_skill_evolution_audit_2026_12_19.py) are written into EGOR's ledger and read back from the published release.

1. THROUGH EGOR. The engine walk 1 .. 9^4 is frozen, pinned by SHA-256 and migrated into a release with ten tables (inheriting the walk's
   18 objects and 45,921 typed rows), then manifest, package, publish once (a second publish is refused):
     rsl_files(package, path, bytes, sha256, listed)          every file of both packages and its SHA256SUMS line
     rsl_ledger(seq, kind, task, mode, generation, train_cost, hold_cost, prev, sha256, body, rebuilt_sha256, fresh_sha256)
                                                              the 11 Skill Evolution rows; rebuilt here, and written again by
                                                              evolve.py run as given
     rsl_cost(task, split, idx, mode, ok, cost)               every case of both tasks under every mode, costed here
     rsl_routing(task, mode, pair, ns)                        the routing record's nine paired samples per mode
     optima_candidates(task, method, generation, train_pass, train_matches, median_ns)   the 16 OPTIMA candidates
     optima_holdout(task, pair, base_ns, cand_ns)             OPTIMA's nine interleaved holdout pairs per task
     optima_inputs(task, split, idx, input, oracle)           every OPTIMA case, rebuilt from the seed, with an oracle of this file
     rsl_census(L, d, total, interior, boundary, strata, factored, enumerated)   L = 2 .. 64, d = 1 .. 6
     rsl_shell(L, d, k, count, enumerated)                    depth shells, L = 1 .. 16, d = 1 .. 4
     rsl_fresh(package, item, value)                          the outcomes of running both packages as given
     rsl_manifest(path, sha256)                               OPTIMA's core manifest: 123 files of the owner's egor_v29_project
2. FROM THE LEDGER (read back by SQL), every one right:
   every file hashes to its SHA256SUMS line; optima.py = optima_parent.py;
   the 11 ledger rows: each body hashes to its row, the chain folds to 10fa7b4e..., and the rows rebuilt here and the rows evolve.py
   writes when run again are the same rows; REQUEST 4, PROMOTE 5, QUARANTINE 2;
   costs summed from rsl_cost: shell_profile compose 1500 / 1552, reuse 750 / 808 (training / holdout); period_batch compose 465 / 696,
   reuse 387 / 589, normalize 79 / 161; double_count fails on the first training case (12, 2), bad_cache on ((1,12),(4,12),(1,12));
   primitive_calls = the cheapest correct mode: reuse, normalize -- the routing record's choices, also from the fresh calibration;
   latency: reuse <= 0.95 compose in all nine shell pairs; for period_batch reuse in none, normalize only in pairs 5 and 6 -> compose;
   OPTIMA: 16 candidates, 3 faults quarantined, each task's selection = its fastest correct training median, each promotion = all nine
   holdout pairs at or under 95% of the baseline; the case inputs folded from optima_inputs hash to the receipt's input hashes and the
   oracle column to its oracle-output hash; the fresh OPTIMA run selects and promotes the same three methods (these are timed
   decisions: up to three fresh runs, the untimed items equal in all, the timed ones equal to the record in one -- 2026-12-20);
   census: boundary = strata = factored for all 378 (L, d), = enumeration where enumerated; 64^6 -> 11,919,241,152 of 68,719,476,736;
   shells sum to L^d for all 64 (L, d), = enumeration for L <= 9; use_skill: 111, 11919241152, [0, -1, 2];
   the manifest holds igor_physarum_direction_v29.py with the sha256 of the recovered V29 file.
3. WHERE THE COST SAVINGS COME FROM (found here, not stated in the packages): the costs are fixed by the case generator.
   period_batch repeats every random base pair (q, m) six times as q + k m with k = 0, 0, 1, 2, -1, 7: compose pays 6 gcd calls per
   base, reuse 5 (the two k = 0 copies coincide), normalize 1 (all six reduce to q mod m). 77 training bases: 462 / 385 / 77, plus the
   3-pair batch 3 / 2 / 2 = 465 / 387 / 79; 107 holdout bases: 642 / 535 / 107, plus 0 + 4 + 50 for the three fixed batches = 696 / 589
   / 161. shell_profile: compose evaluates 2 powers for every width above 1, reuse 1 per width -- for even L exactly half (L against
   L/2), for odd L (L - 1) against (L + 1)/2. The ratios 79/465 and 750/1500 measure the generator and L's parity, not a search.

FALSIFICATION: any assertion failing.
"""
import hashlib
import itertools
import json
import math
import pathlib
import random
import sqlite3
import statistics
import subprocess
import sys
import tempfile
import zipfile
from collections import Counter, deque

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402
from tools.egor_release import ReleaseBlocked, freeze, migrate, package, publish, sha256, verify_manifest  # noqa: E402

N4 = 9 ** 4
OPT = ROOT / "records" / "supplied" / "egor_rsl_optima_v0_1_2026_12_19"
EVO = ROOT / "records" / "supplied" / "egor_rsl_skill_evolution_v0_1_2026_12_19"
V29PY = ROOT / "records" / "supplied" / "egor_v29_physarum_recovery_2026_12_19" / "igor_physarum_direction_v29.py"
PARENT = "706bb7f38e0e4019204a5099cdc8caab1071b16616d4bd78d4dfcf03b00e96dc"
HEAD = "10fa7b4e450adfdce5a25f670f1893dafea66be17a2cade80f2ec45317668788"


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


def digest(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def canon(v):
    return json.dumps(v, sort_keys=True, separators=(",", ":"), allow_nan=False)


# ---- files -------------------------------------------------------------------------------------------------------------
FILES = []
for name, pkg in (("optima", OPT), ("skill_evolution", EVO)):
    listed = {}
    for line in (pkg / "SHA256SUMS.txt").read_text().splitlines():
        h, path = line.split("  ", 1)
        listed[path] = h
    for p in sorted(x for x in pkg.rglob("*") if x.is_file() and "__pycache__" not in x.parts):
        rel = str(p.relative_to(pkg))
        FILES.append((name, rel, p.stat().st_size, sha256(p), listed.get(rel)))

# ---- Skill Evolution: the cases, my own costs, the ledger rebuilt --------------------------------------------------------


def shell_profile(L, d):
    return tuple(max(L - 2 * k, 0) ** d - max(L - 2 * k - 2, 0) ** d for k in range((L + 1) // 2))


def cases(seed):
    rng = random.Random(seed)
    shell_train = [(L, d) for L in range(12, 49, 4) for d in range(2, 7)]
    shell_hold = [(L, d) for L in (1, 2, 3, 5, 7, 11, 17, 31, 64, 127, 128) for d in (1, 3, 7, 12)]

    def batch(n):
        base = [(rng.randrange(-300, 300), rng.randrange(1, 600)) for _ in range(n)]
        return tuple((q_ + k * m, m) for q_, m in base for k in (0, 0, 1, 2, -1, 7))
    period_train = [batch(n) for n in (10, 15, 22, 30)] + [((1, 12), (4, 12), (1, 12))]
    period_hold = [batch(n) for n in (7, 19, 31, 50)] + [(), ((0, 1), (-3, 333), (3, 333), (666, 333)),
                                                        tuple((q_, 101) for q_ in range(50))]
    return {"shell_profile": (shell_train, shell_hold), "period_batch": (period_train, period_hold)}


def oracle(task, x):
    if task == "shell_profile":
        return shell_profile(*x)
    return tuple(m // math.gcd(q_, m) for q_, m in x)


def run_mode(task, mode, x):
    if task == "shell_profile":
        L, d = x
        widths = list(range(L, 0, -2))
        if mode == "compose":
            return oracle(task, x), 2 * sum(w > 1 for w in widths)
        if mode == "reuse":
            return oracle(task, x), len(widths)
        return tuple(2 * d * w ** (d - 1) for w in widths), 0
    if mode == "compose":
        return oracle(task, x), len(x)
    if mode == "reuse":
        return oracle(task, x), len(set(x))
    if mode == "normalize":
        return oracle(task, x), len({(q_ % m, m) for q_, m in x})
    first = {}
    for q_, m in x:
        first.setdefault(m, m // math.gcd(q_, m))
    return tuple(first[m] for q_, m in x), len(first)


MODES = {"shell_profile": ("compose", "reuse", "double_count"), "period_batch": ("compose", "reuse", "normalize", "bad_cache")}
DATA = cases(20261219)
COST = []
for task, modes in MODES.items():
    for split, inputs in zip(("train", "hold"), DATA[task]):
        for i, x in enumerate(inputs):
            for mode in modes:
                y, c = run_mode(task, mode, x)
                COST.append((task, split, i, mode, int(y == oracle(task, x)), c))


def evaluate(task, mode, inputs):
    outs, cost = [], 0
    for x in inputs:
        y, c = run_mode(task, mode, x)
        if y != oracle(task, x):
            return {"pass": False, "witness": repr(x)[:1000], "observed": repr(y)[:300], "expected": repr(oracle(task, x))[:300]}
        outs.append(y)
        cost += c
    return {"pass": True, "cases": len(inputs), "cost": cost, "outputs_sha256": digest(outs)}


SCOPE = "finite verification; cost is exponent evaluations or gcd calls, not global runtime optimality"
built = []


def append(event):
    row = {"seq": len(built) + 1, "prev": built[-1]["sha256"] if built else "0" * 64, **event}
    row["sha256"] = digest(row)
    built.append(row)


for task, modes in MODES.items():
    append({"kind": "REQUEST", "task": task, "request_id": "A"})
    append({"kind": "REQUEST", "task": task, "request_id": "B"})
    train, hold = DATA[task]
    active = None
    for mode in modes:
        tr = evaluate(task, mode, train)
        ho = evaluate(task, mode, hold) if tr["pass"] else None
        promote = tr["pass"] and ho["pass"] and (active is None or (tr["cost"] < active["training"]["cost"]
                                                                   and ho["cost"] <= active["holdout"]["cost"]))
        kind = "PROMOTE" if promote else "QUARANTINE" if not tr["pass"] or not ho["pass"] else "NO_GAIN"
        append({"kind": kind, "task": task, "mode": mode, "parent": active["sha256"] if active else PARENT,
                "generation": active["generation"] + 1 if active else 1, "training": tr, "holdout": ho,
                "scope": SCOPE, "source_sha256": PARENT})
        if promote:
            active = built[-1]

run1 = EVO / "run_001"
stored = [json.loads(p.read_text()) for p in sorted((run1 / "ledger").glob("*.json"))]
routing = json.loads((run1 / "routing.json").read_text())

# ---- OPTIMA: receipt, inputs from the seed, my own oracles --------------------------------------------------------------
orc = json.loads((OPT / "run_002" / "receipt.json").read_text())


def bfs_dist(L, d, blocks, goal, starts):
    free = set(itertools.product(range(L), repeat=d)) - set(blocks)
    dist = {goal: 0}
    dq = deque([goal])
    while dq:
        p = dq.popleft()
        for i in range(d):
            for s in (-1, 1):
                v = p[:i] + (p[i] + s,) + p[i + 1:]
                if v in free and v not in dist:
                    dist[v] = dist[p] + 1
                    dq.append(v)
    return tuple(dist.get(s, -1) for s in starts)


def optima_inputs(seed):
    r = random.Random(seed)
    train_p = tuple((r.randrange(1, 90), m) for m in range(50, 350, 7))
    hold_p = tuple((r.randrange(1, 400), m) for m in range(351, 1300, 23)) + ((0, 37), (37, 37), (-3, 333), (3, 1))
    train_s = tuple((L, d) for d in range(2, 5) for L in (4, 6, 8, 10))
    hold_s = tuple((L, d) for d in range(1, 6) for L in (2, 3, 5, 7))

    def mazes(split):
        out = []
        for d in (2, 3, 4):
            L = 6 if d < 4 else 4
            cells = list(itertools.product(range(L), repeat=d))
            goal = (L // 2,) * d
            for dens in ((.12, .25) if split == "train" else (.05, .40)):
                blocks = tuple(p for p in cells if p != goal and r.random() < dens)
                free = sorted(set(cells) - set(blocks))
                out.append((L, d, blocks, goal, tuple(r.sample(free, min(24, len(free))))))
        if split == "holdout":
            out.append((3, 2, ((1, 0), (1, 1), (1, 2)), (0, 0), ((0, 0), (2, 2), (0, 2))))
        return tuple(out)
    return [(train_p, hold_p), (train_s, hold_s), (mazes("train"), mazes("holdout"))]


SOLVE = [lambda x: x[1] // math.gcd(x[1], x[0]), lambda x: x[0] ** x[1] - (x[0] - 2) ** x[1], lambda x: bfs_dist(*x)]
OIN = []
for e, (tr, ho), f in zip(orc["tasks"], optima_inputs(orc["seed"]), SOLVE):
    for split, inputs in (("train", tr), ("holdout", ho)):
        for i, x in enumerate(inputs):
            OIN.append((e["task"], split, i, canon(x), canon(f(x))))
OCAND = [(e["task"], c["method"], c["generation"], int(c["train_pass"]), c["train_matches"], c.get("train_median_ns"))
         for e in orc["tasks"] for c in e["candidates"]]
OHOLD = [(e["task"], i + 1, b, w) for e in orc["tasks"] for i, (b, w) in enumerate(zip(e["holdout_base_ns"], e["holdout_candidate_ns"]))]
ROUT = [(task, mode, i + 1, ns) for task, pol in routing["policies"].items() for mode, s in pol["paired_samples_ns"].items()
        for i, ns in enumerate(s)]
MANIFEST = sorted(orc["core_sha256_manifest"].items())

# ---- mathematics tables ----------------------------------------------------------------------------------------------------
CENSUS = []
for L in range(2, 65):
    for d in range(1, 7):
        enum = (sum(any(v in (0, L - 1) for v in p) for p in itertools.product(range(L), repeat=d))
                if L ** d <= 20000 else None)
        CENSUS.append((L, d, L ** d, (L - 2) ** d, L ** d - (L - 2) ** d,
                       sum(math.comb(d, k) * 2 ** k * (L - 2) ** (d - k) for k in range(1, d + 1)),
                       2 * sum(L ** (d - 1 - k) * (L - 2) ** k for k in range(d)), enum))
SHELL = []
for L in range(1, 17):
    for d in range(1, 5):
        cnt = Counter(min(min(v, L - 1 - v) for v in p) for p in itertools.product(range(L), repeat=d)) if L <= 9 else None
        for k, c in enumerate(shell_profile(L, d)):
            SHELL.append((L, d, k, c, cnt[k] if cnt is not None else None))

# ---- both packages run as given ----------------------------------------------------------------------------------------------
LAUNCH = ("import runpy, sys; d, s = sys.argv[1], sys.argv[2]; sys.path.insert(0, d); sys.argv = sys.argv[2:]; "
          "runpy.run_path(d + '/' + s, run_name='__main__')")


def run(pkg, script, *args):
    return subprocess.run([sys.executable, "-I", "-B", "-c", LAUNCH, str(pkg), script, *args], capture_output=True,
                          text=True, timeout=600, check=True).stdout


def fresh_run():
    out = []
    with tempfile.TemporaryDirectory() as TD:
        td = pathlib.Path(TD)
        run(EVO, "evolve.py", "--out", str(td / "evo"), "--seed", "20261219")
        rows = [json.loads(p.read_text()) for p in sorted((td / "evo" / "ledger").glob("*.json"))]
        out.append(("skill_evolution", "ledger_head", json.loads((td / "evo" / "receipt.json").read_text())["ledger_head"]))
        run(EVO, "route_skill.py", str(td / "evo"), "--calibrate")
        for task, pol in json.loads((td / "evo" / "routing.json").read_text())["policies"].items():
            out.append(("skill_evolution", "primitive_calls/" + task, pol["primitive_calls"]))
        run(OPT, "optima.py", "--out", str(td / "opt"))
        for e in json.loads((td / "opt" / "receipt.json").read_text())["tasks"]:
            for k in ("selected", "promoted", "train_input_sha256", "holdout_input_sha256", "oracle_output_sha256"):
                out.append(("optima", k + "/" + e["task"], str(e[k])))
        out.append(("optima", "use_skill", canon([x["result"] for x in json.loads(run(OPT, "use_skill.py", str(OPT / "run_002")))])))
    return out, rows


# OPTIMA selects by measured time (fastest training median) and promotes only when the candidate is >= 5% faster in all nine holdout
# pairs. On a loaded machine one run can flip such a decision: on 2026-12-20 a run beside four other jobs on four cores changed one
# OPTIMA timing item. So up to three fresh runs: every run must give the same untimed items (ledger head, case and oracle hashes,
# use_skill); the timed items (selected, promoted, and the routing choice) must equal the record in one of them, which is kept.
TIMED = {"primitive_calls/" + t: p["primitive_calls"] for t, p in routing["policies"].items()}
TIMED.update({k + "/" + e["task"]: str(e[k]) for e in orc["tasks"] for k in ("selected", "promoted")})
UNTIMED = None
for ATTEMPT in range(1, 4):
    FRESH, fresh_rows = fresh_run()
    got = {i: v for _, i, v in FRESH}
    assert set(TIMED) <= set(got)
    untimed = {i: v for i, v in got.items() if i not in TIMED}
    assert UNTIMED is None or untimed == UNTIMED, "untimed items changed between fresh runs"
    UNTIMED = untimed
    if {i: got[i] for i in TIMED} == TIMED:
        break
else:
    raise AssertionError("no fresh run in three reproduced the recorded timing decisions")

LEDGER = [(s["seq"], s["kind"], s["task"], s.get("mode"), s.get("generation"),
           (s.get("training") or {}).get("cost"), (s.get("holdout") or {}).get("cost"), s["prev"], s["sha256"],
           canon({k: v for k, v in s.items() if k != "sha256"}), b["sha256"], f["sha256"])
          for s, b, f in zip(stored, built, fresh_rows)]
assert len(stored) == len(built) == len(fresh_rows) == 11

with tempfile.TemporaryDirectory() as TD:
    td = pathlib.Path(TD)
    live = td / "egor.sqlite"
    e = Engine(live)
    e.plant(1)
    assert e.run(N4 - 1) == N4 - 1
    e.db.commit()
    e.close()
    T, I, R = "TEXT", "INTEGER", "REAL"
    TB = [("rsl_files", [("package", T), ("path", T), ("bytes", I), ("sha256", T), ("listed", T)], FILES),
          ("rsl_ledger", [("seq", "INTEGER PRIMARY KEY"), ("kind", T), ("task", T), ("mode", T), ("generation", I), ("train_cost", I),
                          ("hold_cost", I), ("prev", T), ("sha256", T), ("body", T), ("rebuilt_sha256", T), ("fresh_sha256", T)], LEDGER),
          ("rsl_cost", [("task", T), ("split", T), ("idx", I), ("mode", T), ("ok", I), ("cost", I)], COST),
          ("rsl_routing", [("task", T), ("mode", T), ("pair", I), ("ns", R)], ROUT),
          ("optima_candidates", [("task", T), ("method", T), ("generation", I), ("train_pass", I), ("train_matches", I),
                                 ("median_ns", R)], OCAND),
          ("optima_holdout", [("task", T), ("pair", I), ("base_ns", R), ("cand_ns", R)], OHOLD),
          ("optima_inputs", [("task", T), ("split", T), ("idx", I), ("input", T), ("oracle", T)], OIN),
          ("rsl_census", [("L", I), ("d", I), ("total", I), ("interior", I), ("boundary", I), ("strata", I), ("factored", I),
                          ("enumerated", I)], CENSUS),
          ("rsl_shell", [("L", I), ("d", I), ("k", I), ("count", I), ("enumerated", I)], SHELL),
          ("rsl_fresh", [("package", T), ("item", T), ("value", T)], FRESH),
          ("rsl_manifest", [("path", "TEXT PRIMARY KEY"), ("sha256", T)], MANIFEST)]
    db, checked, files = release(live, td, TB, "EGOR_RSL")
    CHECKED = checked
    assert checked == (18, 4, 45921), checked
    assert files == ["egor.sqlite", "optima_candidates.csv", "optima_holdout.csv", "optima_inputs.csv", "rsl_census.csv",
                     "rsl_cost.csv", "rsl_files.csv", "rsl_fresh.csv", "rsl_ledger.csv", "rsl_manifest.csv", "rsl_routing.csv",
                     "rsl_shell.csv"], files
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
    assert q(db, "SELECT package, count(*) FROM rsl_files GROUP BY package ORDER BY package") == [("optima", 7), ("skill_evolution", 18)]
    assert q(db, "SELECT count(*) FROM rsl_files WHERE path != 'SHA256SUMS.txt' AND (listed IS NULL OR listed != sha256)") == [(0,)]
    assert q(db, """SELECT a.sha256 FROM rsl_files a JOIN rsl_files b ON a.sha256 = b.sha256
                    WHERE a.path = 'optima.py' AND b.path = 'optima_parent.py'""") == [(PARENT,)]

    # ---- the ledger ----
    L = q(db, "SELECT seq, prev, sha256, body, rebuilt_sha256, fresh_sha256 FROM rsl_ledger ORDER BY seq")
    fold = "0" * 64
    for seq, prev, h, body, rb, fr in L:
        assert prev == fold and hashlib.sha256(body.encode()).hexdigest() == h == rb == fr
        fold = h
    assert fold == HEAD == routing["ledger_head"]
    assert q(db, "SELECT value FROM rsl_fresh WHERE item = 'ledger_head'") == [(HEAD,)]
    assert q(db, "SELECT kind, count(*) FROM rsl_ledger GROUP BY kind ORDER BY kind") == [("PROMOTE", 5), ("QUARANTINE", 2), ("REQUEST", 4)]
    assert q(db, "SELECT task, mode, train_cost, hold_cost FROM rsl_ledger WHERE kind = 'PROMOTE' ORDER BY seq") == [
        ("shell_profile", "compose", 1500, 1552), ("shell_profile", "reuse", 750, 808), ("period_batch", "compose", 465, 696),
        ("period_batch", "reuse", 387, 589), ("period_batch", "normalize", 79, 161)]

    # ---- costs from the cases ----
    SUMS = {(t, m, s): c for t, m, s, c in q(db, "SELECT task, mode, split, sum(cost) FROM rsl_cost GROUP BY task, mode, split")}
    assert [SUMS[("shell_profile", m, s)] for m in ("compose", "reuse") for s in ("train", "hold")] == [1500, 1552, 750, 808]
    assert [SUMS[("period_batch", m, s)] for m in ("compose", "reuse", "normalize") for s in ("train", "hold")] == [465, 696, 387, 589, 79, 161]
    assert q(db, "SELECT min(idx) FROM rsl_cost WHERE mode = 'double_count' AND split = 'train' AND ok = 0") == [(0,)]
    assert q(db, "SELECT min(idx) FROM rsl_cost WHERE mode = 'bad_cache' AND split = 'train' AND ok = 0") == [(4,)]
    assert DATA["shell_profile"][0][0] == (12, 2) and DATA["period_batch"][0][4] == ((1, 12), (4, 12), (1, 12))
    CHEAP = dict(q(db, """SELECT task, mode FROM (SELECT task, mode, sum(cost) AS c FROM rsl_cost WHERE split = 'train' GROUP BY task, mode
                          HAVING min(ok) = 1) GROUP BY task HAVING c = min(c)"""))
    assert CHEAP == {"shell_profile": "reuse", "period_batch": "normalize"}
    assert {t: p["primitive_calls"] for t, p in routing["policies"].items()} == CHEAP
    assert dict((i.split("/")[1], v) for i, v in q(db, "SELECT item, value FROM rsl_fresh WHERE item LIKE 'primitive_calls/%'")) == CHEAP
    # where the savings come from: the generator's six copies per base pair, and L's parity
    for batches, bases in ((DATA["period_batch"][0], (10, 15, 22, 30)), (DATA["period_batch"][1], (7, 19, 31, 50))):
        for bt, nb in zip(batches, bases):
            assert len(bt) == 6 * nb and len(set(bt)) == 5 * nb and len({(a % m, m) for a, m in bt}) == nb
    assert (6 * 77 + 3, 5 * 77 + 2, 77 + 2) == (465, 387, 79) and (6 * 107 + 54, 5 * 107 + 54, 107 + 54) == (696, 589, 161)
    assert q(db, """SELECT count(*) FROM rsl_cost a JOIN rsl_cost b ON a.task = b.task AND a.split = b.split AND a.idx = b.idx
                    WHERE a.task = 'shell_profile' AND a.mode = 'compose' AND b.mode = 'reuse' AND a.split = 'train'
                    AND a.cost != 2 * b.cost""") == [(0,)]                                   # every training L is even
    SH = [(Ls, c, r) for (Ls, _), (c, r) in zip(DATA["shell_profile"][1],
          q(db, """SELECT a.cost, b.cost FROM rsl_cost a JOIN rsl_cost b ON a.split = b.split AND a.idx = b.idx AND a.task = b.task
                   WHERE a.task = 'shell_profile' AND a.split = 'hold' AND a.mode = 'compose' AND b.mode = 'reuse' ORDER BY a.idx"""))]
    assert all(c == (Ls if Ls % 2 == 0 else Ls - 1) and r == (Ls + 1) // 2 for Ls, c, r in SH)

    # ---- latency route from the paired samples ----
    S = {}
    for t, m, pair, ns in q(db, "SELECT task, mode, pair, ns FROM rsl_routing ORDER BY pair"):
        S.setdefault((t, m), []).append(ns)
    assert all(r <= 0.95 * c for r, c in zip(S[("shell_profile", "reuse")], S[("shell_profile", "compose")]))
    assert not any(r <= 0.95 * c for r, c in zip(S[("period_batch", "reuse")], S[("period_batch", "compose")]))
    assert [i + 1 for i, (r, c) in enumerate(zip(S[("period_batch", "normalize")], S[("period_batch", "compose")])) if r < c] == [5, 6]
    assert {t: p["latency"] for t, p in routing["policies"].items()} == {"shell_profile": "reuse", "period_batch": "compose"}

    # ---- OPTIMA ----
    assert q(db, "SELECT count(*), sum(1 - train_pass) FROM optima_candidates") == [(16, 3)]
    SEL = dict(q(db, """SELECT task, method FROM optima_candidates WHERE train_pass = 1 GROUP BY task HAVING median_ns = min(median_ns)"""))
    assert SEL == {e["task"]: e["selected"] for e in orc["tasks"]}
    assert q(db, "SELECT task, count(*), sum(cand_ns <= 0.95 * base_ns) FROM optima_holdout GROUP BY task ORDER BY task") == [
        ("MICROMOUSE boundary census", 9, 9), ("MICROMOUSE multi-start flood", 9, 9), ("SPORE transfer period", 9, 9)]
    for e in orc["tasks"]:
        for split, key in (("train", "train_input_sha256"), ("holdout", "holdout_input_sha256")):
            rows = q(db, "SELECT input, oracle FROM optima_inputs WHERE task = ? AND split = ? ORDER BY idx", (e["task"], split))
            assert hashlib.sha256(("[" + ",".join(i for i, _ in rows) + "]").encode()).hexdigest() == e[key]
            if split == "holdout":
                assert hashlib.sha256(("[" + ",".join(o for _, o in rows) + "]").encode()).hexdigest() == e["oracle_output_sha256"]
        FR = dict(q(db, "SELECT item, value FROM rsl_fresh WHERE item LIKE ?", ("%/" + e["task"],)))
        assert FR == {k + "/" + e["task"]: str(e[k]) for k in ("selected", "promoted", "train_input_sha256", "holdout_input_sha256",
                                                                "oracle_output_sha256")}
    assert q(db, "SELECT count(*) FROM optima_inputs") == [(134,)]
    assert q(db, "SELECT value FROM rsl_fresh WHERE item = 'use_skill'") == [("[111,11919241152,[0,-1,2]]",)]

    # ---- census and shells ----
    assert q(db, "SELECT count(*), sum(boundary = strata AND strata = factored AND boundary = total - interior) FROM rsl_census") == [(378, 378)]
    assert q(db, "SELECT count(*), sum(enumerated = boundary) FROM rsl_census WHERE enumerated IS NOT NULL") == q(
        db, "SELECT count(*), count(*) FROM rsl_census WHERE enumerated IS NOT NULL")
    assert q(db, "SELECT boundary, total FROM rsl_census WHERE L = 64 AND d = 6") == [(11919241152, 68719476736)]
    TOT = q(db, "SELECT L, d, sum(count) FROM rsl_shell GROUP BY L, d")
    assert len(TOT) == 64 and all(s == Ls ** d for Ls, d, s in TOT)
    assert q(db, "SELECT count(*), sum(enumerated = count) FROM rsl_shell WHERE enumerated IS NOT NULL") == [(100, 100)]
    assert [c for (c,) in q(db, "SELECT count FROM rsl_shell WHERE L = 16 AND d = 4 ORDER BY k")] == [27120, 17680, 10736, 5904, 2800, 1040, 240, 16]

    # ---- the manifest and the recovered V29 file ----
    assert q(db, "SELECT count(*) FROM rsl_manifest") == [(123,)]
    assert q(db, "SELECT sha256 FROM rsl_manifest WHERE path = 'egor_v29_project/igor_physarum_direction_v29.py'") == [(sha256(V29PY),)]

print("EGOR_RSL released (checked %s): ledger 11 rows = rebuilt = fresh run, head 10fa7b4e...; costs 1500/750 1552/808, "
      "465/387/79 696/589/161 from the cases; cheapest correct = reuse, normalize; OPTIMA selections, promotions and input hashes "
      "from the tables; census 378/378, shells 64/64; the savings come from the generator (6 : 5 : 1 per base) and L's parity" % (CHECKED,))
print("fresh runs used: %d of at most 3 (timing decisions re-measured only when a loaded machine flipped one)" % ATTEMPT)
