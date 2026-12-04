#!/usr/bin/env python3
"""Panning engine P04 -- the owner's EGOR panning requirements R01-R35, built on inbetween_flow.py.

Built 2026-12-04 from the owner's P04 audit (35 requirements; the owner's engine in another tool passed R03 and part of
eight others). This file builds every requirement on what this repository already has:
  inbetween_flow.py      seed -> calculation -> result -> new seed (R07 replanting, R09 paths vs discoveries)
  the growth rule P03    g(n) = 1/n, surfaces (n - 1, n, n + 1)  (owner_growth_rule_100_over_n_built_2026_12_04.py)
  the evidence labels    PROVEN / VERIFIED / FAILED / OPEN        (records/HANDOFF_UNIFIED_2026_12_02.md, 1.2)
Every requirement has a test in tests/test_panning_engine.py named test_Rxx_...; `requirements()` lists them.

    python3 panning_engine.py 14134725141 5 7 --generations 3        run and print the report
    python3 panning_engine.py 246 --generations 4 --save state.json  persist the knowledge graph (R14, R32)
"""
import argparse
import hashlib
import itertools
import json
import math
import pathlib
import sqlite3
from fractions import Fraction as F

from sympy import factorint

ROOT = pathlib.Path(__file__).resolve().parent
DOMAINS = (9, 37, 73, 333)                                   # R19: the owner's moduli


# ---------------------------------------------------------------- calculations, each with an independent twin (R11)
def flip(n):
    return int(str(n)[::-1])


def flip_arith(n):
    r = 0
    while n:
        n, d = divmod(n, 10)
        r = 10 * r + d
    return r


def digits(n):
    return sum(map(int, str(n)))


def digits_arith(n):
    s = 0
    while n:
        n, d = divmod(n, 10)
        s += d
    return s


def root(n):
    return 0 if n == 0 else 1 + (n - 1) % 9


def root_iter(n):
    while n > 9:
        n = digits_arith(n)
    return n


def blocks(n):
    s, out = str(n), 0
    while s:
        out, s = out + int(s[-3:]), s[:-3]
    return out


def blocks_arith(n):
    out = 0
    while n:
        n, b = divmod(n, 1000)
        out += b
    return out


def factors(n):
    return sorted(factorint(n)) if n > 1 else []


def factors_trial(n):
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    return out + ([n] if n > 1 else [])


BASE = {
    "blocks": (lambda n: [blocks(n)], lambda n: [blocks_arith(n)]),
    "digits": (lambda n: [digits(n)], lambda n: [digits_arith(n)]),
    "root": (lambda n: [root(n)], lambda n: [root_iter(n)]),
    "flip": (lambda n: [flip(n)], lambda n: [flip_arith(n)]),
    "flip-gap": (lambda n: [abs(n - flip(n))], lambda n: [abs(n - flip_arith(n))]),
    "flip-sum": (lambda n: [n + flip(n)], lambda n: [n + flip_arith(n)]),
    "factor": (factors, factors_trial),
}
for _m in DOMAINS:
    BASE[f"mod{_m}"] = ((lambda m: lambda n: [n % m])(_m), (lambda m: lambda n: [divmod(n, m)[1]])(_m))


# ---------------------------------------------------------------- immutable ledger (R04, R15)
class Ledger:
    """Append-only, hash-chained. No method removes or edits a record."""

    def __init__(self):
        self._records, self._hashes = [], ["0" * 64]

    def append(self, rec):
        body = json.dumps(rec, sort_keys=True)
        h = hashlib.sha256((self._hashes[-1] + body).encode()).hexdigest()
        self._records.append(body)
        self._hashes.append(h)
        return h

    def verify(self):
        h = "0" * 64
        for body, want in zip(self._records, self._hashes[1:]):
            h = hashlib.sha256((h + body).encode()).hexdigest()
            if h != want:
                return False
        return True

    def records(self):
        return [json.loads(b) for b in self._records]

    @classmethod
    def restore(cls, bodies, hashes):
        """Rebuild a ledger from stored records and hashes; refuses a chain that does not verify (R04 across restarts)."""
        L = cls()
        L._records, L._hashes = list(bodies), ["0" * 64] + list(hashes)
        if not L.verify():
            raise ValueError("ledger chain does not verify")
        return L

    @property
    def tip(self):
        return self._hashes[-1]

    def __len__(self):
        return len(self._records)


# ---------------------------------------------------------------- growth (R02, R10, R20)
def capacity(gen, base=8):
    """Population controller: C(g) = base * g, so each generation adds 1/g of what is there (P03, n(1 + 1/n) = n + 1)."""
    return base * gen


def window(n):
    """Observation surfaces relative to n: (1 - 1/n, 1, 1 + 1/n). Separate from capacity (R20)."""
    return (1 - F(1, n), F(1), 1 + F(1, n)) if n else (F(0), F(0), F(0))


# ---------------------------------------------------------------- modular periods (R12) and transfer (R13, R26)
def period(x, mult, m):
    """Length of the full cycle of x under x -> mult * x mod m (None if x never returns)."""
    seen, y, k = {}, x % m, 0
    while y not in seen:
        seen[y], y, k = k, y * mult % m, k + 1
    return k - seen[y] if seen[y] == 0 else None


def transfer(mult, domains=DOMAINS):
    """Carry the operator x -> mult x to each domain; it keeps information there iff gcd(mult, m) = 1 (a permutation)."""
    out = {}
    for m in domains:
        perm = len({mult * x % m for x in range(m)}) == m
        out[m] = {"permutation": perm, "gcd": math.gcd(mult, m), "order": period(1, mult, m) if perm else None}
    return out


# ---------------------------------------------------------------- the engine
class Panner:
    def __init__(self, seeds, offset=1, base=8, budget=20000, holdout=0.25):
        self.ledger = Ledger()
        self.offset, self.base, self.budget, self.spent = offset, base, budget, 0
        self.values = {}                      # value -> list of derivations (R08: stored once, every provenance kept)
        self.first = {}                       # value -> first derivation (R09 discoveries, R25 minimal path)
        self.failures = []                    # R16: every failed verification or refuted identity
        self.identities = {}                  # R28: name -> {"status", "tested", "counterexample"}
        self.counterexamples = []             # R31
        self.growth = []                      # R10
        self.graph = {"nodes": {}, "edges": []}   # R32
        self.origin = {}                      # value -> set of original seeds reaching it (R23)
        seeds = sorted(set(seeds))
        cut = max(1, int(len(seeds) * (1 - holdout))) if len(seeds) > 1 else 1
        self.train, self.held = seeds[:cut], seeds[cut:]          # R24
        self.frontier = {s: {"-": [s - offset], "0": [s], "+": [s + offset]} for s in self.train}   # R01, R05
        for s in seeds:
            self._record(s, None, "seed", s, "0", 0)
        for s in self.train:                                   # the outer surfaces, with their provenance (R08)
            for side, v in (("-", s - offset), ("+", s + offset)):
                self._record(v, s, f"surface{side}{offset}", s, side, 0)
        self.operators = dict(BASE)
        self._propose_identities()

    # -- bookkeeping
    def _record(self, value, parent, op, seed, surface, gen):
        d = {"value": value, "parent": parent, "op": op, "seed": seed, "surface": surface, "gen": gen}
        new = value not in self.values
        self.values.setdefault(value, []).append(d)                       # R34: one entry per distinct value
        self.origin.setdefault(value, set()).add(seed)
        if new:
            self.first[value] = d
            self.graph["nodes"][str(value)] = {"first_gen": gen, "op": op}
        if parent is not None:
            self.graph["edges"].append([str(parent), str(value), op])
        self.ledger.append({**d, "new": new})
        return new

    def _apply(self, op, n):
        a, b = self.operators[op]
        x, y = a(n), b(n)
        self.spent += 1
        if x != y:                                                            # R11
            self.failures.append({"kind": "verification", "op": op, "input": n, "a": x, "b": y})
        return x

    # -- operators (R21) and identities (R28, R29, R31)
    def generate_operators(self, names=("digits", "root", "flip", "mod9", "mod37")):
        made = []
        for p, q in itertools.permutations(names, 2):
            name = f"{q}.{p}"
            if name in self.operators:
                continue
            fa, fb = self.operators[p], self.operators[q]
            self.operators[name] = ((lambda fa, fb: lambda n: [v for u in fa[0](n) for v in fb[0](u)])(fa, fb),
                                    (lambda fa, fb: lambda n: [v for u in fa[1](n) for v in fb[1](u)])(fa, fb))
            made.append(name)
        return made

    def _propose_identities(self):
        cands = {
            "root(flip n) = root n": lambda n: root(flip(n)) == root(n),
            "flip-gap n = 0 mod 9": lambda n: abs(n - flip(n)) % 9 == 0,
            "root(flip-sum n) = root(2 root n)": lambda n: root(n + flip(n)) == root(2 * root(n)),
            "mod9 n = root n mod 9": lambda n: n % 9 == root(n) % 9,
            "blocks n = n mod 37 (mod 37)": lambda n: blocks(n) % 37 == n % 37,
            "blocks n = n mod 999 (mod 999)": lambda n: blocks(n) % 999 == n % 999,
            "digits n = n mod 9 (mod 9)": lambda n: digits(n) % 9 == n % 9,
            "flip-gap n = 0 mod 11": lambda n: abs(n - flip(n)) % 11 == 0,
            "flip-sum n = 0 mod 11": lambda n: (n + flip(n)) % 11 == 0,
            "n = flip(flip n)": lambda n: flip(flip(n)) == n,
        }
        proofs = {"root(flip n) = root n": "10 = 1 mod 9", "flip-gap n = 0 mod 9": "10 = 1 mod 9",
                  "root(flip-sum n) = root(2 root n)": "10 = 1 mod 9", "mod9 n = root n mod 9": "definition of the root",
                  "blocks n = n mod 999 (mod 999)": "1000 = 1 mod 999", "blocks n = n mod 37 (mod 37)": "37 | 999",
                  "digits n = n mod 9 (mod 9)": "10 = 1 mod 9"}
        for name, f in cands.items():
            self.identities[name] = {"test": f, "status": "OPEN", "tested": 0, "counterexample": None,
                                     "proof": proofs.get(name)}

    def test_identities(self, values):
        for name, rec in self.identities.items():
            if rec["status"] == "FAILED":
                continue
            for n in values:
                if n < 1:
                    continue
                rec["tested"] += 1
                if not rec["test"](n):
                    rec["status"], rec["counterexample"] = "FAILED", n                        # R31
                    self.counterexamples.append((name, n))
                    self.failures.append({"kind": "identity", "name": name, "counterexample": n})
                    break
            else:
                rec["status"] = "PROVEN" if rec["proof"] else "VERIFIED"                     # R18
        return {k: v["status"] for k, v in self.identities.items()}

    # -- one generation (R01, R02, R05, R06, R07, R10, R20, R35)
    def step(self, gen):
        """Expand exactly capacity(gen) = base * gen waiting values (fewer only if fewer are waiting), taken round-robin over
        seeds and surfaces, so the expanded population grows by exactly 1/gen from one generation to the next (R02).
        Values not expanded stay waiting (never dropped). The observation window (surfaces) is separate (R20)."""
        cap = capacity(gen, self.base)
        before = len(self.values)
        queue = []
        lanes = [(seed, side) for seed in self.frontier for side in ("-", "0", "+")]
        depth = max((len(self.frontier[s][d]) for s, d in lanes), default=0)
        for i in range(depth):
            for seed, side in lanes:
                vals = self.frontier[seed][side]
                if i < len(vals):
                    queue.append((seed, side, vals[i]))
        take, wait = queue[:cap], queue[cap:]
        nxt = {seed: {"-": [], "0": [], "+": []} for seed in self.frontier}
        for seed, side, n in wait:
            nxt[seed][side].append(n)
        expanded = 0
        for seed, side, n in take:
            if self.spent >= self.budget:
                nxt[seed][side].append(n)
                continue
            expanded += 1
            for op in BASE:
                for v in self._apply(op, n):
                    if self._record(v, n, op, seed, side, gen):
                        nxt[seed][side].append(v)                                            # R07 replanting
        comparisons = [self.compare(seed) for seed in self.frontier]
        self.frontier = {seed: {d: sorted(set(v)) for d, v in sides.items()} for seed, sides in nxt.items()}   # R05
        added = len(self.values) - before
        prev = self.growth[-1]["expanded"] if self.growth else None
        self.growth.append({"gen": gen, "capacity": cap, "expanded": expanded, "added": added,
                            "rate": F(expanded - prev, prev) if prev else None, "target": F(1, gen - 1) if gen > 1 else None})   # R10
        self.test_identities(sorted(self.values))                                              # R29
        return added, comparisons

    def compare(self, seed):
        """R06: compare the three surfaces of a seed pairwise on every base calculation."""
        vals = {"-": seed - self.offset, "0": seed, "+": seed + self.offset}
        res = {k: {op: BASE[op][0](v) for op in BASE} for k, v in vals.items() if v >= 0}
        out = {}
        for a, b in (("-", "0"), ("0", "+"), ("-", "+")):
            if a in res and b in res:
                out[a + b] = sorted(op for op in BASE if res[a][op] == res[b][op])
        return {"seed": seed, "agree": out}

    def run(self, generations=3):
        for g in range(1, generations + 1):
            added, _ = self.step(g)
            if added == 0 or self.spent >= self.budget:                                        # R35
                break
        self.heldout()
        return self.report()

    # -- learning (R13, R17, R22, R23, R24, R25, R27, R30, R33)
    def heldout(self):
        res = {}
        for name, rec in self.identities.items():
            if rec["status"] in ("PROVEN", "VERIFIED"):
                bad = [n for n in self.held if n > 0 and not rec["test"](n)]
                res[name] = not bad
                if bad:
                    rec["status"], rec["counterexample"] = "FAILED", bad[0]
                    self.failures.append({"kind": "heldout", "name": name, "counterexample": bad[0]})
        self.heldout_result = res
        return res

    def invariants(self):
        """R17: divisibility of each calculation's output that holds on every event seen."""
        out = {}
        for op in ("flip-gap", "flip-sum", "blocks"):
            outs = [BASE[op][0](n)[0] for n in self.values if n > 0]
            for d in (3, 9, 11, 37):
                if outs and all(v % d == 0 for v in outs):
                    out[f"{op} = 0 mod {d}"] = len(outs)
        return out

    def learn_resolution(self, sample, offsets=(1, 2, 3)):
        """R22: the surface offset whose surfaces disagree on the most calculations (most information)."""
        score = {}
        for k in offsets:
            s = 0
            for n in sample:
                if n - k > 0:
                    s += sum(1 for op in BASE if BASE[op][0](n - k) != BASE[op][0](n + k))
            score[k] = s
        return max(score, key=lambda k: (score[k], -k)), score

    def connections(self):
        """R23: values reached from two or more different original seeds."""
        return {v: sorted(s) for v, s in self.origin.items() if len(s) > 1}

    def minimal_path(self, v):
        """R25: shortest derivation [seed, ..., v] from any original seed (breadth-first over the recorded edges)."""
        seeds = {d["value"] for ds in self.values.values() for d in ds if d["op"] == "seed"}
        back = {}
        for p, c, op in self.graph["edges"]:
            back.setdefault(int(c), []).append((int(p), op))
        frontier, prev = [v], {v: None}
        while frontier:
            nxt = []
            for x in frontier:
                if x in seeds:
                    path = []
                    while x is not None:
                        path.append(x)
                        x = prev[x][0] if prev[x] else None
                    return path
                for p, op in back.get(x, []):
                    if p not in prev:
                        prev[p] = (x, op)
                        nxt.append(p)
            frontier = nxt
        return None

    def structures(self):
        """R27: fixed points and cycles of the base operators on the values seen."""
        fixed = {op: sorted(n for n in self.values if n > 0 and BASE[op][0](n) == [n])[:20] for op in ("root", "digits", "flip")}
        cycles = []
        for n in sorted(self.values)[:200]:
            if n > 0 and flip(flip(n)) == n and flip(n) != n:
                cycles.append((n, flip(n)))
        return {"fixed": fixed, "flip 2-cycles": cycles[:20]}

    def novelty(self, known=()):
        """R30: identities that hold and are not in the given known list (novel to this engine's knowledge)."""
        return sorted(k for k, v in self.identities.items() if v["status"] in ("PROVEN", "VERIFIED") and k not in set(known))

    def select(self, k=5):
        """R33: next seeds by evidence -- values reached most often (most derivations), ties by size."""
        return sorted(self.values, key=lambda v: (-len(self.values[v]), v))[:k]

    # -- persistence (R14, R32) and records (R15)
    def state(self):
        return {"values": {str(k): v for k, v in self.values.items()},
                "identities": {k: {kk: vv for kk, vv in v.items() if kk != "test"} for k, v in self.identities.items()},
                "failures": self.failures, "graph": self.graph, "growth": [{**g, "rate": str(g["rate"]), "target": str(g["target"])} for g in self.growth],
                "ledger_tip": self.ledger.tip, "ledger_len": len(self.ledger)}

    def save(self, path):
        pathlib.Path(path).write_text(json.dumps(self.state(), indent=1, default=str) + "\n")

    @classmethod
    def load(cls, path, **kw):
        st = json.loads(pathlib.Path(path).read_text())
        seeds = [int(v) for v, ds in st["values"].items() if any(d["op"] == "seed" for d in ds)]
        p = cls(seeds, **kw)
        for v, ds in st["values"].items():
            for d in ds:
                if d["op"] != "seed":
                    p._record(int(v), d["parent"], d["op"], d["seed"], d["surface"], d["gen"])
        for name, rec in st["identities"].items():
            if name in p.identities and rec["status"] == "FAILED":
                p.identities[name].update(status="FAILED", counterexample=rec["counterexample"])
        return p

    # -- the owner's EGOR P04 controller: one accepted seed = one step N -> N + 1 (= N (1 + 1/N))
    def accept_run(self, target=101):
        """Accept new values one at a time until the population reaches `target`. Each acceptance is one growth step
        N -> N + 1, recorded as the exact rate 1/N; a value already present adds a provenance connection and does not grow
        the population. Every accepted value's three surfaces are compared pairwise (3 comparisons per acceptance)."""
        pop = len(self.train)
        steps, comparisons, connections = [], 0, 0
        queue = [v for s in self.train for v in (s - self.offset, s, s + self.offset)]
        accepted = set(self.train)
        i = 0
        while pop < target and i < len(queue) and self.spent < self.budget:
            n = queue[i]
            i += 1
            for op in BASE:
                for v in self._apply(op, n):
                    if v in accepted or v in self.values and v not in queue[i:]:
                        connections += 1
                        self._record(v, n, op, self.first.get(n, {}).get("seed", n), "0", -1)
                        continue
                    if pop >= target:
                        break
                    self._record(v, n, op, self.first.get(n, {}).get("seed", n), "0", -1)
                    steps.append({"N": pop, "rate": F(1, pop), "next": pop * (1 + F(1, pop))})
                    pop += 1
                    accepted.add(v)
                    queue.append(v)
                    comparisons += len(self.compare(v)["agree"])
        self.acceptance = {"population": pop, "steps": steps, "comparisons": comparisons, "connections": connections}
        return self.acceptance

    # -- SQLite persistence (the owner's EGOR uses SQLite; R14, R32)
    def save_sqlite(self, path):
        con = sqlite3.connect(path)
        cur = con.cursor()
        cur.executescript("""DROP TABLE IF EXISTS derivations; DROP TABLE IF EXISTS identities; DROP TABLE IF EXISTS ledger;
            CREATE TABLE derivations(value TEXT, parent TEXT, op TEXT, seed TEXT, surface TEXT, gen INTEGER);
            CREATE TABLE identities(name TEXT PRIMARY KEY, status TEXT, counterexample TEXT, tested INTEGER);
            CREATE TABLE ledger(i INTEGER PRIMARY KEY, body TEXT, hash TEXT);""")
        cur.executemany("INSERT INTO derivations VALUES (?,?,?,?,?,?)",
                        [(str(d["value"]), None if d["parent"] is None else str(d["parent"]), d["op"], str(d["seed"]),
                          d["surface"], d["gen"]) for ds in self.values.values() for d in ds])
        cur.executemany("INSERT INTO identities VALUES (?,?,?,?)",
                        [(k, v["status"], None if v["counterexample"] is None else str(v["counterexample"]), v["tested"])
                         for k, v in self.identities.items()])
        cur.executemany("INSERT INTO ledger VALUES (?,?,?)",
                        [(i, b, h) for i, (b, h) in enumerate(zip(self.ledger._records, self.ledger._hashes[1:]))])
        con.commit()
        con.close()

    @classmethod
    def load_sqlite(cls, path, **kw):
        con = sqlite3.connect(path)
        rows = con.execute("SELECT value, parent, op, seed, surface, gen FROM derivations").fetchall()
        seeds = sorted({int(v) for v, _, op, *_ in rows if op == "seed"})
        p = cls(seeds, **kw)
        p.values, p.first, p.origin = {}, {}, {}
        p.graph = {"nodes": {}, "edges": []}
        for v, par, op, seed, surf, gen in rows:
            d = {"value": int(v), "parent": None if par is None else int(par), "op": op, "seed": int(seed), "surface": surf, "gen": gen}
            if int(v) not in p.values:
                p.first[int(v)] = d
                p.graph["nodes"][v] = {"first_gen": gen, "op": op}
            p.values.setdefault(int(v), []).append(d)
            p.origin.setdefault(int(v), set()).add(int(seed))
            if par is not None:
                p.graph["edges"].append([par, v, op])
        for name, status, ce, tested in con.execute("SELECT name, status, counterexample, tested FROM identities"):
            if name in p.identities:
                p.identities[name].update(status=status, counterexample=None if ce is None else int(ce), tested=tested)
        led = con.execute("SELECT body, hash FROM ledger ORDER BY i").fetchall()
        p.ledger = Ledger.restore([b for b, _ in led], [h for _, h in led])
        con.close()
        return p

    def report(self):
        return {"values": len(self.values), "events": len(self.ledger), "ledger_ok": self.ledger.verify(),
                "spent": self.spent, "budget": self.budget, "growth": self.growth,
                "identities": {k: (v["status"], v["counterexample"]) for k, v in self.identities.items()},
                "heldout": getattr(self, "heldout_result", {}), "failures": len(self.failures),
                "invariants": self.invariants(), "connections": len(self.connections())}


def requirements():
    """R01-R35 -> the test that covers each (tests/test_panning_engine.py)."""
    names = ["three surfaces", "reciprocal growth", "exact fractions", "immutable ledger", "independent surface recursion",
             "three-pair comparison", "automatic replanting", "compression with provenance", "paths vs discoveries",
             "growth recalculated", "independent verification", "complete modular periods", "cross-domain transfer",
             "persistent learning", "complete execution records", "unsuccessful tests kept", "invariants",
             "status classification", "multidomain", "observation vs population growth", "new operators",
             "learned resolution", "connected seeds", "held-out testing", "minimal representation",
             "information-preserving transfer", "structural detection", "identity generation", "recursive identity testing",
             "novelty tracking", "counterexample learning", "knowledge graph", "evidence-based selection", "deduplication",
             "budgeted productive recursion"]
    return {f"R{i:02d}": n for i, n in enumerate(names, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("seeds", nargs="+", type=int)
    ap.add_argument("--generations", type=int, default=3)
    ap.add_argument("--budget", type=int, default=20000)
    ap.add_argument("--save")
    a = ap.parse_args()
    p = Panner(a.seeds, budget=a.budget)
    rep = p.run(a.generations)
    for k, v in rep.items():
        print(k, ":", v)
    if a.save:
        p.save(a.save)


if __name__ == "__main__":
    main()
