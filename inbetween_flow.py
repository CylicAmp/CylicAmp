#!/usr/bin/env python3
"""Inbetween Flow -- every computed result is kept and emitted as the next seed.

    seed -> calculation -> result -> new seed

Built 2026-11-29 from the pasted design that came with the Inbetween Flow arithmetic on 14,134,725,141: rejecting a
pattern does not erase its output; every result (hits, repeats, residues, factors, gaps, reversals) is kept with where it
came from, and becomes a seed itself. No result is dropped and none is given a meaning.

The calculations are the ones of the Inbetween Flow arithmetic (owner_work/TERMS.md, "Inbetween Flow"):
    blocks     the comma blocks (base 1000) added: 14|134|725|141 -> 1014
    digits     the digit sum: 33
    root       the digital root: 6
    mod37      the remainder by 37: 15
    mod73      the remainder by 73: 58
    factor     each prime factor (with repeats kept once per prime): 3, 23, 204851089
    flip       the number read backwards
    flip-gap   |n - flip(n)|
    flip-sum   n + flip(n)
Same loop shape as the owner's recursion loop (unified_operator.py, #235); this one keeps every repeat as a recorded hit.

    python3 inbetween_flow.py 14134725141                 one step, prints every result and its seed path
    python3 inbetween_flow.py 14134725141 --steps 3       three generations
    python3 inbetween_flow.py 1014 33 --steps 2 --save    also writes records/inbetween_flow/<seeds>.json
"""
import argparse
import json
import pathlib

from sympy import factorint

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "records" / "inbetween_flow"


def flip(n):
    return int(str(n)[::-1])


def blocks(n):
    s, out = str(n), 0
    while s:
        out += int(s[-3:])
        s = s[:-3]
    return out


def root(n):
    return 0 if n == 0 else 1 + (n - 1) % 9


CALCULATIONS = {
    "blocks": lambda n: [blocks(n)],
    "digits": lambda n: [sum(map(int, str(n)))],
    "root": lambda n: [root(n)],
    "mod37": lambda n: [n % 37],
    "mod73": lambda n: [n % 73],
    "factor": lambda n: sorted(factorint(n)) if n > 1 else [],
    "flip": lambda n: [flip(n)],
    "flip-gap": lambda n: [abs(n - flip(n))],
    "flip-sum": lambda n: [n + flip(n)],
}


def flow(seeds, steps=1, limit=10 ** 18):
    """Run the flow. Returns (ledger, seen): every event, and each value's first appearance.

    ledger entries: {"step", "from", "op", "value", "new"} -- "new" False marks a hit (the value was already seen);
    hits are kept, never dropped. Values above `limit` are recorded but not expanded (factoring cost), and flagged.
    """
    seen = {}
    ledger = []
    frontier = []
    for s in seeds:
        if s not in seen:
            seen[s] = {"step": 0, "from": None, "op": "seed"}
            frontier.append(s)
    for step in range(1, steps + 1):
        nxt = []
        for n in frontier:
            if n > limit:
                ledger.append({"step": step, "from": n, "op": "not-expanded", "value": None, "new": False})
                continue
            for op, f in CALCULATIONS.items():
                for v in f(n):
                    new = v not in seen
                    ledger.append({"step": step, "from": n, "op": op, "value": v, "new": new})
                    if new:
                        seen[v] = {"step": step, "from": n, "op": op}
                        nxt.append(v)
        frontier = nxt
    return ledger, seen


def path(seen, v):
    """the chain of calculations from a seed to v"""
    out = []
    while seen[v]["from"] is not None:
        out.append((seen[v]["op"], v))
        v = seen[v]["from"]
    out.append(("seed", v))
    return list(reversed(out))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("seeds", nargs="+", type=int)
    ap.add_argument("--steps", type=int, default=1)
    ap.add_argument("--save", action="store_true")
    a = ap.parse_args()
    ledger, seen = flow(a.seeds, a.steps)
    for e in ledger:
        tag = "new " if e["new"] else "hit "
        print(f"step {e['step']}  {e['from']} --{e['op']}--> {e['value']}  {tag}")
    print(f"\n{len(ledger)} results, {len(seen)} distinct values, {sum(1 for e in ledger if not e['new'])} hits")
    if a.save:
        OUT.mkdir(parents=True, exist_ok=True)
        f = OUT / ("_".join(map(str, a.seeds)) + f"_steps{a.steps}.json")
        f.write_text(json.dumps({"seeds": a.seeds, "steps": a.steps, "ledger": ledger,
                                 "seen": {str(k): v for k, v in seen.items()}}, indent=1) + "\n")
        print("wrote", f)


if __name__ == "__main__":
    main()
