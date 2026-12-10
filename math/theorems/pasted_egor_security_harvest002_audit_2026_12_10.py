# CLASS: AUDIT
"""
Audit of the pasted "EGOR SECURITY FARM -- HARVEST 002: Stateful Authorization -> Capability Propagation -> Revocation" (owner's message, 2026-12-10; kept as given in
records/pasted_egor_security_harvest002_as_given_2026_12_10.md). The owner's words with it: "run thru all my security work" -- that run is in
records/security_work_run_2026_12_10.md.

The engine arrived in the owner's next message (kept as security/farm/harvest002_engine.py, its receipt security/farm/harvest002_engine.json). It is run here,
and its counts are re-derived by a third implementation written from the paste's guard (dict holdings, frozenset rights, depth-first instead of breadth-first).
HARVEST 001 (the 32,835 assertions) and FARM-001..012 are still not in the repository.

RIGHT:
  * The engine, run: 114 reachable states (16 / 49 / 49 by epoch), 74 actions (12 grant + 12 delegate + 48 use + 2 revoke), 8,436 checks of step against its
    reference with 0 differences, 675 accepted, 7,761 denied, 50,616 mutation comparisons, unsafe accepts omit_trust 675, omit_epoch 140, omit_holder 110,
    omit_resource 110, omit_delegation_scope 88, omit_use_scope 88 -- every number of the paste. The third implementation gives the same counts exactly.
    The two agree on the whole transition relation (every reachable state and action: same next state, same answer), not only on the counts --
    the first null-control run showed counts alone cannot tell a delegation that overwrites from one that keeps the old slot.
    omit_trust = 675 = the accepted count because every accepted action has an untrusted twin that only that mutant lets through.
    "T" in the guard is the action's trusted flag.
  * 16 + 49 + 49 = 114 states; 114 x 74 = 8,436 transitions; 675 + 7,761 = 8,436; 675 / 8,436 = 8.0014% and 7,761 / 8,436 = 91.9986%; 8,436 x 6 = 50,616 mutation
    comparisons; 675 + 140 + 110 + 110 + 88 + 88 = 1,211.
  * Capability attenuation: subset is transitive, so a chain M_0 >= M_1 >= ... >= M_n gives M_n <= M_0 -- checked on every chain of length up to 5 over the 2 permission
    bits (4 sets). It holds by the definition of the chain (forced).
  * Revocation invariance: with the guard "e = e_current", an epoch counter that only increases, and capabilities that keep the epoch they were issued with (delegated
    copies included), every capability issued before a revocation is refused after it -- checked on the paper's finite model (2 holders, 1 resource, 2 bits, epochs 0, 1,
    2): every capability (u, r, M, e) with e < e_current is refused for every request, and a live one is refused beyond M and for the other holder.
    Forced by the guard; the three assumptions the paste states are the ones it needs. (The first null-control run showed the subset guard was not tested; it is now.)
  * The scope statement (finite model; no concurrency, vendor code or live systems) matches what such a check can show.
CONNECTION: the owner's API already uses the same revocation idea for refresh tokens -- security/api/auth_postgres.py lines 252 and 262 revoke the whole token family
  when a token is replayed (a family plays the role of the delegated descendants).
NOT COVERED BY THE CHECKS: one slot per principal, so a delegation REPLACES the receiver's capability. From (0, A = (0, read), B = (0, read+write)), A's
  delegation of read gives B (0, read): A, holding only read, removes B's write. Engine and reference both accept it; neither theorem speaks to it.

FALSIFICATION: any assertion failing.
"""
import itertools
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]

# the counts
assert 16 + 49 + 49 == 114 and 114 * 74 == 8436 and 675 + 7761 == 8436
assert round(675 / 8436 * 100, 4) == 8.0014 and round(7761 / 8436 * 100, 4) == 91.9986
assert 8436 * 6 == 50616 and 675 + 140 + 110 + 110 + 88 + 88 == 1211

# capability attenuation over the 2 permission bits
SETS = [frozenset(s) for n in range(3) for s in itertools.combinations("rw", n)]
assert len(SETS) == 4
for n in range(1, 6):
    for chain in itertools.product(SETS, repeat=n + 1):
        if all(chain[i + 1] <= chain[i] for i in range(n)):
            assert chain[-1] <= chain[0]

# revocation invariance on the finite model
HOLDERS, RESOURCES, EPOCHS = ("A", "B"), ("R",), (0, 1, 2)
CAPS = [(u, r, M, e) for u in HOLDERS for r in RESOURCES for M in SETS if M for e in EPOCHS]
REQUESTS = [(u, r, M) for u in HOLDERS for r in RESOURCES for M in SETS if M]


def permitted(cap, req, e_current):
    u, r, M, e = cap
    ru, rr, rM = req
    return u == ru and r == rr and rM <= M and e == e_current


for e_current in EPOCHS:
    for cap in CAPS:
        if cap[3] < e_current:
            assert not any(permitted(cap, req, e_current) for req in REQUESTS)          # revoked: refused for every request
        if cap[3] == e_current:
            assert permitted(cap, (cap[0], cap[1], cap[2]), e_current)                  # live: its own request is accepted
            assert not any(permitted(cap, (cap[0], cap[1], q), e_current) for q in SETS if q and not q <= cap[2])   # live: nothing beyond M
            assert not any(permitted(cap, (v, cap[1], cap[2]), e_current) for v in HOLDERS if v != cap[0])          # live: not for another holder
    delegated = [(v, r, N, e) for (u, r, M, e) in CAPS for v in HOLDERS for N in SETS if N and N <= M]
    assert all(not permitted(c, q, e_current) for c in delegated if c[3] < e_current for q in REQUESTS)   # descendants keep the stale epoch

# the engine, run
import runpy
from collections import Counter
E = runpy.run_path(str(ROOT / "security" / "farm" / "harvest002_engine.py"))
REP = E["run"]()
assert REP["reachable_states"] == 114 and REP["states_by_epoch"] == {0: 16, 1: 49, 2: 49} and REP["actions_per_state"] == 74
assert REP["counts"] == {"transition_checks": 8436, "accepted": 675, "denied": 7761, "mutation_comparisons": 50616}
assert REP["unsafe_mutant_accepts"] == {"omit_trust": 675, "omit_epoch": 140, "omit_holder": 110, "omit_resource": 110, "omit_delegation_scope": 88, "omit_use_scope": 88}
assert Counter(a[0] for a in E["ACTIONS"]) == {"grant": 12, "delegate": 12, "use": 48, "revoke": 2}

# a third implementation from the paste's guard
RS = {1: frozenset("r"), 2: frozenset("w"), 3: frozenset("rw")}
ACTS = []
for T in (False, True):
    ACTS += [dict(kind="grant", T=T, tgt=g, M=RS[m]) for g in "AB" for m in RS]
    ACTS += [dict(kind="delegate", T=T, frm=g, tgt="B" if g == "A" else "A", M=RS[m]) for g in "AB" for m in RS]
    ACTS += [dict(kind="use", T=T, req=q, own=o, M=RS[m], res=x) for q in "AB" for o in "AB" for m in RS for x in (False, True)]
    ACTS.append(dict(kind="revoke", T=T))


def apply(state, a, drop=None):
    e, hold = state[0], dict(state[1])
    ok = lambda name, cond: cond or drop == name
    if not ok("trust", a["T"]) or e == 2:
        return state, False
    if a["kind"] == "revoke":
        return (e + 1, state[1]), True
    if a["kind"] == "grant":
        hold[a["tgt"]] = (e, a["M"])
        return (e, frozenset(hold.items())), True
    holder = a["frm"] if a["kind"] == "delegate" else a["own"]
    if holder not in hold:
        return state, False
    ie, M = hold[holder]
    if not ok("epoch", ie == e):
        return state, False
    if a["kind"] == "use":
        if not ok("holder", a["req"] == holder) or not ok("resource", a["res"]):
            return state, False
        return state, ok("use_scope", a["M"] <= M)
    if not ok("delegation_scope", a["M"] <= M):
        return state, False
    hold[a["tgt"]] = (e, a["M"])
    return (e, frozenset(hold.items())), True


start = (0, frozenset())
seen, todo, cnt, hit = {start}, [start], Counter(), Counter()
while todo:
    s = todo.pop()
    for a in ACTS:
        nxt, acc = apply(s, a)
        cnt[acc] += 1
        if nxt not in seen:
            seen.add(nxt)
            todo.append(nxt)
        for d in ("trust", "epoch", "holder", "resource", "delegation_scope", "use_scope"):
            hit[d] += apply(s, a, d)[1] and not acc
assert len(ACTS) == 74 and len(seen) == 114 and Counter(s[0] for s in seen) == {0: 16, 1: 49, 2: 49}
assert (cnt[True], cnt[False]) == (675, 7761)
assert dict(hit) == {"trust": 675, "epoch": 140, "holder": 110, "resource": 110, "delegation_scope": 88, "use_scope": 88}

# the full transition relation, not only the counts: every reachable state and every action give the same next state and answer
AB = "AB"


def conv_state(s):
    e, *slots = s
    return (e, frozenset((AB[i], (tok[0], RS[tok[1]])) for i, tok in enumerate(slots) if tok is not None))


def conv_action(a):
    kind, T, who, tgt, r, match = a
    if kind == "grant":
        return dict(kind=kind, T=T, tgt=AB[tgt], M=RS[r])
    if kind == "delegate":
        return dict(kind=kind, T=T, frm=AB[who], tgt=AB[tgt], M=RS[r])
    if kind == "use":
        return dict(kind=kind, T=T, req=AB[who], own=AB[tgt], M=RS[r], res=match)
    return dict(kind=kind, T=T)


assert sorted(map(repr, map(conv_action, E["ACTIONS"]))) == sorted(map(repr, ACTS))
eseen, etodo = {E["INITIAL"]}, [E["INITIAL"]]
while etodo:
    s = etodo.pop()
    for a in E["ACTIONS"]:
        nxt, acc = E["step"](s, a)
        assert apply(conv_state(s), conv_action(a)) == (conv_state(nxt), acc)
        if nxt not in eseen:
            eseen.add(nxt)
            etodo.append(nxt)
assert {conv_state(s) for s in eseen} == seen

# not covered: a delegation replaces the receiver's capability
s0, act = (0, (0, 1), (0, 3)), ("delegate", True, 0, 1, 1, True)
assert E["step"](s0, act) == E["reference"](s0, act) == ((0, (0, 1), (0, 1)), True)

# the connection in the owner's API
src = (ROOT / "security" / "api" / "auth_postgres.py").read_text().splitlines()
assert "_revoke_token_family(family_id, db)" in src[251] and "_revoke_token_family(family_id, db)" in src[261]
print("HARVEST 002: the engine reproduces every count, and a third implementation agrees; attenuation and revocation right; a delegation replaces the receiver's capability")
print("all assertions passed")
