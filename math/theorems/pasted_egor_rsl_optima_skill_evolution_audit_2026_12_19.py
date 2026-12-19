"""EGOR RSL OPTIMA v0.1 and Skill Evolution v0.1 (uploaded 2026-12-19) -- audited, rebuilt and re-run.

Sources, kept byte for byte (each folder's SHA256SUMS.txt matches):
  records/supplied/egor_rsl_optima_v0_1_2026_12_19/            README, optima.py, use_skill.py, run_002/
  records/supplied/egor_rsl_skill_evolution_v0_1_2026_12_19/   README, evolve.py, route_skill.py, optima_parent.py, run_001/
Earlier: records/pasted_egor_skill_routing_as_given_2026_12_19.json (audited in
math/theorems/pasted_egor_skill_routing_audit_2026_12_19.py) is byte-identical to run_001/routing.json.

Every number in both READMEs and receipts is right:
  periods: the least p >= 1 with m | qp is m / gcd(m, q) = the number of distinct residues iq mod m (m <= 60, |q| <= 60);
    gcd(q + km, m) = gcd(q, m), so caching by (q mod m, m) keeps every output and caching by m alone does not
    (the quarantined witness ((1,12),(4,12),(1,12)) gives (12,12,12) for (12,3,12));
  boundary census: L^d - (L-2)^d = sum_{k=1}^{d} C(d,k) 2^k (L-2)^(d-k) = 2 sum_{k<d} L^(d-1-k) (L-2)^k for L = 2..128,
    d = 1..12; 64^6 - 62^6 = 11,919,241,152 of 64^6 = 68,719,476,736;
  shell profile: the cells at depth k number max(L-2k,0)^d - max(L-2k-2,0)^d (direct count, L <= 9, d <= 4) and the
    depths sum to L^d; (16,4) -> 27120 17680 10736 5904 2800 1040 240 16, total 65536;
  flood example: 3x3 with the middle row blocked, goal (0,0) -> starts (0,0) (2,2) (0,2) at 0, -1, 2;
  costs, rebuilt here from the case generator and my own oracles: shell 1500 -> 750 (train), 1552 -> 808 (holdout);
    period 465 -> 387 -> 79 (train), 696 -> 589 -> 161 (holdout); all 11 ledger rows rebuilt byte for byte, head
    10fa7b4e...; 5 PROMOTE (2 first versions + 3 descendants), 2 QUARANTINE, 4 REQUEST; 3268 = 7*4 + 40*81 enumeration
    cases, 51 = 44 + 7 fresh dispatches, 6 malformed inputs;
  the routing record's primitive_calls choices are the last promoted modes: shell_profile -> reuse (750 < 1500),
    period_batch -> normalize (79 < 387 < 465); its case counts 44 and 7 are the holdout sizes at seed 20261219 + 20003;
  OPTIMA: 5 + 5 + 6 = 16 candidates, 3 deliberate faults quarantined (ignore-walls matches 3 of 6 training mazes), the
    selected method promoted in all three tasks because the candidate took <= 95% of the baseline in each of the nine
    holdout pairs; speedups 274.68 / 2255.59 / 10.73 = median(base) / median(candidate); the three-row hash chain ends
    abdc474c...; skills.json receipt hashes are the canonical-JSON SHA-256 of each task record; train/holdout input hashes
    and the holdout oracle-output hash are reproduced from the seed with my own BFS and closed forms;
  the period cache is slower on the timing workload (normalize 314180.5 ns vs compose 276589.8 ns), as the README says.

Run as given (both stdlib-only, in a temporary directory): evolve.py --seed 20261219 writes the same 11 ledger files byte for
byte and the same head; route_skill.py --calibrate on that run picks shell_profile -> reuse / reuse and period_batch ->
compose / normalize (latency / primitive_calls), the same as run_001; optima.py --seed 20261219 selects and promotes the same
three methods with the same input and oracle hashes; use_skill.py on run_002 returns 111, 11919241152, [0, -1, 2].
Timings differ run to run, as both READMEs say; no assertion here rests on a timing.

OPTIMA's core manifest (run_002/receipt.json) hashes 123 files of the owner's egor_v29_project, including
igor_physarum_direction_v29.py = fdc4d8a3..., the file recovered the same day (pasted_egor_v29_recovery_audit_2026_12_19.py).
"""
import hashlib
import itertools
import json
import math
import random
import statistics
import subprocess
import sys
import tempfile
from collections import Counter, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OPT = ROOT / "records" / "supplied" / "egor_rsl_optima_v0_1_2026_12_19"
EVO = ROOT / "records" / "supplied" / "egor_rsl_skill_evolution_v0_1_2026_12_19"
PASTED_ROUTING = ROOT / "records" / "pasted_egor_skill_routing_as_given_2026_12_19.json"


def digest(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---- files ---------------------------------------------------------------------------------------------------------------
for pkg in (OPT, EVO):
    listed = {}
    for line in (pkg / "SHA256SUMS.txt").read_text().splitlines():
        h, name = line.split("  ", 1)
        listed[name] = h
        assert sha(pkg / name) == h, (pkg.name, name)
    on_disk = {str(p.relative_to(pkg)) for p in pkg.rglob("*") if p.is_file() and "__pycache__" not in p.parts} - {"SHA256SUMS.txt"}
    assert on_disk == set(listed), pkg.name
PARENT = "706bb7f38e0e4019204a5099cdc8caab1071b16616d4bd78d4dfcf03b00e96dc"
assert sha(OPT / "optima.py") == sha(EVO / "optima_parent.py") == PARENT
assert (EVO / "run_001" / "routing.json").read_bytes() == PASTED_ROUTING.read_bytes()

# ---- mathematics ---------------------------------------------------------------------------------------------------------
for m in range(1, 61):
    for q in range(-60, 61):
        p = m // math.gcd(m, q)
        assert p == min(i for i in range(1, m + 1) if (i * q) % m == 0) == len({(i * q) % m for i in range(m)})
        for k in (-3, 1, 7):
            assert math.gcd(q + k * m, m) == math.gcd(q, m)
for L in range(2, 129):
    for d in range(1, 13):
        b = L ** d - (L - 2) ** d
        assert b == sum(math.comb(d, k) * 2 ** k * (L - 2) ** (d - k) for k in range(1, d + 1))
        assert b == 2 * sum(L ** (d - 1 - k) * (L - 2) ** k for k in range(d))
assert 64 ** 6 - 62 ** 6 == 11919241152 and 64 ** 6 == 68719476736
for L in range(2, 8):
    for d in range(1, 4):
        assert sum(any(v in (0, L - 1) for v in p) for p in itertools.product(range(L), repeat=d)) == L ** d - (L - 2) ** d


def shell_profile(L, d):
    return tuple(max(L - 2 * k, 0) ** d - max(L - 2 * k - 2, 0) ** d for k in range((L + 1) // 2))


for L in range(1, 10):
    for d in range(1, 5):
        c = Counter(min(min(v, L - 1 - v) for v in p) for p in itertools.product(range(L), repeat=d))
        assert tuple(c[k] for k in range((L + 1) // 2)) == shell_profile(L, d) and sum(shell_profile(L, d)) == L ** d
assert shell_profile(16, 4) == (27120, 17680, 10736, 5904, 2800, 1040, 240, 16) and sum(shell_profile(16, 4)) == 65536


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


assert bfs_dist(3, 2, ((1, 0), (1, 1), (1, 2)), (0, 0), ((0, 0), (2, 2), (0, 2))) == (0, -1, 2)

# ---- Skill Evolution: ledger chain and an independent rebuild -------------------------------------------------------------
run1 = EVO / "run_001"
rows = [json.loads(p.read_text()) for p in sorted((run1 / "ledger").glob("*.json"))]
prev = "0" * 64
for i, r in enumerate(rows, 1):
    assert r["seq"] == i and r["prev"] == prev
    assert digest({k: v for k, v in r.items() if k != "sha256"}) == r["sha256"]
    prev = r["sha256"]
HEAD = "10fa7b4e450adfdce5a25f670f1893dafea66be17a2cade80f2ec45317668788"
receipt = json.loads((run1 / "receipt.json").read_text())
routing = json.loads((run1 / "routing.json").read_text())
assert prev == HEAD == receipt["ledger_head"] == routing["ledger_head"]
assert receipt["source_sha256"] == sha(EVO / "evolve.py") and receipt["parent_sha256"] == PARENT


def cases(seed):                        # the generator of evolve.py, written out again
    rng = random.Random(seed)
    shell_train = [(L, d) for L in range(12, 49, 4) for d in range(2, 7)]
    shell_hold = [(L, d) for L in (1, 2, 3, 5, 7, 11, 17, 31, 64, 127, 128) for d in (1, 3, 7, 12)]

    def batch(n):
        base = [(rng.randrange(-300, 300), rng.randrange(1, 600)) for _ in range(n)]
        return tuple((q + k * m, m) for q, m in base for k in (0, 0, 1, 2, -1, 7))
    period_train = [batch(n) for n in (10, 15, 22, 30)] + [((1, 12), (4, 12), (1, 12))]
    period_hold = [batch(n) for n in (7, 19, 31, 50)] + [(), ((0, 1), (-3, 333), (3, 333), (666, 333)),
                                                        tuple((q, 101) for q in range(50))]
    return {"shell_profile": (shell_train, shell_hold), "period_batch": (period_train, period_hold)}


def oracle(task, x):
    if task == "shell_profile":
        return shell_profile(*x)
    return tuple(m // math.gcd(q, m) for q, m in x)


def run_mode(task, mode, x):
    """(output, primitive count) with my own arithmetic; counts as the README defines them."""
    if task == "shell_profile":
        L, d = x
        widths = list(range(L, 0, -2))
        if mode == "compose":
            return oracle(task, x), 2 * sum(w > 1 for w in widths)
        if mode == "reuse":
            return oracle(task, x), len(widths)
        return tuple(2 * d * w ** (d - 1) for w in widths), 0                       # double_count
    if mode == "compose":
        return oracle(task, x), len(x)
    if mode == "reuse":
        return oracle(task, x), len(set(x))
    if mode == "normalize":
        return oracle(task, x), len({(q % m, m) for q, m in x})
    first = {}                                                                         # bad_cache: keyed by m
    for q, m in x:
        first.setdefault(m, m // math.gcd(q, m))
    return tuple(first[m] for q, m in x), len(first)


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
data = cases(20261219)
built = []


def append(event):
    row = {"seq": len(built) + 1, "prev": built[-1]["sha256"] if built else "0" * 64, **event}
    row["sha256"] = digest(row)
    built.append(row)


costs = {}
for task, modes in (("shell_profile", ("compose", "reuse", "double_count")),
                    ("period_batch", ("compose", "reuse", "normalize", "bad_cache"))):
    append({"kind": "REQUEST", "task": task, "request_id": "A"})
    append({"kind": "REQUEST", "task": task, "request_id": "B"})
    train, hold = data[task]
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
        if tr["pass"]:
            costs[(task, mode)] = (tr["cost"], ho["cost"])
        if promote:
            active = built[-1]
assert built == rows
for r, p in zip(built, sorted((run1 / "ledger").glob("*.json"))):
    assert json.dumps(r, indent=2) + "\n" == p.read_text()                         # byte for byte
assert costs == {("shell_profile", "compose"): (1500, 1552), ("shell_profile", "reuse"): (750, 808),
                 ("period_batch", "compose"): (465, 696), ("period_batch", "reuse"): (387, 589),
                 ("period_batch", "normalize"): (79, 161)}
assert Counter(r["kind"] for r in rows) == Counter(receipt["events"]) == Counter({"PROMOTE": 5, "REQUEST": 4, "QUARANTINE": 2})
assert rows[4]["training"]["observed"] == "(48, 40, 32, 24, 16, 8)" and rows[4]["training"]["expected"] == "(44, 36, 28, 20, 12, 4)"
assert rows[10]["training"]["observed"] == "(12, 12, 12)" and rows[10]["training"]["expected"] == "(12, 3, 12)"
t = receipt["tasks"]
assert (t["shell_profile"]["generations"], t["period_batch"]["generations"]) == (2, 3)
assert (t["shell_profile"]["train_cases"], t["shell_profile"]["holdout_cases"]) == (50, 44)
assert (t["period_batch"]["train_cases"], t["period_batch"]["holdout_cases"]) == (5, 7)
assert (t["shell_profile"]["train_cost_initial"], t["shell_profile"]["train_cost_final"]) == (1500, 750)
assert (t["period_batch"]["holdout_cost_initial"], t["period_batch"]["holdout_cost_final"]) == (696, 161)
assert t["period_batch"]["holdout_raw_ns_final"] > t["period_batch"]["holdout_raw_ns_initial"]
assert receipt["fresh_dispatches"] == 44 + 7 == 51
assert receipt["independent_enumeration_cases"] == 7 * 4 + 40 * 81 == 3268
assert receipt["malformed_rejected"] == 6 and receipt["tamper_detected"] is True
for task in ("shell_profile", "period_batch"):
    promoted = [r["mode"] for r in rows if r["kind"] == "PROMOTE" and r["task"] == task]
    assert routing["policies"][task]["primitive_calls"] == promoted[-1]
    assert routing["policies"][task]["cases"] == len(cases(routing["seed"])[task][1])
assert routing["seed"] == 20261219 + 20003
assert (routing["policies"]["shell_profile"]["primitive_calls"], routing["policies"]["period_batch"]["primitive_calls"]) == ("reuse", "normalize")
assert [oracle("period_batch", ((3, 333), (336, 333), (0, 37), (7, 37)))] == [(111, 111, 1, 37)]

# ---- OPTIMA receipt ------------------------------------------------------------------------------------------------------
orc = json.loads((OPT / "run_002" / "receipt.json").read_text())
chain = "0" * 64
for e, led in zip(orc["tasks"], orc["ledger"]):
    assert led["previous"] == chain and led["result"] == e
    chain = digest({"previous": chain, "result": e})
    assert chain == led["sha256"]
assert chain.startswith("abdc474c")
skills = json.loads((OPT / "run_002" / "skills.json").read_text())
assert [s["receipt_sha256"] for s in skills] == [digest(e) for e in orc["tasks"] if e["promoted"]]
assert sum(len(e["candidates"]) for e in orc["tasks"]) == 16
assert [c["method"] for e in orc["tasks"] for c in e["candidates"] if not c["train_pass"]] == [
    "fault: period off by one", "fault: double-count corners", "fault: ignore walls"]
assert [c["train_matches"] for c in orc["tasks"][2]["candidates"]][-1] == 3
for e in orc["tasks"]:
    ok = [c for c in e["candidates"] if c["train_pass"]]
    assert e["selected"] == min(ok, key=lambda c: c["train_median_ns"])["method"]
    b, w = e["holdout_base_ns"], e["holdout_candidate_ns"]
    assert len(b) == len(w) == 9 and e["promoted"] == all(x <= 0.95 * y for y, x in zip(b, w)) is True
    assert e["speedup"] == statistics.median(b) / statistics.median(w)
    assert e["time_reduction_pct"] == 100 * (1 - statistics.median(w) / statistics.median(b))
assert [round(e["speedup"], 2) for e in orc["tasks"]] == [274.68, 2255.59, 10.73]
assert orc["demo_logical_requests"] == {e["task"]: 2 for e in orc["tasks"]} and orc["optimization_triggers"] == 3
assert orc["accepted_skill_extensions"] == 3 and orc["core_files_checked"] == 123 and orc["core_unchanged"] is True


def optima_inputs(seed):                # the case generator of optima.py, written out again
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


solvers = [lambda x: x[1] // math.gcd(x[1], x[0]), lambda x: x[0] ** x[1] - (x[0] - 2) ** x[1], lambda x: bfs_dist(*x)]
for e, (tr, ho), f in zip(orc["tasks"], optima_inputs(orc["seed"]), solvers):
    assert (len(tr), len(ho)) == (e["train_cases"], e["holdout_cases"])
    assert digest(tr) == e["train_input_sha256"] and digest(ho) == e["holdout_input_sha256"]
    assert digest(tuple(f(x) for x in ho)) == e["oracle_output_sha256"]
assert [(e["train_cases"], e["holdout_cases"]) for e in orc["tasks"]] == [(43, 46), (12, 20), (6, 7)]
reuse = json.loads((OPT / "run_002" / "skill_reuse_receipt.json").read_text())
assert [x["result"] for x in reuse] == [333 // math.gcd(333, 3), 64 ** 6 - 62 ** 6, [0, -1, 2]] == [111, 11919241152, [0, -1, 2]]

# ---- run both packages as given ------------------------------------------------------------------------------------------
LAUNCH = "import runpy, sys; d, s = sys.argv[1], sys.argv[2]; sys.path.insert(0, d); sys.argv = sys.argv[2:]; runpy.run_path(d + '/' + s, run_name='__main__')"


def run(pkg, script, *args):
    return subprocess.run([sys.executable, "-I", "-B", "-c", LAUNCH, str(pkg), script, *args], capture_output=True,
                          text=True, timeout=600, check=True).stdout


with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    run(EVO, "evolve.py", "--out", str(tmp / "evo"), "--seed", "20261219")
    fresh = sorted((tmp / "evo" / "ledger").glob("*.json"))
    assert [p.read_bytes() for p in fresh] == [p.read_bytes() for p in sorted((run1 / "ledger").glob("*.json"))]
    assert json.loads((tmp / "evo" / "receipt.json").read_text())["ledger_head"] == HEAD
    run(EVO, "route_skill.py", str(tmp / "evo"), "--calibrate")
    pol = json.loads((tmp / "evo" / "routing.json").read_text())["policies"]
    assert {k: v["primitive_calls"] for k, v in pol.items()} == {"shell_profile": "reuse", "period_batch": "normalize"}
    # the latency route is a timing measurement; it is reported, not asserted
    lat = {k: v["latency"] for k, v in pol.items()}
    assert json.loads(run(EVO, "route_skill.py", str(run1), "--task", "shell_profile", "--input", "[16,4]")) == list(shell_profile(16, 4))
    assert json.loads(run(EVO, "route_skill.py", str(run1), "--task", "period_batch", "--input",
                          "[[3,333],[336,333],[0,37],[7,37]]", "--objective", "primitive_calls")) == [111, 111, 1, 37]
    run(OPT, "optima.py", "--out", str(tmp / "opt"))
    new = json.loads((tmp / "opt" / "receipt.json").read_text())["tasks"]
    for a, b in zip(orc["tasks"], new):
        for k in ("selected", "promoted", "holdout_pass", "train_input_sha256", "holdout_input_sha256", "oracle_output_sha256"):
            assert a[k] == b[k], (a["task"], k)
        assert [(c["method"], c["train_pass"], c["train_matches"]) for c in a["candidates"]] == \
               [(c["method"], c["train_pass"], c["train_matches"]) for c in b["candidates"]]
    out = json.loads(run(OPT, "use_skill.py", str(OPT / "run_002")))
    assert [x["result"] for x in out] == [111, 11919241152, [0, -1, 2]]

print("RSL OPTIMA + Skill Evolution: ledger rebuilt byte for byte (head 10fa7b4e...), costs 1500/750 1552/808 465/387/79 "
      f"696/589/161, primitive_calls reuse/normalize, both packages re-run as given; latency route this run {lat}")
