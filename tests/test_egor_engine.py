"""Tests of egor_engine.py, the rebuild of the P04 "original package" engine from the pasted report's rules.

The archive's engine.py is not available; these tests pin the rebuild to every number the report gives (101, 299, 300, 100,
1 boundary, per-operator 99 / 100 / 100, E(N) = 3N - 1) and to the rules stated in egor_engine.py's docstring. Mutation
guards at the end show that the numbers do move when a rule is changed -- and, found while writing them, that accepting zero
does NOT move the counts for N >= 2 (only the table contents and N = 1), see test_accepting_zero_*.

Found in the 2026-12-05 review and fixed with tests: INSERT OR REPLACE rewrote any row of any table because SQLite deletes the
colliding row without firing the DELETE trigger (test_replace_is_refused_on_every_table), and no test pinned the edge rows
themselves -- a mutant writing dst = n in every edge row passed all 78 tests (test_edge_kinds_100_new_199_repeat now compares
all 299 (src, op, dst, kind) rows).
"""
import pathlib
import sqlite3
import sys
from fractions import Fraction as F

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from egor_engine import Engine, SCHEMA, TABLES  # noqa: E402

# the report's reproduction code, character for character (the lines the owner pasted)
SNIPPET = '''
from egor_engine import Engine
e = Engine(":memory:")
e.plant(1)
e.run(100)
population = e.db.execute("SELECT count(*) FROM seeds").fetchone()[0]
edges = e.db.execute("SELECT count(*) FROM edges").fetchone()[0]
assert population == 101
assert edges == 299
'''


def fresh(N, start=1, cls=Engine):
    e = cls(":memory:")
    e.plant(start)
    e.run(N)
    return e


E100 = fresh(100)


# ---------------------------------------------------------------- the report's snippet and table
def test_owner_snippet_runs_verbatim():
    ns = {}
    exec(compile(SNIPPET, "report_snippet", "exec"), ns)
    assert ns["population"] == 101 and ns["edges"] == 299
    assert isinstance(ns["e"].db, sqlite3.Connection)


def test_verified_table_numbers():
    c = E100.counts()
    assert c == {"processed": 100, "population": 101, "transitions": 100, "comparisons": 300, "edges": 299, "boundary": 1}


def test_per_operator_edges_99_100_100():
    assert E100.edges_by_op() == {"in": 99, "normal": 100, "out": 100}
    assert sum(E100.edges_by_op().values()) == 299


def test_missing_connection_is_the_first_pan_in_one_minus_one_is_zero():
    assert E100.db.execute("SELECT seed, op, value FROM boundary").fetchall() == [(1, "in", 0)]
    assert E100.db.execute("SELECT count(*) FROM edges WHERE dst = 0").fetchone()[0] == 0
    assert E100.db.execute("SELECT count(*) FROM seeds WHERE value = 0").fetchone()[0] == 0
    # the zero is still compared: the comparison row exists, marked boundary
    assert E100.db.execute("SELECT seed, op, result, relative, outcome FROM comparisons WHERE result = 0").fetchall() == \
        [(1, "in", 0, "0", "boundary")]
    # every other pan-in is an edge
    assert E100.db.execute("SELECT count(*) FROM comparisons WHERE op = 'in' AND outcome != 'boundary'").fetchone()[0] == 99


def test_edge_kinds_100_new_199_repeat():
    kinds = dict(E100.db.execute("SELECT kind, count(*) FROM edges GROUP BY kind").fetchall())
    assert kinds == {"new": 100, "repeat": 199}
    # the 299 rows themselves, in order: seed n is the n-th processed, seeds 1..n exist, its pan-out n + 1 is the only new one
    want = []
    for n in range(1, 101):
        if n > 1:                                                # the pan-in of seed 1 is 0: boundary, no edge
            want.append((n, "in", n - 1, "repeat"))
        want += [(n, "normal", n, "repeat"), (n, "out", n + 1, "new")]
    assert len(want) == 299
    assert E100.db.execute("SELECT src, op, dst, kind FROM edges ORDER BY seq").fetchall() == want


@pytest.mark.parametrize("N", range(1, 51))
def test_E_of_N_is_3N_minus_1_by_actual_runs(N):
    e = fresh(N)
    assert e.counts() == {"processed": N, "population": N + 1, "transitions": N, "comparisons": 3 * N,
                          "edges": 3 * N - 1, "boundary": 1}
    assert e.edges_by_op() == ({"in": N - 1, "normal": N, "out": N} if N > 1 else {"normal": 1, "out": 1})


def test_3N_versus_3N_minus_1_the_hole_is_seed_1_being_processed():
    # E(N) = 3N - 1 is the count for start 1, where the first seed's lower surface is 1 - 1 = 0. From start s >= 2 the seeds run
    # s, s - 1, s + 1, s - 2, s + 2, ...: seed 1 is processed at position 2(s - 1), and only from then on is there a zero
    # (population N + 2 until then). So E(N) = 3N - [N >= 2(s - 1)] for every start s >= 1.
    for s in range(1, 25):
        n0 = 2 * (s - 1)
        for N in sorted({1, 2, 5, n0 - 1, n0, n0 + 1, n0 + 7} - {0, -1}):
            c = fresh(N, start=s).counts()
            hole = 1 if N >= n0 else 0
            assert (c["edges"], c["boundary"]) == (3 * N - hole, hole), (s, N, c)
            if s > 1 and not hole:
                assert c["population"] == N + 2 and c["comparisons"] == 3 * N, (s, N, c)
    assert fresh(15, start=1).counts()["edges"] == 44 and fresh(11, start=7).counts()["edges"] == 33


# ---------------------------------------------------------------- growth N -> N + 1, exact
def test_growth_transitions_are_N_to_N_plus_1_with_rate_1_over_N():
    g = E100.growth()
    assert len(g) == 100
    assert [n for n, _, _ in g] == list(range(1, 101))
    for n, nxt, rate in g:
        assert isinstance(rate, F) and rate == F(1, n)
        assert nxt == n + 1 == n * (1 + rate)                    # N (1 + 1/N) = N + 1
    prod = F(1)
    for _, _, rate in g:
        prod *= 1 + rate
    assert prod == 101                                           # the telescoping product of the P03 rule


def test_the_new_seeds_are_born_in_order_1_to_101():
    assert [v for (v,) in E100.db.execute("SELECT value FROM seeds ORDER BY seq")] == list(range(1, 102))
    # each is the pan-out of the one before
    assert E100.db.execute("SELECT count(*) FROM seeds WHERE op = 'out' AND parent = value - 1").fetchone()[0] == 100


def test_the_three_surfaces_are_the_p03_window_exactly():
    rows = E100.db.execute("SELECT seed, op, result, relative FROM comparisons").fetchall()
    assert len(rows) == 300
    for n, op, x, rel in rows:
        want = {"in": 1 - F(1, n), "normal": F(1), "out": 1 + F(1, n)}[op]
        assert F(rel) == want == F(x, n)


# ---------------------------------------------------------------- order, plant, chunking
def test_plant_is_idempotent_and_zero_goes_to_boundary():
    e = Engine(":memory:")
    assert e.plant(5) is True and e.plant(5) is False
    assert e.plant(0) is False and e.plant(-3) is False
    assert e.db.execute("SELECT value FROM seeds").fetchall() == [(5,)]
    assert e.db.execute("SELECT seed, op, value FROM boundary ORDER BY seq").fetchall() == [(None, "plant", 0), (None, "plant", -3)]


def test_run_takes_the_oldest_unprocessed_seed_first():
    e = Engine(":memory:")
    e.plant(30)
    e.plant(10)
    e.run(1)
    assert {s for (s,) in e.db.execute("SELECT DISTINCT seed FROM comparisons")} == {30}
    e.run(1)
    assert [s for (s,) in e.db.execute("SELECT DISTINCT seed FROM comparisons ORDER BY seq")] == [30, 10]
    f = fresh(5)
    assert [s for (s,) in f.db.execute("SELECT DISTINCT seed FROM comparisons ORDER BY seq")] == [1, 2, 3, 4, 5]


def test_run_with_nothing_to_process_returns_zero():
    assert Engine(":memory:").run(10) == 0
    assert E100.run(0) == 0


def test_chunking_does_not_change_the_result():
    a = fresh(100).snapshot()
    b = Engine(":memory:")
    b.plant(1)
    for _ in range(100):
        assert b.run(1) == 1
    c = Engine(":memory:")
    c.plant(1)
    c.run(40)
    c.run(60)
    assert a == b.snapshot() == c.snapshot()


# ---------------------------------------------------------------- restart
def test_restart_run_40_close_reopen_run_60_equals_run_100_straight(tmp_path):
    straight = Engine(str(tmp_path / "straight.db"))
    straight.plant(1)
    straight.run(100)
    want = straight.snapshot()
    straight.close()

    path = str(tmp_path / "restart.db")
    a = Engine(path)
    a.plant(1)
    assert a.run(40) == 40
    mid = a.counts()
    assert mid["processed"] == 40 and mid["population"] == 41 and mid["edges"] == 119
    a.close()
    b = Engine(path)                                             # reopened: nothing is passed in, all state is in the file
    assert b.counts() == mid
    assert b.run(60) == 60
    got = b.snapshot()
    assert set(got) == set(TABLES) == {"seeds", "edges", "comparisons", "boundary"}
    for t in TABLES:
        assert got[t] == want[t], t                              # all tables, row for row, seq for seq
    assert got == want
    b.close()
    c = Engine(path)
    assert c.counts() == {"processed": 100, "population": 101, "transitions": 100, "comparisons": 300, "edges": 299,
                          "boundary": 1}
    assert c.run(0) == 0
    c.close()


def test_restart_after_a_crash_inside_a_seed_loses_nothing_and_adds_nothing(tmp_path):
    class Crash(Engine):
        def accepts(self, x):
            if x == 31:                                          # seed 30's pan-out: dies after its first two results
                raise RuntimeError("crash")
            return x > 0

    path = str(tmp_path / "crash.db")
    a = Crash(path)
    a.plant(1)
    with pytest.raises(RuntimeError):
        a.run(100)
    a.close()
    b = Engine(path)
    c = b.counts()
    assert c["processed"] == 29 and c["comparisons"] == 87 and c["edges"] == 3 * 29 - 1     # seed 30 left no partial rows
    assert b.db.execute("SELECT count(*) FROM comparisons WHERE seed = 30").fetchone()[0] == 0
    assert b.run(71) == 71
    assert b.snapshot() == fresh(100).snapshot()
    b.close()


def test_memory_engines_are_independent():
    a, b = Engine(":memory:"), Engine(":memory:")
    a.plant(1)
    a.run(3)
    assert b.counts()["population"] == 0 and a.counts()["population"] == 4


# ---------------------------------------------------------------- immutability
def _refused(db, sql):
    with pytest.raises(sqlite3.DatabaseError) as err:
        db.execute(sql)
    db.rollback()                                                # the refused statement leaves its implicit transaction open
    assert "immutable" in str(err.value)


def _refused_on_file(path, sql):
    db = sqlite3.connect(path)
    try:
        _refused(db, sql)
    finally:
        db.close()


def test_update_is_refused_on_every_table(tmp_path):
    for e in (fresh(20), ):
        before = e.snapshot()
        _refused(e.db, "UPDATE seeds SET value = value + 1000")
        _refused(e.db, "UPDATE edges SET dst = dst + 1000")
        _refused(e.db, "UPDATE comparisons SET result = 0")
        _refused(e.db, "UPDATE boundary SET value = 5")
        assert e.snapshot() == before                            # nothing changed
    # the guard is in the file, not in the Python object: reopen and try again
    path = str(tmp_path / "imm.db")
    a = Engine(path)
    a.plant(1)
    a.run(5)
    a.close()
    b = Engine(path)
    _refused(b.db, "UPDATE seeds SET value = 7 WHERE value = 2")
    _refused_on_file(path, "UPDATE edges SET src = 9")  # even a bare connection to the file
    assert b.counts()["edges"] == 14


def test_delete_is_refused_on_every_table(tmp_path):
    e = fresh(20)
    before = e.snapshot()
    for t in TABLES:
        _refused(e.db, f"DELETE FROM {t}")
        _refused(e.db, f"DELETE FROM {t} WHERE seq = 1")
    assert e.snapshot() == before
    path = str(tmp_path / "imm2.db")
    a = Engine(path)
    a.plant(1)
    a.run(5)
    a.close()
    _refused_on_file(path, "DELETE FROM seeds")
    _refused_on_file(path, "DELETE FROM edges")


def test_replace_is_refused_on_every_table(tmp_path):
    # INSERT OR REPLACE / REPLACE INTO deletes the row it collides with WITHOUT firing the DELETE trigger, so with only the UPDATE
    # and DELETE guards one statement rewrote history in every table (found in review, 2026-12-05)
    e = fresh(20)
    before = e.snapshot()
    probes = [
        "INSERT OR REPLACE INTO seeds(seq, value, parent, op) VALUES (1, 999, NULL, 'plant')",           # collides on seq
        "INSERT OR REPLACE INTO seeds(seq, value, parent, op) VALUES (500, 2, NULL, 'plant')",           # collides on the UNIQUE value
        "REPLACE INTO seeds(seq, value, parent, op) VALUES (1, 999, NULL, 'plant')",
        "INSERT OR REPLACE INTO edges(seq, src, dst, op, kind) VALUES (1, 7, 7, 'in', 'new')",
        "REPLACE INTO edges(seq, src, dst, op, kind) VALUES (2, 8, 8, 'in', 'new')",
        "INSERT OR REPLACE INTO comparisons(seq, seed, op, result, relative, outcome) VALUES (1, 1, 'in', 5, '5', 'new')",
        "INSERT OR REPLACE INTO boundary(seq, seed, op, value) VALUES (1, 1, 'in', 42)",
    ]
    for sql in probes:
        _refused(e.db, sql)
    assert e.snapshot() == before                                # nothing was rewritten
    assert e.run(5) == 5 and e.counts()["processed"] == 25       # the guard does not block the engine's own inserts (NULL seq)
    # the guard is in the file: a bare connection to a reopened file is refused too
    path = str(tmp_path / "replace.db")
    a = Engine(path)
    a.plant(1)
    a.run(5)
    a.close()
    _refused_on_file(path, "INSERT OR REPLACE INTO edges(seq, src, dst, op, kind) VALUES (1, 9, 9, 'in', 'new')")
    _refused_on_file(path, "INSERT OR REPLACE INTO seeds(seq, value, op) VALUES (1, 77, 'plant')")
    # null control: with the UPDATE and DELETE guards alone (the engine before this fix) the same REPLACE goes through
    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA)
    for t in TABLES:
        for verb in ("UPDATE", "DELETE"):
            db.execute(f"CREATE TRIGGER {t}_{verb} BEFORE {verb} ON {t} BEGIN SELECT RAISE(ABORT, '{t} are immutable'); END")
    db.execute("INSERT INTO edges(src, dst, op, kind) VALUES (1, 2, 'out', 'new')")
    db.commit()                                                  # _refused rolls back: the row must be committed to be there to refuse
    _refused(db, "UPDATE edges SET dst = 9")
    _refused(db, "DELETE FROM edges")
    assert db.execute("SELECT count(*) FROM edges").fetchone()[0] == 1
    db.execute("INSERT OR REPLACE INTO edges(seq, src, dst, op, kind) VALUES (1, 7, 7, 'in', 'new')")
    assert db.execute("SELECT src, dst, op FROM edges").fetchall() == [(7, 7, "in")]


def test_without_the_triggers_the_same_statements_succeed_so_the_refusal_is_the_triggers():
    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA)                                     # the tables only, no guards
    db.execute("INSERT INTO seeds(value, op) VALUES (1, 'plant')")
    db.execute("UPDATE seeds SET value = 2")
    db.execute("DELETE FROM seeds")
    assert db.execute("SELECT count(*) FROM seeds").fetchone()[0] == 0


# ---------------------------------------------------------------- mutation guards
def report(e):
    c = e.counts()
    return (c["population"], c["edges"], c["comparisons"], c["boundary"], tuple(sorted(e.edges_by_op().items())))


GENUINE = report(E100)


class AcceptZero(Engine):                                         # x >= 0
    def accepts(self, x):
        return x >= 0


class AcceptAll(Engine):                                          # every integer is a seed
    def accepts(self, x):
        return True


class OutPlusTwo(Engine):
    OPERATORS = {"in": lambda n: n - 1, "normal": lambda n: n, "out": lambda n: n + 2}


class NoNormal(Engine):
    OPERATORS = {"in": lambda n: n - 1, "out": lambda n: n + 1}


class NoRepeatEdges(Engine):
    KEEP_REPEAT_EDGES = False


class NoBoundaryRows(Engine):
    KEEP_BOUNDARY = False


class NullEngine(Engine):
    """Does nothing when run: the control that shows the report's assertions can fail."""

    def run(self, k):
        return 0


def test_null_engine_fails_the_reports_assertions():
    body = SNIPPET.replace("from egor_engine import Engine\n", "")          # same lines, with the do-nothing class bound to Engine
    with pytest.raises(AssertionError):
        exec(compile(body, "null_control", "exec"), {"Engine": NullEngine})
    exec(compile(body, "genuine_control", "exec"), {"Engine": Engine})        # the same text passes with the real class


def test_accepting_all_integers_gives_3N_edges_no_boundary_and_a_bigger_population():
    for N in (1, 2, 3, 10, 100):
        c = fresh(N, cls=AcceptAll).counts()
        assert c["edges"] == 3 * N and c["boundary"] == 0 and c["comparisons"] == 3 * N
        assert c["population"] == N + 2                          # seed 1 gives birth to both 0 and 2 (the x > 0 engine: N + 1)
    assert report(fresh(100, cls=AcceptAll)) != GENUINE


def test_accepting_zero_changes_the_counts_only_at_N_equal_1():
    # found while writing the guards: with x >= 0 accepted, zero is a seed that takes one processing slot and its own lower
    # surface (-1) is the one boundary row, so the counts coincide with the x > 0 engine for every N >= 2.
    z1, g1 = fresh(1, cls=AcceptZero).counts(), fresh(1).counts()
    assert (z1["edges"], g1["edges"]) == (3, 2) and (z1["boundary"], g1["boundary"]) == (0, 1)
    for N in range(2, 101):
        assert report(fresh(N, cls=AcceptZero)) == report(fresh(N)), N
    assert report(fresh(100, cls=AcceptZero)) == GENUINE         # so the report's 101 / 299 / 300 / 1 cannot tell the two apart


def test_accepting_zero_changes_what_is_in_the_tables():
    z = fresh(100, cls=AcceptZero)
    g = E100
    assert z.snapshot() != g.snapshot()
    assert z.db.execute("SELECT min(value), max(value) FROM seeds").fetchone() == (0, 100)
    assert g.db.execute("SELECT min(value), max(value) FROM seeds").fetchone() == (1, 101)
    assert z.db.execute("SELECT seed, op, value FROM boundary").fetchall() == [(0, "in", -1)]       # zero's lower surface
    assert g.db.execute("SELECT seed, op, value FROM boundary").fetchall() == [(1, "in", 0)]        # the first seed's lower surface
    assert z.db.execute("SELECT relative FROM comparisons WHERE seed = 0 AND op = 'normal'").fetchone() == ("undefined",)


@pytest.mark.parametrize("cls", [OutPlusTwo, NoNormal])
def test_changed_operators_move_the_counts(cls):
    assert report(fresh(100, cls=cls)) != GENUINE


def test_dropping_boundary_rows_or_repeat_edges_moves_the_counts():
    nb = fresh(100, cls=NoBoundaryRows)
    assert nb.counts()["boundary"] == 0 and nb.counts()["edges"] == 299 and report(nb) != GENUINE
    nr = fresh(100, cls=NoRepeatEdges)
    assert nr.counts()["edges"] == 100 and nr.counts()["population"] == 101 and report(nr) != GENUINE   # growth steps alone


def test_the_suite_is_not_vacuous_wrong_run_lengths_move_the_numbers():
    assert report(fresh(99)) != GENUINE and report(fresh(101)) != GENUINE
    assert fresh(11, start=7).counts()["edges"] == 33 != fresh(11).counts()["edges"]


def test_the_report_counts_do_not_identify_the_start_seed_or_the_zero_rule_only_the_tables_do():
    # the same seven numbers (101, 299, 300, 1, 99 / 100 / 100) come from start 1 with x > 0, start 1 with x >= 0, and start 2
    # with x > 0; what differs is the content of the tables
    variants = {"start1_pos": fresh(100), "start1_zero": fresh(100, cls=AcceptZero), "start2_pos": fresh(100, start=2)}
    assert {report(e) for e in variants.values()} == {GENUINE}
    snaps = [e.snapshot() for e in variants.values()]
    assert all(snaps[i] != snaps[j] for i in range(3) for j in range(i + 1, 3))
    assert variants["start2_pos"].db.execute("SELECT min(value), max(value) FROM seeds").fetchone() == (1, 101)
    assert variants["start2_pos"].db.execute("SELECT seed FROM comparisons ORDER BY seq LIMIT 1").fetchone() == (2,)
