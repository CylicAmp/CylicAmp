# CLASS: AUDIT
"""
Pasted report (2026-12-05, from another tool, relayed by the owner): "P04 -- Original package recovered and verified".
The archive's download links are not reachable here and its engine.py is NOT available, so the engine was rebuilt from the
report's own rules (egor_engine.py, tests/test_egor_engine.py: 79 tests) and every number of the report was re-derived two
other ways: a closed form, and a pure-Python simulation with no sqlite and no Engine class.

The report's lines, as pasted (the Calculation column and the acceptance condition are blank in the paste; the READING USED
is in egor_engine.py: operators in = n - 1, normal = n, out = n + 1; accept x > 0, zero goes to the boundary table):
  "starting seed x = 1"                                                              RIGHT  (used)
  "three operators: Pan in, Normal, Pan out"                                          RIGHT  as n - 1, n, n + 1: the three surfaces
                                                                                      of the P03 growth rule, relative (1 - 1/n, 1, 1 + 1/n)
  "Zero is observed and recorded as boundary evidence but is not accepted into the population"
                                                                                      RIGHT  (one boundary row (seed 1, in, 0); no seed 0, no edge to 0)
  "for 100 processed seeds: Pan in 99, Normal 100, Pan out 100 connections, total 299" RIGHT  99 + 100 + 100 = 299 = (N - 1) + N + N
  "The missing connection is the initial pan-in operation: 1-1=0"                     RIGHT  the pan-in of seed 1 is 1 - 1 = 0; the other 99 pan-ins are > 0
  "E(N) = 3N - 1"                                                                     RIGHT  N = 1..60, 100, 400 by actual runs (1..50 in the tests), 1..300 by closed form and simulation
  assert population == 101; assert edges == 299 (e.plant(1); e.run(100))              RIGHT  runs verbatim on the rebuild
  verified table: processed 100, accepted population 101, exact growth transitions 100, surface comparisons 300,
    provenance connections 299, boundary records 1                                    RIGHT  all six
  restart test Pass; immutability tests 2/2                                           RIGHT  for the rebuild (run here: restart 40 + 60 = 100 straight, row for
                                                                                      row; UPDATE, DELETE and REPLACE each refused on all four tables, also from a bare connection to
                                                                                      the file); the archive's own tests are not re-run (MISSING below)
  "the repository's 390 connections vs the original 299"                              390 RIGHT for the engine of commit 9175bca, WRONG for the engine now
                                                                                      (7945294: 440; 78a56d3 and the working file: 515) -- a correction to the handoff
  "explained by different seeds / acceptance / operators"                             RIGHT, each one measured below (seed 246 vs 1; zero accepted vs excluded;
                                                                                      11 calculations vs 3 operators)
  "the original compares zero but excludes it from population"                        RIGHT  the comparison row for result 0 exists, outcome 'boundary', not a seed
  "the repository accepts zero and treats its lower surface as unavailable"           RIGHT  panning_engine accepts 0 once; compare(0) has the one pair '0+', not 3,
                                                                                      so 300 - 2 = 298 comparisons
  "both follow the same reciprocal growth controller"                                 RIGHT  the (N, rate) lists are identical: N = 1..100, rate 1/N

FOUND while building the guards (not in the report):
  1. The counts of the report do not say which rule produced them. Start 1 with x > 0, start 1 with x >= 0 and start 2 with
     x > 0 all give 101, 299, 300, 1 and 99 / 100 / 100 at N = 100. Accepting zero changes the edge count only at N = 1
     (3 against 2); for every N >= 2 zero takes one processing slot and its own lower surface (-1) is the one boundary row. Only the
     table contents differ (boundary row (1, in, 0) against (0, in, -1); seeds 1..101 against 0..100).
  2. 3N - 1 against 3N: E(N) = 3N - [seed 1 has been processed]. From start s >= 2 the seeds run s, s - 1, s + 1, s - 2, ...; seed 1 is
     processed at position 2(s - 1), so E(N) = 3N for N < 2(s - 1) and 3N - 1 from there on. From the repo's seed 246 and N = 100,
     E = 300 (no zero is reached). Accepting every integer gives 3N at every N tested (1, 2, 3, 10, 100): all 3N results are accepted.
  3. The handoff (records/HANDOFF_UNIFIED_2026_12_02.md, "P04 development step", as it read on 2026-12-05) says "390 provenance
     connections with this repo's 13 calculations": the 390 is the pre-rebuild figure (commit 9175bca), the calculation count is
     11 (BASE has 11; inbetween_flow.py has 9, panning adds mod9 and mod333), and 298 of 300 is right.
  4. The rebuilt engine as first committed (7945294) counts the surfaces 245 and 247 as already accepted while the population
     counter stays at 1: at the end its accepted set has 103 members against a population of 101. From the second review (78a56d3)
     `accepted` holds the seeds only (accepted set = population = 101) and the connections are 515.
  5. Found reviewing the rebuild (2026-12-05): its "immutable" guard (UPDATE and DELETE triggers) did not stop INSERT OR REPLACE --
     SQLite deletes the colliding row without firing the DELETE trigger, so one statement rewrote a row of any table while the report's
     two immutability tests (UPDATE, DELETE) still passed. Fixed in egor_engine.py (a BEFORE INSERT collision trigger per table); the
     probes below and tests/test_egor_engine.py::test_replace_is_refused_on_every_table fail without it. A trigger cannot stop
     DROP TRIGGER / DROP TABLE by a connection, or editing the file outside SQLite.

BUILT ON THE REPO:
  The owner's P03 growth rule (owner_growth_rule_100_over_n_built_2026_12_04.py): every growth step of the engine is N -> N + 1 with
    the exact rate 1/N, i.e. g(N) = 100/N %; the product of (1 + 1/N) over the 100 steps is 101 = the population; the three
    surfaces recorded in the comparison rows are exactly (1 - 1/n, 1, 1 + 1/n). That file is re-run here (runpy) so this one fails if it does.
  inbetween_flow.py ("every result is kept and becomes a seed"): with the calculations n - 1, n, n + 1 (n - 1 left out when it is 0), flow([1],
    steps = 100) writes exactly the engine's 299 edges, the same (from, op, to) triples; its 100 new values are the growth steps and its 199 hits are
    the repeat connections. Unpatched, the flow keeps 0 (3 events at step 1: in 0 new, normal 1 hit, out 2 new): it drops nothing, the engine
    sets x = 0 aside as boundary evidence.
  panning_engine.py accept_run (the lead's P04 engine): run for seed [246], holdout 0, budget 10^7: population 101, 100 steps, comparisons 298,
    zero accepted once. Connections are asserted against an independent recount (the calculations' second implementations, no ledger, no
    graph) of whichever accept rule the file implements, and against the committed numbers: 390 at 9175bca, 440 at 7945294, 515 at 78a56d3
    (read with git show; skipped where history is not available, e.g. a shallow clone). The 50-connection step 390 -> 440 sits wholly inside
    accept_run: the 9175bca accept_run run on the 7945294 Panner gives 390 again.
  The equilibrium triple (n - 1, n, n + 1) -> (n, n, n), sum 3n (theorem_435_equilibrium_projection_grid.py): the three results of every seed add to
    3n, so all comparison results add to 3 (1 + ... + N) = 3N(N + 1)/2 = 15150 at N = 100.

MISSING (a check that is blocked):
  engine.py of the archive -- can I get it? It blocks the check that the archive itself gives population 101 and edges 299 under its own
    operators and acceptance condition, and that its own restart and immutability tests are what the table calls "Pass" and "2/2". The
    rebuild fits all seven report numbers, but so do two other readings (finding 1), so the numbers cannot confirm the reading.
  The Calculation column and the acceptance condition of the three-operator table (blank in the paste): the same check; the reading used is stated, not confirmed.

FALSIFICATION: any assertion failing. A rebuilt engine with an operator changed, the acceptance changed to every integer, repeat edges
  dropped or boundary rows dropped fails the report's numbers (tests/test_egor_engine.py); a do-nothing engine fails the report's own two assertions.
"""
import importlib.util
import os
import pathlib
import runpy
import sqlite3
import subprocess
import sys
import tempfile
import types
from collections import deque
from fractions import Fraction as F

ROOT = pathlib.Path(__file__).resolve().parents[2]
OLD_SCRATCH = "/tmp/claude-0/-home-user-CylicAmp/98ad5857-685b-52cf-858d-0ceafb944d3b/scratchpad/old/panning_engine_old.py"
SHA_OLD, SHA_REBUILT, SHA_SECOND = "9175bca", "7945294", "78a56d3"


def load_path(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def git_source(sha, name="panning_engine.py"):
    r = subprocess.run(["git", "show", f"{sha}:{name}"], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def load_source(label, src):
    mod = types.ModuleType(label)
    mod.__file__ = str(ROOT / "panning_engine.py")
    exec(compile(src, label, "exec"), mod.__dict__)
    return mod


EG = load_path("egor_engine", ROOT / "egor_engine.py")
FLOW = load_path("inbetween_flow", ROOT / "inbetween_flow.py")
PE = load_path("panning_engine_live", ROOT / "panning_engine.py")
Engine = EG.Engine
TABLE_NAMES = ("seeds", "edges", "comparisons", "boundary")


def must_refuse(db, sql):
    """The statement must fail with the engine's own trigger message; a syntax error or a missing table does not count."""
    try:
        db.execute(sql)
    except sqlite3.DatabaseError as err:
        db.rollback()
        assert "immutable" in str(err), (sql, str(err))
        return
    raise AssertionError("not refused: " + sql)


REWRITES = ([f"UPDATE {t} SET seq = seq + 1000" for t in TABLE_NAMES] + [f"DELETE FROM {t}" for t in TABLE_NAMES] +
            ["INSERT OR REPLACE INTO seeds(seq, value, op) VALUES (1, 999, 'plant')",
             "INSERT OR REPLACE INTO seeds(seq, value, op) VALUES (500, 2, 'plant')",              # collides on the UNIQUE value
             "REPLACE INTO edges(seq, src, dst, op, kind) VALUES (1, 7, 7, 'in', 'new')",
             "INSERT OR REPLACE INTO comparisons(seq, seed, op, result, relative, outcome) VALUES (1, 1, 'in', 5, '5', 'new')",
             "INSERT OR REPLACE INTO boundary(seq, seed, op, value) VALUES (1, 1, 'in', 42)"])


# ---------------------------------------------------------------- independent count: no sqlite, no Engine class
def simulate(start, N, accept=lambda x: x > 0):
    """Pure-Python run of the stated rules: returns processed order, seeds in birth order, edges (src, op, dst, kind), boundary."""
    ops = (("in", lambda n: n - 1), ("normal", lambda n: n), ("out", lambda n: n + 1))
    seeds, queue, edges, boundary, order = [start], deque([start]), [], [], []
    for _ in range(N):
        if not queue:
            break
        n = queue.popleft()
        order.append(n)
        for name, f in ops:
            x = f(n)
            if not accept(x):
                boundary.append((n, name, x))
            elif x in seeds:
                edges.append((n, name, x, "repeat"))
            else:
                seeds.append(x)
                queue.append(x)
                edges.append((n, name, x, "new"))
    return order, seeds, edges, boundary


def closed_form(N):
    """Start 1: seeds processed are 1..N (the pan-out is the only new value); three results per seed; only the pan-in of 1 is 0."""
    return {"in": N - 1, "normal": N, "out": N}


# ---------------------------------------------------------------- the report's numbers, three ways
checks = 0
for N in range(1, 301):
    cf = closed_form(N)
    assert sum(cf.values()) == 3 * N - 1                                       # E(N) = 3N - 1
    order, seeds, edges, boundary = simulate(1, N)
    assert order == list(range(1, N + 1)) and seeds == list(range(1, N + 2))   # processed 1..N, population N + 1
    assert len(edges) == 3 * N - 1 and boundary == [(1, "in", 0)]
    by_op = {op: sum(1 for e in edges if e[1] == op) for op in ("in", "normal", "out")}
    assert by_op == (cf if N > 1 else {"in": 0, "normal": 1, "out": 1})
    assert sum(1 for e in edges if e[3] == "new") == N                         # growth steps N -> N + 1
    checks += 5                                                                # the five assert statements above
assert 99 + 100 + 100 == 299 == 3 * 100 - 1 and 3 * 100 == 300
for N in list(range(1, 61)) + [100, 400]:
    e = Engine(":memory:")
    e.plant(1)
    e.run(N)
    assert e.counts() == {"processed": N, "population": N + 1, "transitions": N, "comparisons": 3 * N, "edges": 3 * N - 1,
                          "boundary": 1}, N
    order, seeds, edges, boundary = simulate(1, N)
    assert [r[:4] for r in e.db.execute("SELECT src, op, dst, kind FROM edges ORDER BY seq")] == edges   # row for row
    assert e.db.execute("SELECT seed, op, value FROM boundary").fetchall() == boundary
    assert [v for (v,) in e.db.execute("SELECT value FROM seeds ORDER BY seq")] == seeds
    checks += 4

# the report's reproduction code, verbatim, including its import line (egor_engine resolves to the module loaded above)
sys.modules["egor_engine"] = EG
exec(compile('from egor_engine import Engine\n'
             'e = Engine(":memory:")\ne.plant(1)\ne.run(100)\n'
             'population = e.db.execute("SELECT count(*) FROM seeds").fetchone()[0]\n'
             'edges = e.db.execute("SELECT count(*) FROM edges").fetchone()[0]\n'
             'assert population == 101\nassert edges == 299\n', "report_snippet", "exec"), {})

E100 = Engine(":memory:")
E100.plant(1)
E100.run(100)
table = {"processed seeds": (E100.counts()["processed"], 100), "accepted population": (E100.counts()["population"], 101),
         "exact growth transitions": (E100.counts()["transitions"], 100), "surface comparisons": (E100.counts()["comparisons"], 300),
         "provenance connections": (E100.counts()["edges"], 299), "boundary records": (E100.counts()["boundary"], 1)}
for name, (got, want) in table.items():
    assert got == want, (name, got, want)
assert E100.edges_by_op() == {"in": 99, "normal": 100, "out": 100}
assert E100.db.execute("SELECT seed, op, result, outcome FROM comparisons WHERE result = 0").fetchall() == [(1, "in", 0, "boundary")]
assert E100.db.execute("SELECT count(*) FROM seeds WHERE value = 0").fetchone()[0] == 0
assert E100.db.execute("SELECT count(*) FROM edges WHERE dst = 0").fetchone()[0] == 0
assert E100.db.execute("SELECT count(*) FROM comparisons WHERE op = 'in' AND outcome = 'boundary'").fetchone()[0] == 1   # 1 - 1 = 0

# restart and immutability of the rebuild (the report's two last rows, for the rebuild)
with tempfile.TemporaryDirectory() as d:
    s = Engine(os.path.join(d, "s.db"))
    s.plant(1)
    s.run(100)
    want = s.snapshot()
    s.close()
    a = Engine(os.path.join(d, "r.db"))
    a.plant(1)
    a.run(40)
    a.close()
    b = Engine(os.path.join(d, "r.db"))
    b.run(60)
    assert set(want) == set(TABLE_NAMES)                                       # the snapshot covers all four tables
    assert b.snapshot() == want and b.snapshot() == E100.snapshot()
    b.close()
    bare = sqlite3.connect(os.path.join(d, "r.db"))                             # the guard is in the file, not in the Engine object
    try:
        for sql in REWRITES:
            must_refuse(bare, sql)
    finally:
        bare.close()
snap100 = E100.snapshot()
for sql in ["UPDATE seeds SET value = value + 1", "DELETE FROM edges"] + REWRITES:      # the report's two probes, then every table x UPDATE / DELETE / REPLACE
    must_refuse(E100.db, sql)
assert E100.snapshot() == snap100                                              # nothing was rewritten
assert E100.counts()["edges"] == 299 and E100.counts()["population"] == 101

# the rebuilt engine against the simulation for other starts and for the zero-accepting reading (tests/ pins these too; here they rest
# on the sqlite-free simulation): processing order, all edge rows, boundary rows, seeds in birth order
class AcceptZero(Engine):
    def accepts(self, x):
        return x >= 0


for cls, acc in ((Engine, lambda x: x > 0), (AcceptZero, lambda x: x >= 0)):
    for s in (1, 2, 7, 246):
        for N in (1, 5, 30, 100):
            eng = cls(":memory:")
            eng.plant(s)
            eng.run(N)
            order, seeds, edges, boundary = simulate(s, N, acc)
            tag = (cls.__name__, s, N)
            assert [v for (v,) in eng.db.execute("SELECT DISTINCT seed FROM comparisons ORDER BY seq")] == order, tag
            assert [r[:4] for r in eng.db.execute("SELECT src, op, dst, kind FROM edges ORDER BY seq")] == edges, tag
            assert eng.db.execute("SELECT seed, op, value FROM boundary").fetchall() == boundary, tag
            assert [v for (v,) in eng.db.execute("SELECT value FROM seeds ORDER BY seq")] == seeds, tag
            checks += 4

# ---------------------------------------------------------------- 3N - 1 against 3N, and what the counts cannot tell
for s in range(1, 31):
    for N in (1, 2, 5, 40, 120):
        order, seeds, edges, boundary = simulate(s, N)
        hole = 1 if N >= 2 * (s - 1) else 0
        assert len(edges) == 3 * N - hole and len(boundary) == hole, (s, N)
        assert (1 in order) == bool(hole)                                      # the zero appears exactly when seed 1 is processed
        checks += 2
        if s >= 2 and N >= 2 * (s - 1):
            assert order.index(1) + 1 == 2 * (s - 1)                           # seed 1 is processed at position 2(s - 1)
            checks += 1
        if s >= 2 and not hole:
            assert len(seeds) == N + 2                                         # population N + 2 until the zero is reached
            checks += 1
order, seeds, edges, boundary = simulate(246, 100)
assert len(edges) == 300 and boundary == []                                    # the repo's seed 246: no zero is reached
e246 = Engine(":memory:")
e246.plant(246)
e246.run(100)
assert e246.counts()["edges"] == 300 and e246.counts()["boundary"] == 0
for N in (1, 2, 3, 10, 100):
    ev = simulate(1, N, accept=lambda x: True)
    assert len(ev[2]) == 3 * N and ev[3] == []                                 # accept every integer: 3N
    z1, g1 = simulate(1, N, accept=lambda x: x >= 0), simulate(1, N)
    assert (len(z1[2]) == len(g1[2])) == (N >= 2)                              # accepting zero moves the count only at N = 1
    assert z1[1] != g1[1] and z1[3] != g1[3]                                   # but never the contents
    checks += 3
assert simulate(1, 100, lambda x: x >= 0)[1][:3] == [1, 0, 2] and simulate(1, 100, lambda x: x >= 0)[3] == [(0, "in", -1)]
variants = {"start 1, x > 0": simulate(1, 100), "start 1, x >= 0": simulate(1, 100, lambda x: x >= 0), "start 2, x > 0": simulate(2, 100)}
assert {(len(v[1]), len(v[2]), len(v[3]), tuple(sum(1 for e in v[2] if e[1] == op) for op in ("in", "normal", "out")))
        for v in variants.values()} == {(101, 299, 1, (99, 100, 100))}          # the same report numbers from three readings
assert len({tuple(v[1]) for v in variants.values()}) == 3                       # three different seed lists, so the contents tell the readings apart
assert variants["start 1, x >= 0"][3] == [(0, "in", -1)]
assert variants["start 1, x > 0"][3] == variants["start 2, x > 0"][3] == [(1, "in", 0)]
assert variants["start 1, x > 0"][1][:3] == [1, 2, 3] and variants["start 2, x > 0"][1][:3] == [2, 1, 3]

# ---------------------------------------------------------------- the P03 growth rule, and the equilibrium triple
runpy.run_path(str(ROOT / "math/theorems/owner_growth_rule_100_over_n_built_2026_12_04.py"))   # fails here if P03 fails
g = E100.growth()
assert [(n, nxt, r) for n, nxt, r in g] == [(n, n + 1, F(1, n)) for n in range(1, 101)]
assert all(100 * r == F(100, n) for n, _, r in g)                              # g(N) = 100/N %
prod = F(1)
for _, _, r in g:
    prod *= 1 + r
assert prod == 101 == E100.counts()["population"]
for n, op, x, rel in E100.db.execute("SELECT seed, op, result, relative FROM comparisons"):
    assert F(rel) == {"in": 1 - F(1, n), "normal": F(1), "out": 1 + F(1, n)}[op]
assert E100.db.execute("SELECT sum(result) FROM comparisons").fetchone()[0] == 3 * 100 * 101 // 2 == 15150

# ---------------------------------------------------------------- inbetween_flow: the same 299 edges
saved = FLOW.CALCULATIONS
try:
    FLOW.CALCULATIONS = {"in": lambda n: [n - 1] if n - 1 > 0 else [], "normal": lambda n: [n], "out": lambda n: [n + 1]}
    ledger, seen = FLOW.flow([1], steps=100)
    assert len(ledger) == 299 == E100.counts()["edges"]
    assert sorted((e["from"], e["op"], e["value"], "new" if e["new"] else "repeat") for e in ledger) == \
        sorted(E100.db.execute("SELECT src, op, dst, kind FROM edges").fetchall())
    assert sum(e["new"] for e in ledger) == 100 and sum(not e["new"] for e in ledger) == 199
    assert sorted(seen) == list(range(1, 102))
    FLOW.CALCULATIONS = {"in": lambda n: [n - 1], "normal": lambda n: [n], "out": lambda n: [n + 1]}   # unpatched: nothing dropped
    ledger1, seen1 = FLOW.flow([1], steps=1)
    assert [(e["op"], e["value"], e["new"]) for e in ledger1] == [("in", 0, True), ("normal", 1, False), ("out", 2, True)]
finally:
    FLOW.CALCULATIONS = saved
assert len(saved) == 9 and len(PE.BASE) == 11                                  # handoff says 13: wrong; 9 in the flow, 11 in panning


# ---------------------------------------------------------------- reconciliation with panning_engine.accept_run
def accept(mod):
    p = mod.Panner([246], holdout=0, budget=10 ** 7)
    return p, p.accept_run(101)


def recount(mod, accepted0, queue0, target=101):
    """The controller again, from the calculations' second implementations: no ledger, no graph, no _record. Returns
    (population, connections, size of the accepted set)."""
    accepted, pop, queue, i, conn = set(accepted0), 1, list(queue0), 0, 0
    while pop < target and i < len(queue):
        n = queue[i]
        i += 1
        for op in mod.BASE:
            for v in mod.BASE[op][1](n):
                new = v not in accepted
                if new and pop >= target:
                    continue
                if not new:
                    conn += 1
                    continue
                pop += 1
                accepted.add(v)
                queue.append(v)
    return pop, conn, len(accepted)


live_p, live = accept(PE)
assert live["population"] == 101 and len(live["steps"]) == 100
assert live["comparisons"] == 298 == 3 * 100 - 2                               # the value 0 has no lower surface: one pair of three
assert [s["value"] for s in live["steps"]].count(0) == 1 and PE.Panner([246], holdout=0).compare(0)["agree"].keys() == {"0+"}
assert [(s["N"], s["rate"]) for s in live["steps"]] == [(n, r) for n, _, r in E100.growth()] == [(n, F(1, n)) for n in range(1, 101)]
rule_a = recount(PE, {245, 246, 247}, [247, 245, 246])      # 7945294: surfaces recorded as accepted, queue = the three surfaces
rule_b = recount(PE, {246}, [246])                          # working file: accepted = the seeds, queue = the seeds
assert rule_a == (101, 440, 103) and rule_b == (101, 515, 101)
assert live["connections"] in (rule_a[1], rule_b[1])
live_rule = "accepted = surfaces + seeds (7945294)" if live["connections"] == rule_a[1] else "accepted = seeds only"
assert len(PE.BASE) == 11 and PE.BASE.keys() == {"blocks", "digits", "root", "flip", "flip-gap", "flip-sum", "factor", "mod9", "mod37",
                                                 "mod73", "mod333"}

history = "skipped (git history not available)"
src_old, src_new, src_second = git_source(SHA_OLD), git_source(SHA_REBUILT), git_source(SHA_SECOND)
if os.path.exists(OLD_SCRATCH):
    scratch = pathlib.Path(OLD_SCRATCH).read_text()
    if src_old is not None:
        assert scratch == src_old                                              # the saved file is the file of 9175bca
    src_old = scratch if src_old is None else src_old
if src_old is not None and src_new is not None:
    old, new = load_source("pe_" + SHA_OLD, src_old), load_source("pe_" + SHA_REBUILT, src_new)
    po, ro = accept(old)
    pn, rn = accept(new)
    assert (ro["population"], ro["comparisons"], ro["connections"]) == (101, 298, 390)         # the handoff's 390: this engine
    assert (rn["population"], rn["comparisons"], rn["connections"]) == (101, 298, 440)         # the rebuilt engine: 440
    assert recount(new, {245, 246, 247}, [247, 245, 246])[1] == 440
    transplant = old.Panner.accept_run(new.Panner([246], holdout=0, budget=10 ** 7), 101)
    assert transplant["connections"] == 390 and transplant["comparisons"] == 298             # the difference is inside accept_run
    history = f"390 at {SHA_OLD}, 440 at {SHA_REBUILT}, transplant 390"
    if src_second is not None:
        second = load_source("pe_" + SHA_SECOND, src_second)
        rs = accept(second)[1]
        assert (rs["population"], rs["comparisons"], rs["connections"]) == (101, 298, 515)      # the second review: 515
        assert recount(second, {246}, [246])[1] == 515
        history += f", 515 at {SHA_SECOND}"
elif src_old is not None:
    old = load_source("pe_" + SHA_OLD, src_old)
    assert accept(old)[1]["connections"] == 390
    history = f"390 at {SHA_OLD} only"

if __name__ == "__main__":
    print("P04 report right under the stated reading: E(N) = 3N - 1, 99 + 100 + 100 = 299, 300 comparisons, population 101,")
    print(f"  {checks} assert statements in the closed-form / simulation / engine-vs-simulation loops; rebuilt engine re-run for N = 1..60, 100, 400")
    print("  restart right; UPDATE, DELETE and REPLACE refused on all four tables (also from a bare connection to the file)")
    print("  same seven numbers from start 1 / x > 0, start 1 / x >= 0 and start 2 / x > 0 (N = 100): the counts do not fix the reading")
    print(f"  panning_engine accept_run seed 246: population 101, comparisons 298, connections {live['connections']} ({live_rule}); {history}")
    print("  handoff correction: 390 is the 9175bca figure; calculations are 11, not 13")
    print("  MISSING: the archive's engine.py (its own restart and immutability tests are not re-run)")
