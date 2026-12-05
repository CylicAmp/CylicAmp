#!/usr/bin/env python3
"""egor_engine.py -- a rebuild of the P04 "original package" engine from the rules stated in the pasted report.

The paste (report "P04 -- Original package recovered and verified") gives this reproduction code, which runs here verbatim:

    from egor_engine import Engine
    e = Engine(":memory:")
    e.plant(1)
    e.run(100)
    population = e.db.execute("SELECT count(*) FROM seeds").fetchone()[0]
    edges = e.db.execute("SELECT count(*) FROM edges").fetchone()[0]
    assert population == 101
    assert edges == 299

THE ARCHIVE'S engine.py IS NOT AVAILABLE. This file is a rebuild, not a copy. The paste leaves the Calculation column and the
acceptance condition blank, so the rules below are the READING USED, chosen to fit every number the report gives:

    operators   in = n - 1 ("Pan in"), normal = n ("Normal"), out = n + 1 ("Pan out"): the owner's three observation
                surfaces of the P03 growth rule (math/theorems/owner_growth_rule_100_over_n_built_2026_12_04.py),
                relative (1 - 1/n, 1, 1 + 1/n).
    acceptance  x is accepted iff x > 0. Zero (and anything below it) is observed and written to the `boundary` table as
                evidence; it is never a seed and makes no edge. ("Zero is observed and recorded as boundary evidence but is
                not accepted into the population.")
    plant(x)    puts x in `seeds` (no-op if already there; a non-accepted x goes to `boundary`).
    run(k)      processes the k oldest unprocessed seeds, oldest first; seeds born during the run join the end of the queue
                and are processed in the same call if k allows. For a seed n it applies the three operators; each result is
                one `comparisons` row; an accepted result is one `edges` row (a result already in `seeds` is a repeat
                connection, kind 'repeat'; a new one becomes a seed, kind 'new', and is one growth step N -> N + 1 recorded
                as the exact rate 1/N); a result that is not accepted is a `boundary` row and makes no edge.
    restart     all state is in the database file (a seed is processed iff it has comparison rows), and each seed is written
                in one transaction, so Engine(path) on an existing file continues exactly where the earlier one stopped,
                even after a crash in the middle of a seed.
    immutable   SQLite triggers RAISE on UPDATE, on DELETE and on INSERT OR REPLACE / REPLACE INTO of every table (the
                report's tests cover seeds and edges; the other two are guarded the same way because the engine never
                rewrites them). REPLACE needs its own trigger: SQLite deletes the row it collides with WITHOUT firing the
                DELETE trigger, so with only UPDATE and DELETE guards one REPLACE statement rewrote any row of any table
                (found in review 2026-12-05; tests/test_egor_engine.py::test_replace_is_refused_on_every_table).
                NOT stopped, because a trigger cannot stop it: DROP TRIGGER / DROP TABLE by a connection, and editing the
                file outside SQLite. The guard is against rewriting rows by statement, not against schema changes.

Counts that follow from these rules, for seed 1 and N processed seeds (derived independently in
math/theorems/pasted_p04_original_package_report_audit_2026_12_05.py): population N + 1, comparisons 3N, edges 3N - 1 (in
N - 1, normal N, out N), boundary 1: the lower surface of the first seed is 1 - 1 = 0.

Hooks for the mutation tests (tests/test_egor_engine.py): `OPERATORS`, `KEEP_REPEAT_EDGES`, `KEEP_BOUNDARY` (class attributes)
and `accepts(x)` can be overridden in a subclass. The defaults are the rules above.
"""
import sqlite3
from fractions import Fraction

TABLES = ("seeds", "edges", "comparisons", "boundary")

SCHEMA = """
CREATE TABLE IF NOT EXISTS seeds(
    seq INTEGER PRIMARY KEY,           -- birth order
    value INTEGER NOT NULL UNIQUE,
    parent INTEGER,                    -- the seed whose operator produced it (NULL when planted)
    op TEXT NOT NULL,                  -- 'plant', or the operator that produced it
    n_before INTEGER,                  -- population N just before this growth step (NULL when planted)
    rate TEXT                          -- the exact growth rate 1/N as a fraction string (NULL when planted)
);
CREATE TABLE IF NOT EXISTS edges(
    seq INTEGER PRIMARY KEY,
    src INTEGER NOT NULL,
    dst INTEGER NOT NULL,
    op TEXT NOT NULL,
    kind TEXT NOT NULL                 -- 'new' (growth step) or 'repeat' (provenance connection only)
);
CREATE TABLE IF NOT EXISTS comparisons(
    seq INTEGER PRIMARY KEY,
    seed INTEGER NOT NULL,
    op TEXT NOT NULL,
    result INTEGER NOT NULL,
    relative TEXT NOT NULL,            -- result / seed as an exact fraction: 1 - 1/n, 1, 1 + 1/n
    outcome TEXT NOT NULL              -- 'new', 'repeat' or 'boundary'
);
CREATE TABLE IF NOT EXISTS boundary(
    seq INTEGER PRIMARY KEY,
    seed INTEGER,                      -- NULL when the value was planted
    op TEXT NOT NULL,
    value INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS comparisons_seed ON comparisons(seed);
"""


def _guards():
    out = []
    for t in TABLES:
        for verb in ("UPDATE", "DELETE"):
            out.append(f"CREATE TRIGGER IF NOT EXISTS {t}_no_{verb.lower()} BEFORE {verb} ON {t} "
                       f"BEGIN SELECT RAISE(ABORT, '{t} are immutable'); END;")
        # INSERT OR REPLACE / REPLACE INTO removes the row it collides with without firing the DELETE trigger, so a collision
        # on the primary key (and, for seeds, on the UNIQUE value) is refused before the insert. The engine's own inserts leave
        # seq NULL (auto-assigned), which never collides.
        clash = f"(NEW.seq IS NOT NULL AND EXISTS (SELECT 1 FROM {t} WHERE seq = NEW.seq))"
        if t == "seeds":
            clash += " OR EXISTS (SELECT 1 FROM seeds WHERE value = NEW.value)"
        out.append(f"CREATE TRIGGER IF NOT EXISTS {t}_no_replace BEFORE INSERT ON {t} WHEN {clash} "
                   f"BEGIN SELECT RAISE(ABORT, '{t} are immutable'); END;")
    return "\n".join(out)


class Engine:
    OPERATORS = {"in": lambda n: n - 1, "normal": lambda n: n, "out": lambda n: n + 1}
    KEEP_REPEAT_EDGES = True          # mutation hook: False drops the edge rows of repeat connections
    KEEP_BOUNDARY = True              # mutation hook: False drops the boundary rows

    def __init__(self, path=":memory:"):
        self.path = str(path)
        self.db = sqlite3.connect(self.path)
        self.db.executescript(SCHEMA + _guards())

    # -- the acceptance rule (the reading used: x > 0)
    def accepts(self, x):
        return x > 0

    def close(self):
        self.db.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    # -- the engine
    def plant(self, x):
        """Put x in seeds. Returns True if it was added, False if it was already there or not accepted (then: boundary)."""
        with self.db:
            if not self.accepts(x):
                self.db.execute("INSERT INTO boundary(seed, op, value) VALUES (NULL, 'plant', ?)", (x,))
                return False
            if self.db.execute("SELECT 1 FROM seeds WHERE value = ?", (x,)).fetchone():
                return False
            self.db.execute("INSERT INTO seeds(value, parent, op) VALUES (?, NULL, 'plant')", (x,))
            return True

    def _next_unprocessed(self):
        row = self.db.execute("SELECT value FROM seeds s WHERE NOT EXISTS "
                              "(SELECT 1 FROM comparisons c WHERE c.seed = s.value) ORDER BY seq LIMIT 1").fetchone()
        return None if row is None else row[0]

    def _process(self, n):
        results = [(op, f(n)) for op, f in self.OPERATORS.items()]       # computed before anything is written
        with self.db:                                                    # one seed = one transaction
            for op, x in results:
                relative = str(Fraction(x, n)) if n else "undefined"
                if not self.accepts(x):
                    if self.KEEP_BOUNDARY:
                        self.db.execute("INSERT INTO boundary(seed, op, value) VALUES (?, ?, ?)", (n, op, x))
                    outcome = "boundary"
                else:
                    if self.db.execute("SELECT 1 FROM seeds WHERE value = ?", (x,)).fetchone():
                        outcome = "repeat"
                    else:
                        pop = self.db.execute("SELECT count(*) FROM seeds").fetchone()[0]
                        self.db.execute("INSERT INTO seeds(value, parent, op, n_before, rate) VALUES (?, ?, ?, ?, ?)",
                                        (x, n, op, pop, str(Fraction(1, pop))))
                        outcome = "new"
                    if outcome == "new" or self.KEEP_REPEAT_EDGES:
                        self.db.execute("INSERT INTO edges(src, dst, op, kind) VALUES (?, ?, ?, ?)", (n, x, op, outcome))
                self.db.execute("INSERT INTO comparisons(seed, op, result, relative, outcome) VALUES (?, ?, ?, ?, ?)",
                                (n, op, x, relative, outcome))

    def run(self, k):
        """Process the k oldest unprocessed seeds (fewer if the queue runs out). Returns how many were processed."""
        done = 0
        while done < k:
            n = self._next_unprocessed()
            if n is None:
                break
            self._process(n)
            done += 1
        return done

    # -- read-outs
    def counts(self):
        q = lambda sql: self.db.execute(sql).fetchone()[0]
        return {"processed": q("SELECT count(DISTINCT seed) FROM comparisons"), "population": q("SELECT count(*) FROM seeds"),
                "transitions": q("SELECT count(*) FROM seeds WHERE rate IS NOT NULL"),
                "comparisons": q("SELECT count(*) FROM comparisons"), "edges": q("SELECT count(*) FROM edges"),
                "boundary": q("SELECT count(*) FROM boundary")}

    def edges_by_op(self):
        return dict(self.db.execute("SELECT op, count(*) FROM edges GROUP BY op").fetchall())

    def growth(self):
        """The growth transitions in order: (N, N + 1, exact rate 1/N)."""
        return [(n, n + 1, Fraction(r)) for n, r in
                self.db.execute("SELECT n_before, rate FROM seeds WHERE rate IS NOT NULL ORDER BY seq")]

    def snapshot(self):
        """Every row of every table in order -- two engines are the same iff their snapshots are equal."""
        return {t: self.db.execute(f"SELECT * FROM {t} ORDER BY seq").fetchall() for t in TABLES}


if __name__ == "__main__":
    e = Engine(":memory:")
    e.plant(1)
    e.run(100)
    print(e.counts(), e.edges_by_op())
