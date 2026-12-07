#!/usr/bin/env python3
"""Panning engine P04 -- the owner's EGOR panning requirements R01-R35, built on inbetween_flow.py.

Built 2026-12-04 from the owner's P04 audit (35 requirements), rebuilt the same day after an adversarial review found
helpers that the run never called and tests that passed with their feature removed. Each requirement is now part of
`run()` and has a test in tests/test_panning_engine.py (test_Rxx_...) that fails when the feature is broken.

Status labels follow records/HANDOFF_UNIFIED_2026_12_02.md, section 1.2: a finite pass is EXECUTED (never PROVEN);
FAILED carries its counterexample; OPEN means not yet tested; a known proof is kept as a separate `reference` field.

    python3 panning_engine.py 14134725141 246 57 1089 --generations 3
    python3 panning_engine.py 246 --accept 101                  the owner's EGOR controller: N -> N + 1 per new value
"""
import argparse
import hashlib
import itertools
import json
import math
import pathlib
import sqlite3
from fractions import Fraction as F

from sympy import factorint, isprime

DOMAINS = (9, 37, 73, 333)                                   # R19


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


def mod_by_digits(n, m):
    """n mod m read digit by digit (Horner), independent of % on the whole number."""
    r = 0
    for ch in str(n):
        r = (10 * r + int(ch)) % m
    return r


def factors(n):
    return sorted(factorint(n)) if n > 1 else []


def factors_certified(n):
    """Second implementation for large n: the factorization is accepted only if its prime powers multiply back to n and each
    base is prime (unique factorization); a wrong factorization yields [-1], which cannot equal the primary's list."""
    f = factorint(n)
    ok = math.prod(p ** e for p, e in f.items()) == n and all(isprime(p) for p in f)
    return sorted(f) if ok else [-1]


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
    "factor": (factors, lambda n: factors_trial(n) if n < 10 ** 12 else factors_certified(n)),
}
for _m in DOMAINS:
    BASE[f"mod{_m}"] = ((lambda m: lambda n: [n % m])(_m), (lambda m: lambda n: [mod_by_digits(n, m)])(_m))

SHAPES = {                                                    # R31: shapes a refined identity can exclude
    "n not ending in 0": lambda n: n % 10 != 0, "n not divisible by 3": lambda n: n % 3 != 0,
    "n not divisible by 11": lambda n: n % 11 != 0, "n odd": lambda n: n % 2 == 1,
}
ALMOST_TRUE = 6                                               # an identity that passed 5 values before failing is worth refining


def _digest(st):
    """sha256 of every saved field except the ledger itself (the ledger carries this digest in its last checkpoint)."""
    body = json.loads(json.dumps({k: v for k, v in st.items() if k != "ledger"}, default=str))
    return hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()


KNOWN_PROOFS = {                                              # references, not certificates (status stays EXECUTED)
    "root(flip n) = root n": "10 = 1 mod 9", "flip-gap n = 0 mod 9": "10 = 1 mod 9",
    "digits n = n mod 9 (mod 9)": "10 = 1 mod 9", "blocks n = n (mod 999)": "1000 = 1 mod 999",
    "blocks n = n (mod 37)": "37 | 999",
}


# ---------------------------------------------------------------- immutable ledger (R04, R15)
class Ledger:
    """Append-only and hash-chained; every kind of event goes in (derivations, failures, identity results, growth)."""

    def __init__(self):
        self._records, self._hashes = [], ["0" * 64]

    def append(self, rec):
        body = json.dumps(rec, sort_keys=True, default=str)
        h = hashlib.sha256((self._hashes[-1] + body).encode()).hexdigest()
        self._records.append(body)
        self._hashes.append(h)
        return h

    def verify(self):
        if len(self._records) != len(self._hashes) - 1 or self._hashes[0] != "0" * 64:
            return False
        h = "0" * 64
        for body, want in zip(self._records, self._hashes[1:]):
            h = hashlib.sha256((h + body).encode()).hexdigest()
            if h != want:
                return False
        return True

    @classmethod
    def restore(cls, bodies, hashes, tip, length):
        L = cls()
        L._records, L._hashes = list(bodies), ["0" * 64] + list(hashes)
        if not L.verify() or len(L) != length or L.tip != tip:
            raise ValueError("ledger does not verify against its stored tip and length")
        return L

    def records(self, kind=None):
        recs = [json.loads(b) for b in self._records]
        return [r for r in recs if kind is None or r.get("kind") == kind]

    @property
    def tip(self):
        return self._hashes[-1]

    def __len__(self):
        return len(self._records)


# ---------------------------------------------------------------- growth (R02, R10, R20), periods (R12), transfer (R13, R26)
def capacity(gen, base=8):
    """Expanded population in generation g: base * g, so it grows by exactly 1/g per generation (n(1 + 1/n) = n + 1)."""
    return base * gen


def window(n):
    """Observation surfaces relative to n: (1 - 1/n, 1, 1 + 1/n) -- separate from the population (R20)."""
    return (1 - F(1, n), F(1), 1 + F(1, n))


def period(x, mult, m):
    """Cycle length of x under x -> mult x mod m; None when x is preperiodic (never returns)."""
    seen, y, k = {}, x % m, 0
    while y not in seen:
        seen[y], y, k = k, y * mult % m, k + 1
    return k - seen[y] if seen[y] == 0 else None


def transfer(mult, domains=DOMAINS):
    """x -> mult x carried to each domain keeps the information there iff it is a permutation, i.e. gcd(mult, m) = 1."""
    out = {}
    for m in domains:
        perm = len({mult * x % m for x in range(m)}) == m
        out[m] = {"permutation": perm, "gcd": math.gcd(mult, m), "order": period(1, mult, m) if perm else None}
    return out


# ---------------------------------------------------------------- the engine
class Panner:
    def __init__(self, seeds, offset=None, base=8, budget=20000, holdout=0.25, known=(), generate=True):
        seeds = sorted(set(seeds))
        if min(seeds) < 1:
            raise ValueError("seeds must be positive")
        self.ledger = Ledger()
        self.base, self.budget, self.spent, self.gen, self.generate = base, budget, 0, 0, generate
        self.values, self.first, self.origin = {}, {}, {}
        self.failures, self.counterexamples, self.growth, self.comparisons = [], [], [], []
        self.graph = {"nodes": {}, "edges": []}
        self.known = set(known)                                   # R30: identities already known (persisted)
        self.novel = []
        self.heldout_result = {}
        self.acceptance, self.transfers = None, {}                # set by accept_run() and run(); present on every engine
        self.children = {}                                        # n -> [(op, v)] from its one expansion (R34)
        self.cache = {}                                           # (n, op) -> outputs: every operation is applied once (R34)
        self._seen, self._accepts = set(), set()                  # (parent, op, value) derived; (value, parent, N) accepted
        cut = max(1, int(len(seeds) * (1 - holdout))) if len(seeds) > 1 else 1
        self.train, self.held = seeds[:cut], seeds[cut:]          # R24: held seeds stay out until heldout()
        self._hv = None
        self.offset = offset if offset is not None else self.learn_resolution(self.train)[0]     # R22: learned, then planted
        offset = self.offset
        self.lanes = {(s, side): set() for s in self.train for side in "-0+"}     # R05: per-lane seen sets
        self.frontier = {}
        for s in self.train:
            self._record(s, None, "seed", s, "0", 0)
            self.lanes[(s, "0")].add(s)
            self.frontier[(s, "0")] = [s]
            for side, v in (("-", s - offset), ("+", s + offset)):
                if v >= 0:
                    self._record(v, s, f"surface{side}{offset}", s, side, 0)
                    self.lanes[(s, side)].add(v)
                    self.frontier[(s, side)] = [v]
        self.operators = dict(BASE)
        if generate:
            self.generate_operators()                             # R21
        self.identities = {}
        self._hand_identities()
        self.generate_identities()                                # R28

    # -- bookkeeping
    def _record(self, value, parent, op, seed, surface, gen):
        d = {"value": value, "parent": parent, "op": op, "seed": seed, "surface": surface, "gen": gen}
        new = value not in self.values
        self.values.setdefault(value, []).append(d)               # R08 / R34: one entry per value, every derivation kept
        self.origin.setdefault(value, set()).add(seed)
        if new:
            self.first[value] = d
            self.graph["nodes"][str(value)] = {"first_gen": gen, "op": op}
        if parent is not None:
            self.graph["edges"].append([str(parent), str(value), op])
            self._seen.add((parent, op, value))
        self.ledger.append({"kind": "derivation", **d, "new": new})
        return new

    def _apply(self, op, n):
        a, b = self.operators[op]
        x, y = a(n), b(n)
        self.spent += 1
        if x != y:                                                 # R11
            f = {"kind": "verification", "op": op, "input": n, "a": x, "b": y}
            self.failures.append(f)
            self.ledger.append(f)
        return x

    def _outputs(self, op, n):
        """R34: an operation on a value is applied (and paid for) once, whoever asks: step() or accept_run()."""
        if (n, op) not in self.cache:
            self.cache[(n, op)] = self._apply(op, n)
        return self.cache[(n, op)]

    # -- operators (R21) and identities (R18, R28, R29, R31)
    def generate_operators(self, names=("digits", "root", "flip", "mod9", "mod37")):
        made = []
        for p, q in itertools.permutations(names, 2):
            name = f"{q}.{p}"                                     # q applied after p
            fa, fb = self.operators[p], self.operators[q]
            self.operators[name] = ((lambda fa, fb: lambda n: [v for u in fa[0](n) for v in fb[0](u)])(fa, fb),
                                    (lambda fa, fb: lambda n: [v for u in fa[1](n) for v in fb[1](u)])(fa, fb))
            made.append(name)
        return made

    def _add_identity(self, name, test, origin):
        if name not in self.identities:
            self.identities[name] = {"test": test, "status": "OPEN", "tested": set(), "per_gen": [], "counterexample": None,
                                     "reference": KNOWN_PROOFS.get(name), "origin": origin, "domain": None}

    def _hand_identities(self):
        hand = {
            "root(flip n) = root n": lambda n: root(flip(n)) == root(n),
            "flip-gap n = 0 mod 9": lambda n: abs(n - flip(n)) % 9 == 0,
            "digits n = n mod 9 (mod 9)": lambda n: digits(n) % 9 == n % 9,
            "blocks n = n (mod 999)": lambda n: blocks(n) % 999 == n % 999,
            "blocks n = n (mod 37)": lambda n: blocks(n) % 37 == n % 37,
            "flip-sum n = 0 mod 11": lambda n: (n + flip(n)) % 11 == 0,
            "n = flip(flip n)": lambda n: flip(flip(n)) == n,
        }
        for name, f in hand.items():
            self._add_identity(name, f, "hand")

    def generate_identities(self, mods=(3, 9, 11, 37)):
        """R28: every pair of single-valued operators and every modulus d gives the candidate op1(n) = op2(n) mod d."""
        single = [k for k in self.operators if k != "factor"]
        for (p, q), d in itertools.product(itertools.combinations(single, 2), mods):
            fp, fq = self.operators[p][0], self.operators[q][0]
            self._add_identity(f"{p} n = {q} n (mod {d})",
                               (lambda fp, fq, d: lambda n: fp(n)[0] % d == fq(n)[0] % d)(fp, fq, d), "generated")

    def held_values(self):
        """R24: the held seeds and every calculation of them -- kept out of training, used only by heldout()."""
        if self._hv is None or self._hv[0] != tuple(self.held):
            self._hv = (tuple(self.held), sorted({v for s in self.held for op in BASE for v in BASE[op][0](s)} | set(self.held)))
        return self._hv[1]

    def test_identities(self, values, gen):
        """R29: each identity is tested on the values new to it this generation; counted by distinct value and generation."""
        for name, rec in self.identities.items():
            if rec["status"] == "FAILED":
                continue
            fresh = [n for n in values if n >= 1 and n not in rec["tested"] and (rec["domain"] is None or rec["domain"](n))]
            if not fresh:
                continue
            for n in fresh:
                rec["tested"].add(n)
                if not rec["test"](n):
                    rec["status"], rec["counterexample"] = "FAILED", n
                    self.counterexamples.append((name, n))                    # R31
                    f = {"kind": "identity", "name": name, "counterexample": n, "gen": gen}
                    self.failures.append(f)                                     # R16
                    self.ledger.append(f)
                    break
            else:
                rec["status"] = "EXECUTED"                                      # R18: a finite pass, never PROVEN
            rec["per_gen"].append(gen)
        self._learn_from_counterexamples()

    def _add_refined(self, base_name, shape):
        name = f"{base_name} ({shape})"
        if name not in self.identities and base_name in self.identities:
            self._add_identity(name, self.identities[base_name]["test"], "refined")
            self.identities[name]["domain"] = SHAPES[shape]
        return name

    def _learn_from_counterexamples(self):
        """R31: an identity that passed ALMOST_TRUE - 1 values and then failed is restated on each shape that excludes its
        counterexample, and tried again from scratch (refined identities are not refined again)."""
        for name, rec in list(self.identities.items()):
            if rec["status"] == "FAILED" and rec["origin"] != "refined" and len(rec["tested"]) >= ALMOST_TRUE:
                for shape, inside in SHAPES.items():
                    if not inside(rec["counterexample"]):
                        self._add_refined(name, shape)

    # -- one generation (R01, R02, R05, R06, R07, R10, R20, R33, R35)
    def step(self, gen):
        self.gen = gen
        cap = capacity(gen, self.base)
        before = len(self.values)
        ev = lambda n: (-len(self.values.get(n, [])), n)                             # R33: most evidence first
        lanes = sorted(self.frontier, key=lambda k: (k[0], "-0+".index(k[1])))
        per = {k: sorted(self.frontier[k], key=ev) for k in lanes}
        queue = [(k, per[k][0]) for k in lanes if per[k]]                             # R01: every surface gets a turn
        queue += sorted(((k, n) for k in lanes for n in per[k][1:]), key=lambda kn: ev(kn[1]))
        nxt = {key: [] for key in self.lanes}
        expanded = 0
        for key, n in queue:
            if expanded >= cap or self.spent + len(self.operators) > self.budget:     # R35: budget per operation
                nxt[key].append(n)                                                    # waiting, not dropped
                continue
            seed, side = key
            if n in self.children:                                # R34: a value is expanded once; other lanes reuse it
                for op, v in self.children.get(n, []):
                    if v >= 0:
                        self._record(v, n, op, seed, side, gen)                       # R23: this lane's seed reaches v too
                        if v not in self.lanes[key]:                                  # R05: the lane still grows
                            self.lanes[key].add(v)
                            nxt[key].append(v)
                continue
            expanded += 1
            kids = []
            for op in self.operators:
                for v in self._outputs(op, n):
                    self._record(v, n, op, seed, side, gen)
                    kids.append((op, v))
                    if v >= 0 and v not in self.lanes[key]:                           # R05: per-lane replanting
                        self.lanes[key].add(v)
                        nxt[key].append(v)                                            # R07
            self.children[n] = kids
            self.comparisons.append({"gen": gen, "value": n, **self.compare(n)})      # R06
        self.frontier = {k: sorted(set(v)) for k, v in nxt.items() if v}
        added = len(self.values) - before
        prev = self.growth[-1]["expanded"] if self.growth else None
        g = {"kind": "growth", "gen": gen, "capacity": cap, "expanded": expanded, "added": added,
             "rate": F(expanded - prev, prev) if prev else None, "target": F(1, gen - 1) if gen > 1 else None,   # R10
             "window": [str(x) for x in window(gen - 1)] if gen > 1 else None}                                    # R20
        self.growth.append(g)
        self.ledger.append(g)
        held = set(self.held_values())
        train_values = [v for v in self.values if v not in held]                      # R24: held calculations never train
        self.test_identities(train_values, gen)                                       # R29
        return added

    def compare(self, n):
        """R06: compare n's three surfaces (n - k, n, n + k) pairwise on every base calculation; negatives skipped."""
        k = self.offset
        vals = {"-": n - k, "0": n, "+": n + k}
        res = {s: {op: BASE[op][0](v) for op in BASE} for s, v in vals.items() if v >= 0}
        return {"agree": {a + b: sorted(op for op in BASE if res[a][op] == res[b][op])
                          for a, b in (("-", "0"), ("0", "+"), ("-", "+")) if a in res and b in res}}

    def run(self, generations=3):
        for g in range(self.gen + 1, self.gen + generations + 1):
            added = self.step(g)
            if added == 0 or self.spent + len(self.operators) > self.budget:         # R35: productive / budget
                self.ledger.append({"kind": "stop", "gen": g, "reason": "no new values" if added == 0 else "budget"})
                break
        self.heldout()
        self.track_novelty()
        self.transfers = {m: transfer(m) for m in (2, 3, 10, 26)}                    # R13 / R26
        return self.report()

    # -- learning (R17, R22, R23, R24, R25, R27, R30)
    def heldout(self):
        """R24: identities that passed on training values are tested on the held seeds and their calculations."""
        held_vals = self.held_values()
        res = {}
        for name, rec in self.identities.items():
            if rec["status"] != "EXECUTED":
                continue
            bad = [n for n in held_vals if n >= 1 and (rec["domain"] is None or rec["domain"](n)) and not rec["test"](n)]
            res[name] = not bad
            if bad:
                rec["status"], rec["counterexample"] = "FAILED", bad[0]
                self.counterexamples.append((name, bad[0]))
                f = {"kind": "heldout", "name": name, "counterexample": bad[0]}
                self.failures.append(f)
                self.ledger.append(f)
        self.heldout_result = res
        return res

    def invariants(self):
        """R17: divisibilities of a calculation's output that hold on every value seen."""
        out = {}
        for op in ("flip-gap", "flip-sum", "blocks"):
            outs = [BASE[op][0](n)[0] for n in self.values if n > 0]
            for d in (3, 9, 11, 37):
                if outs and all(v % d == 0 for v in outs):
                    out[f"{op} = 0 mod {d}"] = len(outs)
        return out

    def learn_resolution(self, sample, offsets=(1, 2, 3)):
        """R22: the surface offset whose outer surfaces disagree on the most calculations (ties: the smaller offset)."""
        score = {k: sum(sum(1 for op in BASE if BASE[op][0](n - k) != BASE[op][0](n + k)) for n in sample if n - k >= 0)
                 for k in offsets}
        return max(score, key=lambda k: (score[k], -k)), score

    def connections(self):
        """R23: values reached from two or more different original seeds."""
        return {v: sorted(s) for v, s in self.origin.items() if len(s) > 1}

    def minimal_path(self, v):
        """R25: shortest derivation [seed, ..., v] from an original seed."""
        seeds = set(self.train)
        back = {}
        for p, c, op in self.graph["edges"]:
            back.setdefault(int(c), []).append(int(p))
        prev, frontier = {v: None}, [v]
        while frontier:
            nxt = []
            for x in frontier:
                if x in seeds:
                    path = [x]
                    while prev[path[-1]] is not None:
                        path.append(prev[path[-1]])
                    return path
                for p in back.get(x, []):
                    if p not in prev:
                        prev[p] = x
                        nxt.append(p)
            frontier = nxt
        return None

    def structures(self):
        """R27: fixed points of root, digits and flip, and flip 2-cycles, among the values seen."""
        fixed = {op: sorted(n for n in self.values if n > 0 and BASE[op][0](n) == [n])[:20] for op in ("root", "digits", "flip")}
        cycles = sorted({tuple(sorted((n, flip(n)))) for n in self.values if n > 0 and n % 10 and flip(n) != n})
        return {"fixed": fixed, "flip 2-cycles": cycles[:20]}

    def track_novelty(self):
        """R30: identities that passed and are not in the known set; they join it (persisted)."""
        failed = {k for k, v in self.identities.items() if v["status"] == "FAILED"}
        self.novel = [k for k in self.novel if k not in failed]                   # falsified by a later run: no longer novel
        self.known -= failed
        new = sorted(k for k, v in self.identities.items() if v["status"] == "EXECUTED" and k not in self.known)
        self.novel.extend(new)
        self.known |= set(new)
        return new

    def select(self, k=5):
        """R33: values with the most derivations (most evidence) first."""
        return sorted(self.values, key=lambda v: (-len(self.values[v]), v))[:k]

    # -- the owner's EGOR P04 controller: one accepted value = one step N -> N + 1
    def accept_run(self, target=101):
        """Accepted population = the training seeds; each new value is one step N -> N + 1; a value already accepted is a
        repeat (provenance only). Idempotent: operations already applied (by step() or an earlier call) are read from the
        cache, derivations and accept events already in the ledger are not written again."""
        accepted = set(self.train)
        pop = len(accepted)
        steps, comparisons, connections = [], 0, 0
        queue, i = sorted(accepted), 0
        while pop < target and i < len(queue):
            n = queue[i]
            if any((n, op) not in self.cache for op in BASE) and self.spent + len(BASE) > self.budget:   # R35
                break
            i += 1
            for op in BASE:
                for v in self._outputs(op, n):
                    new = v not in accepted
                    if new and pop >= target:
                        continue
                    if (n, op, v) not in self._seen:
                        seed = n if n in self.train else self.first.get(n, {}).get("seed", n)   # a seed is credited to itself
                        self._record(v, n, op, seed, "0", -1)
                    if not new:
                        connections += 1
                        continue
                    steps.append({"N": pop, "rate": F(1, pop), "next": pop * (1 + F(1, pop)), "value": v})
                    if (v, n, pop) not in self._accepts:
                        self._accepts.add((v, n, pop))
                        self.ledger.append({"kind": "accept", "value": v, "parent": n, "N": pop})
                    pop += 1
                    accepted.add(v)
                    queue.append(v)
                    comparisons += len(self.compare(v)["agree"])
        self.acceptance = {"population": pop, "steps": steps, "comparisons": comparisons, "connections": connections}
        return self.acceptance

    # -- persistence: the ledger is the source of truth (R04, R14, R15, R32)
    def state(self):
        return {"train": self.train, "held": self.held, "offset": self.offset, "base": self.base, "budget": self.budget,
                "spent": self.spent, "gen": self.gen, "generate": self.generate, "operators": sorted(self.operators),
                "frontier": [[k[0], k[1], v] for k, v in self.frontier.items()],
                "lanes": [[k[0], k[1], sorted(v)] for k, v in self.lanes.items()],
                "identity_order": list(self.identities),
                "expanded": {str(n): {o: v for (m, o), v in self.cache.items() if m == n} for n in sorted({m for m, _ in self.cache})},
                "identities": {k: {"status": v["status"], "counterexample": v["counterexample"], "tested": sorted(v["tested"]),
                                   "per_gen": v["per_gen"]} for k, v in self.identities.items()},
                "counterexamples": self.counterexamples, "known": sorted(self.known), "novel": self.novel,
                "heldout": self.heldout_result,
                "ledger": {"bodies": self.ledger._records, "hashes": self.ledger._hashes[1:], "tip": self.ledger.tip,
                           "length": len(self.ledger)}}

    def checkpoint(self):
        """Seal everything that is not itself a ledger record: the digest of the saved fields goes into the chain."""
        self.ledger.append({"kind": "checkpoint", "state_sha": _digest(self.state()), "events": len(self.ledger)})
        return self.ledger.tip

    def save(self, path):
        """Returns the ledger tip: keep it outside this file (an anchor). Without an anchor the file is only checked against
        itself: the chain must verify, the last record must be the checkpoint, and the checkpoint must match the stored
        fields. A forger who edits ANY record (or only one derivation value, or the order of records) and then rebuilds
        the hash chain, the stored tip and the stored length -- and the checkpoint digest, if a stored field changed -- gives
        a self-consistent file that loads with a different state: the ledger is not cross-checked against the stored fields.
        Only an anchor kept elsewhere detects that."""
        tip = self.checkpoint()
        pathlib.Path(path).write_text(json.dumps(self.state(), default=str) + "\n")
        return tip

    @classmethod
    def _from_state(cls, st, anchor=None):
        try:
            return cls._restore(st, anchor)
        except (KeyError, TypeError, AttributeError, IndexError) as e:           # damaged structure is a refusal too
            raise ValueError(f"malformed saved state: {type(e).__name__}: {e}") from e

    @classmethod
    def _restore(cls, st, anchor=None):
        L = Ledger.restore(st["ledger"]["bodies"], st["ledger"]["hashes"], st["ledger"]["tip"], st["ledger"]["length"])
        if anchor is not None and L.tip != anchor:
            raise ValueError("ledger tip differs from the external anchor")
        recs = L.records()
        if not recs or recs[-1]["kind"] != "checkpoint" or recs[-1]["events"] != len(recs) - 1:
            raise ValueError("the ledger does not end with its checkpoint")
        if recs[-1]["state_sha"] != _digest(st):
            raise ValueError("saved fields differ from the last checkpoint in the ledger")
        p = cls(st["train"] + st["held"], offset=st["offset"], base=st["base"], budget=st["budget"], known=st["known"],
                generate=st["generate"])
        if sorted(p.operators) != st["operators"]:
            raise ValueError("operator set differs from the saved one")
        p.train, p.held = st["train"], st["held"]
        p.values, p.first, p.origin, p.failures, p.growth, p.children = {}, {}, {}, [], [], {}
        p.graph = {"nodes": {}, "edges": []}
        order = []
        p.cache, p._seen, p._accepts = {}, set(), set()
        for n, ops in st["expanded"].items():
            for o, vals in ops.items():
                p.cache[(int(n), o)] = list(vals)
        for r in recs:                                            # rebuild everything from the verified ledger
            if r["kind"] == "accept":
                p._accepts.add((r["value"], r["parent"], r["N"]))
            if r["kind"] == "derivation":
                d = {k: r[k] for k in ("value", "parent", "op", "seed", "surface", "gen")}
                if d["value"] not in p.values:
                    p.first[d["value"]] = d
                    p.graph["nodes"][str(d["value"])] = {"first_gen": d["gen"], "op": d["op"]}
                p.values.setdefault(d["value"], []).append(d)
                p.origin.setdefault(d["value"], set()).add(d["seed"])
                if d["parent"] is not None:
                    p._seen.add((d["parent"], d["op"], d["value"]))
                    p.graph["edges"].append([str(d["parent"]), str(d["value"]), d["op"]])
                    if d["gen"] >= 1:
                        kids = p.children.setdefault(d["parent"], [])
                        if (d["op"], d["value"]) not in kids:
                            kids.append((d["op"], d["value"]))
                            if len(kids) == 1:
                                order.append((d["gen"], d["parent"]))
            elif r["kind"] in ("verification", "identity", "heldout"):
                p.failures.append(r)
            elif r["kind"] == "growth":
                r = dict(r)
                for k in ("rate", "target"):
                    r[k] = None if r[k] in (None, "None") else F(r[k])
                p.growth.append(r)
        p.offset = st["offset"]
        p.comparisons = [{"gen": g, "value": n, **p.compare(n)} for g, n in order]                  # R06, recomputed
        ledger_cx = {(f["name"], f["counterexample"]) for f in p.failures if f["kind"] in ("identity", "heldout")}
        for name in st["identity_order"]:                                                            # refined, in creation order
            for shape in SHAPES:
                if name.endswith(f" ({shape})"):
                    p._add_refined(name[:-len(f" ({shape})")], shape)
        for name, rec in st["identities"].items():
            if name not in p.identities:
                raise ValueError(f"unknown identity {name}")
            if rec["status"] == "FAILED" and (name, rec["counterexample"]) not in ledger_cx:
                raise ValueError(f"identity {name} FAILED without a ledger record")
            if rec["status"] != "FAILED" and any(n == name for n, _ in ledger_cx):
                raise ValueError(f"identity {name} has a ledger counterexample but is stored as {rec['status']}")
            p.identities[name].update(status=rec["status"], counterexample=rec["counterexample"],
                                      tested=set(rec["tested"]), per_gen=list(rec["per_gen"]))
        if list(p.identities) != st["identity_order"]:
            raise ValueError("identity set or order differs from the saved one")
        p.counterexamples = [tuple(c) for c in st["counterexamples"]]
        p.ledger, p.spent, p.gen, p.novel = L, st["spent"], st["gen"], st["novel"]
        p.frontier = {(s, side): v for s, side, v in st["frontier"]}
        p.lanes = {(s, side): set(v) for s, side, v in st["lanes"]}
        p.heldout_result = st["heldout"]
        return p

    @classmethod
    def load(cls, path, anchor=None):
        return cls._from_state(json.loads(pathlib.Path(path).read_text()), anchor)

    def save_sqlite(self, path):
        tip = self.checkpoint()
        con = sqlite3.connect(path)
        con.executescript("DROP TABLE IF EXISTS ledger; DROP TABLE IF EXISTS meta;"
                          "CREATE TABLE ledger(i INTEGER PRIMARY KEY, body TEXT, hash TEXT);"
                          "CREATE TABLE meta(k TEXT PRIMARY KEY, v TEXT);")
        con.executemany("INSERT INTO ledger VALUES (?,?,?)",
                        [(i, b, h) for i, (b, h) in enumerate(zip(self.ledger._records, self.ledger._hashes[1:]))])
        st = self.state()
        del st["ledger"]["bodies"], st["ledger"]["hashes"]
        con.execute("INSERT INTO meta VALUES ('state', ?)", (json.dumps(st, default=str),))
        con.commit()
        con.close()
        return tip

    @classmethod
    def load_sqlite(cls, path, anchor=None):
        if not pathlib.Path(path).is_file():                                      # sqlite3.connect would create an empty file
            raise FileNotFoundError(path)
        con = sqlite3.connect(path)
        rows = con.execute("SELECT body, hash FROM ledger ORDER BY i").fetchall()
        st = json.loads(con.execute("SELECT v FROM meta WHERE k = 'state'").fetchone()[0])
        con.close()
        st["ledger"]["bodies"], st["ledger"]["hashes"] = [b for b, _ in rows], [h for _, h in rows]
        return cls._from_state(st, anchor)

    def report(self):
        status = {}
        for v in self.identities.values():
            status[v["status"]] = status.get(v["status"], 0) + 1
        return {"values": len(self.values), "events": len(self.ledger), "ledger_ok": self.ledger.verify(), "spent": self.spent,
                "budget": self.budget, "offset": self.offset, "operators": len(self.operators),
                "growth": [(g["gen"], g["expanded"], str(g["rate"])) for g in self.growth], "identity_status": status,
                "heldout": sum(self.heldout_result.values()), "failures": len(self.failures),
                "invariants": self.invariants(), "connections": len(self.connections()), "novel": len(self.novel)}


def requirements():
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
    ap.add_argument("--budget", type=int, default=50000)
    ap.add_argument("--accept", type=int)
    ap.add_argument("--save")
    a = ap.parse_args()
    p = Panner(a.seeds, budget=a.budget, holdout=0 if a.accept else 0.25)
    if a.accept:
        r = p.accept_run(a.accept)
        print({k: (len(v) if k == "steps" else v) for k, v in r.items()})
    else:
        for k, v in p.run(a.generations).items():
            print(k, ":", v)
    if a.save:
        p.save(a.save)


if __name__ == "__main__":
    main()
