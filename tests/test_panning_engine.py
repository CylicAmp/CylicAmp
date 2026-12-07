"""Panning engine P04: one test per requirement R01-R35 (panning_engine.py). Each test fails when its feature is broken
(rebuilt 2026-12-04 after a null-control review: 33 of 34 single-feature mutations had passed the first suite)."""
import hashlib
import importlib.util
import itertools
import json
import math
import pathlib
import sqlite3
from fractions import Fraction as F

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("panning_engine", ROOT / "panning_engine.py")
PE = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(PE)
SEEDS = [57, 246, 1089, 14134725141]


def fresh(gens=3, **kw):
    p = PE.Panner(SEEDS, **kw)
    p.run(gens)
    return p


P = fresh()


def test_R01_three_surfaces_each_expanded():
    lanes = {(s, x) for s in P.train for x in "-0+"}
    for g in (2, 3):                                                         # capacity 16, 24 >= the 9 lanes: all get a turn
        assert {(d["seed"], d["surface"]) for ds in P.values.values() for d in ds if d["gen"] == g} == lanes
    q = PE.Panner([246])
    q.run(1)
    assert {(d["seed"], d["surface"]) for ds in q.values.values() for d in ds if d["gen"] == 1} == {(246, x) for x in "-0+"}
    assert PE.Panner([100], offset=1).frontier == {(100, "-"): [99], (100, "0"): [100], (100, "+"): [101]}


def test_R02_reciprocal_population_growth():
    exp = [g["expanded"] for g in P.growth]
    assert exp[:3] == [8, 16, 24]
    assert all(g["rate"] == g["target"] for g in P.growth[1:3])
    assert all(PE.capacity(g) * (1 + F(1, g)) == PE.capacity(g + 1) for g in range(1, 300))
    q = PE.Panner(SEEDS, budget=1000)                                        # the budget cuts generation 3 to 8
    q.run(3)
    assert [g["expanded"] for g in q.growth] == [8, 16, 8] and [g["target"] for g in q.growth] == [None, F(1), F(1, 2)]
    assert q.growth[2]["rate"] == F(-1, 2) != q.growth[2]["target"]          # the rate is measured, not the plan


def test_R03_exact_fractions():
    assert all(isinstance(g["rate"], F) and isinstance(g["target"], F) for g in P.growth[1:])
    assert PE.window(7) == (F(6, 7), F(1), F(8, 7))


def test_R04_immutable_hash_chained_ledger():
    L = PE.Ledger()
    for i in range(3):
        L.append({"i": i})
    assert L.verify()
    L2 = PE.Ledger()
    L2._records, L2._hashes = L._records[::-1], [L._hashes[0]] + L._hashes[1:][::-1]
    assert not L2.verify()                                                   # records are chained in order
    L._records.append('{"forged": 1}')
    assert not L.verify()                                                    # an extra record is caught
    L._records.pop()                                                         # remove the forgery
    tip, n = L.tip, len(L)
    L._records.pop()
    L._hashes.pop()
    assert L.verify() and len(L) == 2                                        # a cut chain verifies on its own ...
    with pytest.raises(ValueError):
        PE.Ledger.restore(L._records, L._hashes[1:], tip, n)                 # ... and is refused against its stored tip


def test_R05_surfaces_recurse_independently():
    q = PE.Panner([246], budget=10 ** 6)
    q.run(2)
    lanes = {k: set(v) for k, v in q.lanes.items()}
    assert lanes[(246, "-")] != lanes[(246, "+")]
    assert all(v in P.lanes[k] for k, vs in P.frontier.items() for v in vs)   # every lane recurses from its own members
    for (s, side), seen in q.lanes.items():                                  # every member grew inside its own lane
        start = {s, s - 1, s + 1}
        for v in seen - start:
            assert any((op, v) in set(q.children.get(n, [])) for n in seen for op in q.operators), (s, side, v)


def test_R06_three_pair_comparison_recorded():
    assert P.compare(1000)["agree"] == {"-0": [], "0+": [], "-+": ["flip-gap"]}
    assert P.compare(3)["agree"] == {"-0": ["flip-gap"], "0+": ["flip-gap"], "-+": ["factor", "flip-gap"]}
    q = PE.Panner([246])
    q.offset = 2                                                             # surfaces 1, 3, 5
    assert q.compare(3)["agree"] == {"-0": ["flip-gap"], "0+": ["flip-gap"], "-+": ["flip-gap"]}
    assert {c["gen"] for c in P.comparisons} == {g["gen"] for g in P.growth}
    assert all(set(c["agree"]) <= {"-0", "0+", "-+"} for c in P.comparisons)


def test_R07_replanting_expands_generation_one_discoveries():
    gen1 = {v for v, d in P.first.items() if d["gen"] == 1}
    parents2 = {d["parent"] for ds in P.values.values() for d in ds if d["gen"] == 2}
    assert parents2 & gen1


def test_R08_provenance_differs_between_derivations():
    assert len({(d["parent"], d["op"]) for d in P.values[9]}) > 1
    assert len(P.values) < len(P.ledger.records("derivation"))
    q = PE.Panner(SEEDS)                                                     # every derivation is kept, also after accept_run
    q.run(2)
    q.accept_run(300)
    assert sum(len(d) for d in q.values.values()) == len(q.ledger.records("derivation"))


def test_R09_paths_and_discoveries_separate():
    recs = P.ledger.records("derivation")
    assert sum(r["new"] for r in recs) == len(P.values) and any(not r["new"] for r in recs)


def test_R10_growth_rates_recomputed_each_generation():
    for a, b in zip(P.growth, P.growth[1:]):
        assert b["rate"] == F(b["expanded"] - a["expanded"], a["expanded"])
    assert len(P.ledger.records("growth")) == len(P.growth)
    q = PE.Panner(SEEDS, budget=1000)
    q.run(3)
    assert q.growth[-1]["expanded"] < q.growth[-1]["capacity"]
    assert all(b["rate"] == F(b["expanded"] - a["expanded"], a["expanded"]) for a, b in zip(q.growth, q.growth[1:]))


def test_R11_independent_verification_catches_a_broken_twin():
    q = PE.Panner([246], generate=False)
    q.operators["flip"] = (lambda n: [PE.flip(n)], lambda n: [0])
    q.step(1)
    assert any(f["kind"] == "verification" and f["op"] == "flip" for f in q.failures)
    assert all(PE.mod_by_digits(n, m) == n % m for n in (0, 7, 999, 14134725141) for m in PE.DOMAINS)
    assert not [f for f in P.failures if f["kind"] == "verification"]        # the shipped primaries and twins agree


def test_R11_shipped_twins_are_independent_of_their_primaries(monkeypatch):
    monkeypatch.setattr(PE, "flip", lambda n: 0)                             # break the primaries only
    monkeypatch.setattr(PE, "digits", lambda n: 0)
    q = PE.Panner([246], holdout=0)
    q.step(1)
    ops = {f["op"] for f in q.failures if f["kind"] == "verification"}
    assert {"flip", "digits", "flip.digits", "flip-gap", "flip-sum"} <= ops  # base twins and composed twins both catch it
    assert {r["op"] for r in q.ledger.records("verification")} == ops        # and every failure is in the ledger


def test_R12_complete_modular_periods():
    assert [PE.period(1, 2, m) for m in (37, 73, 9)] == [36, 9, 6] and PE.period(1, 26, 37) == 3
    assert PE.period(3, 3, 9) is None


def test_R13_cross_domain_transfer_runs():
    assert {m: P.transfers[2][m]["order"] for m in PE.DOMAINS} == {9: 6, 37: 36, 73: 9, 333: 36}
    assert set(P.transfers) == {2, 3, 10, 26} and P.transfers[26][37]["order"] == 3 and P.transfers[10][37]["order"] == 3


def test_R14_save_load_continues_like_an_uninterrupted_run(tmp_path):
    a = PE.Panner(SEEDS, budget=2500)
    a.run(2)
    f = tmp_path / "s.json"
    tip = a.save(f)
    assert tip == a.ledger.tip
    b = PE.Panner.load(f, anchor=tip)
    assert {v: len(d) for v, d in b.values.items()} == {v: len(d) for v, d in a.values.items()}
    assert {k: (v["status"], v["counterexample"], v["tested"], v["per_gen"]) for k, v in b.identities.items()} == \
           {k: (v["status"], v["counterexample"], v["tested"], v["per_gen"]) for k, v in a.identities.items()}
    for field in ("lanes", "frontier", "spent", "offset", "counterexamples", "novel", "known", "comparisons", "heldout_result"):
        assert getattr(b, field) == getattr(a, field), field
    assert b.known and b.novel and b.comparisons and b.counterexamples
    a.run(1)
    b.run(1)
    assert set(a.values) == set(b.values) and a.ledger.tip == b.ledger.tip and a.spent == b.spent   # budget 2500 binds here


def test_R14_generate_false_and_operator_set_survive_a_reload(tmp_path):
    a = PE.Panner(SEEDS, generate=False)
    a.run(2)
    f = tmp_path / "g.json"
    a.save(f)
    b = PE.Panner.load(f)
    assert b.generate is False and sorted(b.operators) == sorted(PE.BASE)
    a.run(1)
    b.run(1)
    assert a.ledger.tip == b.ledger.tip
    st = json.loads(f.read_text())
    st["operators"] = st["operators"][:-1]                                   # a different operator set is refused
    f.write_text(json.dumps(st))
    with pytest.raises(ValueError):
        PE.Panner.load(f)


def test_R15_every_event_kind_in_the_ledger():
    assert {"derivation", "growth", "identity"} <= {r["kind"] for r in P.ledger.records()}


def test_R16_unsuccessful_tests_kept():
    fails = [f for f in P.failures if f["kind"] == "identity"]
    assert fails and len(P.ledger.records("identity")) == len(fails)
    assert len(P.counterexamples) == len({nm for nm, _ in P.counterexamples})   # a FAILED identity is not retested


def test_R17_invariants_exact():
    assert set(P.invariants()) == {"flip-gap = 0 mod 3", "flip-gap = 0 mod 9"}
    q = PE.Panner([246])
    q.values = {37: [], 74: []}
    assert set(q.invariants()) == {"flip-gap = 0 mod 3", "flip-gap = 0 mod 9", "flip-sum = 0 mod 11", "blocks = 0 mod 37"}


def test_R18_labels_from_the_handoff():
    st = {k: v["status"] for k, v in P.identities.items()}
    assert set(st.values()) <= {"EXECUTED", "FAILED", "OPEN"}
    assert st["flip-gap n = 0 mod 9"] == "EXECUTED" and P.identities["flip-gap n = 0 mod 9"]["reference"] == "10 = 1 mod 9"
    q = PE.Panner([246])
    assert {v["status"] for v in q.identities.values()} == {"OPEN"}
    before = {k: v["status"] for k, v in q.identities.items()}
    q.test_identities([], 1)
    assert {k: v["status"] for k, v in q.identities.items()} == before                     # nothing tested: unchanged


def test_R19_multidomain():
    ops = {d["op"] for ds in P.values.values() for d in ds}
    assert {"mod9", "mod37", "mod73", "mod333"} <= ops
    assert [PE.BASE[f"mod{m}"][0](1000) for m in PE.DOMAINS] == [[1000 % m] for m in PE.DOMAINS]
    assert PE.BASE["mod9"][0](1000) == [1] and PE.BASE["mod37"][0](1000) == [1] and PE.BASE["mod73"][0](1000) == [51]


def test_R20_observation_separate_from_population():
    w4, w5 = PE.window(4), PE.window(5)
    assert w5[2] - w5[0] < w4[2] - w4[0] and PE.capacity(5) > PE.capacity(4)
    for a, g in zip(P.growth, P.growth[1:]):                                 # the run records the window it observed
        assert g["window"] == [str(x) for x in PE.window(g["gen"] - 1)]
        assert F(g["window"][2]) == F(g["expanded"], a["expanded"])         # upper surface 1 + 1/n is the population growth


def test_R21_generated_operators_are_used():
    assert any("." in d["op"] for ds in P.values.values() for d in ds)
    assert P.operators["mod37.digits"][0](99) == [18] and P.operators["flip.digits"][0](19) == [1]


def test_R22_learned_resolution_applied():
    assert P.learn_resolution([9])[0] == 1
    k, score = PE.Panner([100]).learn_resolution([100])
    assert k == 2 and score == {1: 10, 2: 11, 3: 11}
    q = PE.Panner([100])                                                     # learned 2, planted 2, then used by compare()
    assert q.offset == 2 and q.frontier == {(100, "-"): [98], (100, "0"): [100], (100, "+"): [102]}
    q.run(1)
    assert q.offset == 2 and {d["op"] for d in q.values[98]} >= {"surface-2"} and {d["op"] for d in q.values[102]} >= {"surface+2"}
    assert PE.Panner([100], offset=3).offset == 3                            # an explicit offset is respected


def test_R23_connected_seeds():
    c = P.connections()
    assert c and set().union(*P.origin.values()) <= set(SEEDS)
    assert all(len(s) > 1 and set(s) <= set(P.train) for s in c.values())


def test_R24_heldout_catches_what_training_did_not():
    q = PE.Panner(SEEDS)
    q._add_identity("n < 10^10", lambda n: n < 10 ** 10, "test")
    q._add_identity("n != flip(held)", lambda n: n != PE.flip(14134725141), "test")    # fails only on a held calculation
    q.run(2)
    assert q.held == [14134725141]
    assert any(f["kind"] == "heldout" and f["name"] == "n < 10^10" for f in q.failures)
    assert any(f["kind"] == "heldout" and f["name"] == "n != flip(held)" for f in q.failures)


def test_R24_held_values_never_reach_training():
    held = set(P.held_values())
    assert P.held[0] in held and PE.flip(P.held[0]) in held and PE.digits(P.held[0]) in held
    assert all(not (r["tested"] & held) for r in P.identities.values())
    q = PE.Panner([246, 3000])                                               # 3 = root(246) is reached in training AND is held
    assert q.held == [3000] and 3 in q.held_values()
    q._add_identity("n != 3", lambda n: n != 3, "test")
    q.run(2)
    assert 3 in q.values and 3 not in q.identities["n != 3"]["tested"]
    kinds = {f["kind"] for f in q.failures if f.get("name") == "n != 3"}
    assert kinds == {"heldout"}                                              # caught by held-out testing, not by training


def test_R25_minimal_path_is_shortest():
    path = P.minimal_path(11)
    assert path[0] in P.train and path[-1] == 11 and len(path) == 2


def test_R26_information_preserving_transfer():
    t = P.transfers[3]
    assert t[37]["permutation"] and not t[9]["permutation"] and not t[333]["permutation"] and t[73]["order"] == 12


def test_R27_structures():
    fx = P.structures()["fixed"]
    assert fx["root"] == list(range(1, 10)) and fx["digits"] == list(range(1, 10)) and fx["flip"][:9] == list(range(1, 10))
    cyc = P.structures()["flip 2-cycles"]
    assert cyc and all(n != PE.flip(n) and n % 10 for pair in cyc for n in pair)


def test_R28_identities_generated_from_operators():
    gen = [k for k, v in P.identities.items() if v["origin"] == "generated"]
    assert len(gen) == 4 * math.comb(len(P.operators) - 1, 2) == 1740
    assert {k.rsplit("(mod ", 1)[1] for k in gen} == {"3)", "9)", "11)", "37)"}
    assert any("." in k for k in gen) and any(P.identities[k]["status"] == "EXECUTED" for k in gen)


def test_R29_identities_retested_each_generation():
    q = PE.Panner(SEEDS)
    counts = []
    for g in (1, 2, 3):
        q.step(g)
        counts.append(len(q.identities["flip-gap n = 0 mod 9"]["tested"]))
    assert counts[0] < counts[1] < counts[2] and q.identities["flip-gap n = 0 mod 9"]["per_gen"] == [1, 2, 3]


def test_R30_novelty_tracked_and_persisted():
    assert "flip-sum n = 0 mod 11" not in P.novel and "flip-gap n = 0 mod 9" in P.novel
    q = PE.Panner(SEEDS, known=P.known)
    q.run(1)
    assert "flip-gap n = 0 mod 9" not in q.novel
    assert P.known and P.known == set(P.novel)


def test_R31_counterexamples_learned():
    assert any(nm == "n = flip(flip n)" for nm, _ in P.counterexamples)
    assert all(not P.identities[nm]["test"](n) for nm, n in P.counterexamples)
    assert P.identities["n = flip(flip n) (n not ending in 0)"]["status"] == "EXECUTED"
    refined = {k: v for k, v in P.identities.items() if v["origin"] == "refined"}
    assert len(refined) > 5                                                  # derived from counterexamples, not one hand rule
    for name, rec in refined.items():
        base, shape = name[:name.rindex(" (")], name[name.rindex(" (") + 2:-1]
        assert P.identities[base]["status"] == "FAILED" and len(P.identities[base]["tested"]) >= PE.ALMOST_TRUE
        assert not PE.SHAPES[shape](P.identities[base]["counterexample"])    # the shape excludes the counterexample
        assert rec["domain"] is PE.SHAPES[shape]


def test_R32_knowledge_graph_matches_ledger():
    assert len(P.graph["nodes"]) == len(P.values)
    assert all(P.graph["nodes"][str(v)] == {"first_gen": P.first[v]["gen"], "op": P.first[v]["op"]} for v in P.values)
    assert sorted(map(tuple, P.graph["edges"])) == sorted(
        (str(r["parent"]), str(r["value"]), r["op"]) for r in P.ledger.records("derivation") if r["parent"] is not None)


def test_R33_evidence_orders_expansion():
    top = P.select(3)
    assert len(P.values[top[0]]) == max(len(d) for d in P.values.values())
    q = PE.Panner([500], generate=False, holdout=0, base=1)                  # capacity 1: only the best-evidenced value runs
    for _ in range(3):
        q._record(7, 500, "test", 500, "0", 0)
    q._record(3, 500, "test", 500, "0", 0)
    q.frontier = {(500, "0"): [3, 7]}
    q.step(1)
    assert 7 in q.children and 3 not in q.children


def test_R34_no_value_expanded_twice():
    vals = [c["value"] for c in P.comparisons]                               # one comparison per expansion
    assert len(vals) == len(set(vals)) == sum(g["expanded"] for g in P.growth) == len(P.children)
    assert P.spent == len(P.children) * len(P.operators)
    q = PE.Panner([50, 60], holdout=0, generate=False)                       # two lanes meet at 7
    q.frontier = {(50, "0"): [7], (60, "0"): [7]}
    q.step(1)
    kids = {v for _, v in q.children[7]}
    assert q.spent == len(PE.BASE)                                           # expanded once, for both lanes
    assert kids <= q.lanes[(50, "0")] and kids <= q.lanes[(60, "0")]
    assert set(q.frontier[(60, "0")]) == kids - {60} and set(q.frontier[(50, "0")]) == kids - {50}
    assert all(q.origin[v] >= {50, 60} for v in kids)                        # both seeds are credited (R23)
    assert {v for v in kids} <= set(q.connections())


def test_R35_budget_and_productive_stop():
    q = PE.Panner(SEEDS, budget=100)
    q.run(10)
    assert q.spent <= 100
    assert q.ledger.records("stop")[-1]["reason"] == "budget" and len(q.growth) == 1
    r = PE.Panner([20, 30, 40], budget=10 ** 9, generate=False, holdout=0)
    r.operators = {"mod9": PE.BASE["mod9"]}
    r.run(10)
    assert len(r.growth) < 10 and r.growth[-1]["added"] == 0 and r.ledger.records("stop")[-1]["reason"] == "no new values"
    a = PE.Panner([246], holdout=0, budget=50)
    r = a.accept_run(101)
    assert a.spent <= 50 and r["population"] < 101


def test_P04_egor_controller_one_acceptance_one_step():
    for s in (246, 10):
        q = PE.Panner([s], holdout=0)
        a = q.accept_run(101)
        assert a["population"] == 101 and len(a["steps"]) == 100 and a["comparisons"] > 0
        assert all(st["next"] == st["N"] + 1 and st["rate"] == F(1, st["N"]) for st in a["steps"])
        assert [r["N"] for r in q.ledger.records("accept")] == list(range(1, 101))
        assert len({st["value"] for st in a["steps"]}) == 100
        assert a["connections"] > 0
        assert len([r for r in q.ledger.records("derivation") if r["gen"] == -1]) == a["connections"] + 100   # repeats kept
        assert set().union(*q.origin.values()) == {s}                         # credited to the original seed
    assert all(PE.Panner([246], holdout=0).accept_run(t)["population"] == t for t in (2, 5, 10, 50))   # stops at the target


def test_P04_accept_run_reuses_what_step_expanded():
    q = PE.Panner(SEEDS)
    q.run(2)
    done = set(q.children)
    spent = q.spent
    q.accept_run(300)
    recs = [r for r in q.ledger.records("derivation") if r["gen"] == -1]
    assert done and all(r["parent"] not in done for r in recs)               # no re-expansion, no duplicate derivation
    assert q.spent - spent == len(PE.BASE) * len({r["parent"] for r in recs})


def _rechain(con):
    h = "0" * 64
    for i, body in con.execute("SELECT i, body FROM ledger ORDER BY i").fetchall():
        h = hashlib.sha256((h + body).encode()).hexdigest()
        con.execute("UPDATE ledger SET hash = ? WHERE i = ?", (h, i))
    return h


def _forge(db, mutate=None):
    """A forger who edits the stored fields, rewrites the last checkpoint and re-chains every hash and the stored tip."""
    con = sqlite3.connect(db)
    st = json.loads(con.execute("SELECT v FROM meta WHERE k = 'state'").fetchone()[0])
    if mutate:
        mutate(st)
    last = con.execute("SELECT i, body FROM ledger ORDER BY i DESC LIMIT 1").fetchone()
    body = json.loads(last[1])
    body["state_sha"] = PE._digest(st)
    con.execute("UPDATE ledger SET body = ? WHERE i = ?", (json.dumps(body, sort_keys=True), last[0]))
    st["ledger"]["tip"] = _rechain(con)
    con.execute("UPDATE meta SET v = ? WHERE k = 'state'", (json.dumps(st),))
    con.commit()
    con.close()


def _small():
    q = PE.Panner([246, 57])
    q.run(2)
    return q


def test_P04_sqlite_restart_and_tampering(tmp_path):
    db = tmp_path / "egor.db"
    q0 = _small()
    tip = q0.save_sqlite(db)
    q = PE.Panner.load_sqlite(db, anchor=tip)
    assert {v: len(d) for v, d in q.values.items()} == {v: len(d) for v, d in q0.values.items()}
    assert q.ledger.tip == q0.ledger.tip == tip
    rewrite = ("UPDATE ledger SET body = replace(body, '57', '58') WHERE i = 0",            # a record edited (record 0 is seed 57)
               "DELETE FROM ledger WHERE i = (SELECT MAX(i) FROM ledger)",                  # the last row deleted
               "UPDATE ledger SET hash = '" + "f" * 64 + "' WHERE i = 5",                    # one middle hash edited
               "UPDATE meta SET v = replace(v, '\"FAILED\"', '\"EXECUTED\"')",               # a stored status edited
               "UPDATE meta SET v = replace(v, '\"spent\": ', '\"spent\": 1')",              # a counter edited
               "UPDATE meta SET v = replace(v, '\"budget\": 20000', '\"budget\": 1')")       # the budget edited
    for sql in rewrite:
        q0.save_sqlite(db)
        con = sqlite3.connect(db)
        con.execute(sql)
        con.commit()
        con.close()
        with pytest.raises(ValueError):
            PE.Panner.load_sqlite(db)
    q0.save_sqlite(db)                                                       # a re-chained record with the meta row untouched
    con = sqlite3.connect(db)
    con.execute("UPDATE ledger SET body = replace(body, '57', '58') WHERE i = 0")
    _rechain(con)
    con.commit()
    con.close()
    with pytest.raises(ValueError):
        PE.Panner.load_sqlite(db)


def test_P04_sqlite_anchor_and_internal_checks(tmp_path):
    db = tmp_path / "anchor.db"
    q0 = _small()
    tip = q0.save_sqlite(db)
    _forge(db, lambda st: st.update(budget=st["budget"] + 1))                # re-chained, meta consistent: loads alone ...
    assert PE.Panner.load_sqlite(db).ledger.tip != tip and PE.Panner.load_sqlite(db).budget == q0.budget + 1
    with pytest.raises(ValueError):                                          # ... and is refused against the anchor
        PE.Panner.load_sqlite(db, anchor=tip)
    for mutate in (
        lambda st: st["identities"][next(k for k, v in st["identities"].items() if v["status"] == "EXECUTED")].update(
            status="FAILED", counterexample=1),                              # FAILED with no ledger record
        lambda st: st["identities"].update({"bogus": {"status": "OPEN", "counterexample": None, "tested": [], "per_gen": []}}),
        lambda st: st["identities"][next(k for k, v in st["identities"].items() if v["status"] == "FAILED")].update(
            status="EXECUTED", counterexample=None),                         # a ledger counterexample stored as EXECUTED
    ):
        q0.save_sqlite(db)
        _forge(db, mutate)
        with pytest.raises(ValueError):
            PE.Panner.load_sqlite(db)


def test_requirements_listed():
    r = PE.requirements()
    assert list(r) == [f"R{i:02d}" for i in range(1, 36)]
    assert {n[5:8] for n in globals() if n.startswith("test_R")} >= set(r)


# ================================================================ null-control additions (third pass, 2026-12-05)
STATE_FIELDS = ["train", "held", "offset", "base", "budget", "spent", "gen", "generate", "operators", "frontier", "lanes",
                "identities", "counterexamples", "known", "novel", "heldout", "identity_order", "expanded"]
LIT_SHAPES = {"n not ending in 0": lambda n: n % 10 != 0, "n not divisible by 3": lambda n: n % 3 != 0,
              "n not divisible by 11": lambda n: n % 11 != 0, "n odd": lambda n: n % 2 == 1}


def _bare():
    q = PE.Panner([246], generate=False, holdout=0)
    q.identities.clear()
    return q


def test_NC_offset_is_learned_from_the_training_seeds_only_and_negatives_are_not_planted():
    q = PE.Panner([57, 77])                                                  # 57 trains, 77 is held
    assert q.train == [57] and q.held == [77]
    assert q.learn_resolution([57])[0] == 1 and q.learn_resolution([57, 77])[0] == 3   # the held seed would change the answer
    assert q.offset == 1 and q.frontier == {(57, "-"): [56], (57, "0"): [57], (57, "+"): [58]}
    s = PE.Panner([1])                                                       # n - k >= 0 guard when learning
    assert s.offset == 1 and s.frontier == {(1, "-"): [0], (1, "0"): [1], (1, "+"): [2]}
    r = PE.Panner([1], offset=2)                                             # 1 - 2 < 0: that surface is not planted
    assert r.frontier == {(1, "0"): [1], (1, "+"): [3]} and sorted(r.values) == [1, 3] and r.lanes[(1, "-")] == set()


def test_NC_held_values_cover_every_held_seed_and_follow_the_held_list():
    q = PE.Panner([57, 246, 1089, 5000, 7000, 9000, 11000, 13000])
    assert q.held == [11000, 13000]
    hv = set(q.held_values())
    for s in q.held:                                                         # not only the first held seed
        assert {s, PE.flip(s), PE.digits(s), PE.root(s), PE.blocks(s)} <= hv
    assert 31 in hv and PE.flip(13000) == 31
    q.held = [57]                                                            # the cache follows the list it was built from
    assert 57 in q.held_values() and 11000 not in q.held_values() and 31 not in q.held_values()
    assert all(P.origin[v] <= set(P.train) for v in P.values)                # why the origin filter in step() is vacuous


def test_NC_reuse_records_each_lanes_own_derivation():
    q = PE.Panner([50, 60], holdout=0, generate=False)                       # lane (50,-) expands 7, lane (60,+) reuses it
    q.frontier = {(50, "-"): [7], (60, "+"): [7]}
    q.step(1)
    assert q.children[7] and q.spent == len(PE.BASE)
    for op, v in q.children[7]:
        ds = [d for d in q.values[v] if d["parent"] == 7 and d["op"] == op]
        assert sorted((d["seed"], d["surface"], d["gen"]) for d in ds) == [(50, "-", 1), (60, "+", 1)], (op, v)


@pytest.mark.parametrize("fmt", ["json", "sqlite"])
@pytest.mark.parametrize("key", STATE_FIELDS)
def test_NC_every_saved_field_is_sealed_by_the_digest(tmp_path, key, fmt):
    q = _small()
    assert set(q.state()) - {"ledger"} == set(STATE_FIELDS)                  # a new saved field must be added to the list
    f = tmp_path / ("s.json" if fmt == "json" else "s.db")

    def edit(st):
        v = st[key]
        if key == "identities":
            name = next(iter(v))
            v[name]["tested"] = v[name]["tested"] + [123456789]              # a field no cross-check reads
        elif isinstance(v, bool):
            st[key] = not v
        elif isinstance(v, int):
            st[key] = v + 1
        elif isinstance(v, list):
            st[key] = v + [v[-1]]
        else:
            v["zz-extra"] = True
    if fmt == "json":
        q.save(f)
        st = json.loads(f.read_text())
        assert st[key]
        edit(st)
        f.write_text(json.dumps(st))
        with pytest.raises(ValueError):
            PE.Panner.load(f)
    else:
        q.save_sqlite(f)
        con = sqlite3.connect(f)
        st = json.loads(con.execute("SELECT v FROM meta WHERE k = 'state'").fetchone()[0])
        assert st[key]
        edit(st)
        con.execute("UPDATE meta SET v = ? WHERE k = 'state'", (json.dumps(st),))
        con.commit()
        con.close()
        with pytest.raises(ValueError):
            PE.Panner.load_sqlite(f)


def test_NC_the_last_checkpoint_is_the_one_that_counts(tmp_path):
    a = PE.Panner(SEEDS, budget=2500)
    a.run(1)
    f1 = tmp_path / "1.json"
    a.save(f1)
    a.accept_run(60)                                                         # changes spent only among the non-ledger fields
    f2 = tmp_path / "2.json"
    tip = a.save(f2)
    b = PE.Panner.load(f2, anchor=tip)                                       # the first checkpoint's digest is stale here
    assert b.spent == a.spent and b.ledger.tip == tip
    st1, st2 = json.loads(f1.read_text()), json.loads(f2.read_text())
    assert st1["spent"] < st2["spent"] and st1["identities"] == st2["identities"]   # no cross-check can catch the roll-back
    st1["ledger"] = st2["ledger"]                                            # old fields under the new ledger
    (tmp_path / "3.json").write_text(json.dumps(st1))
    with pytest.raises(ValueError):
        PE.Panner.load(tmp_path / "3.json")


def test_NC_digest_is_canonical_json(tmp_path):
    q = _small()
    f = tmp_path / "c.json"
    q.save(f)
    f.write_text(json.dumps(json.loads(f.read_text()), sort_keys=True, indent=2))   # same fields, other key order and layout
    b = PE.Panner.load(f)
    assert {v: len(d) for v, d in b.values.items()} == {v: len(d) for v, d in q.values.items()}


def test_NC_anchor_is_enforced_by_both_loaders(tmp_path):
    q = _small()
    f, db = tmp_path / "a.json", tmp_path / "a.db"
    tip = q.save(f)
    q.save_sqlite(db)
    tip_db = q.ledger.tip
    assert PE.Panner.load(f, anchor=tip).ledger.tip == tip and PE.Panner.load_sqlite(db, anchor=tip_db).ledger.tip == tip_db
    for bad in ("0" * 64, "", tip_db):                                       # wrong, empty and a stale (older) tip are all refused
        with pytest.raises(ValueError):
            PE.Panner.load(f, anchor=bad)
    for bad in ("0" * 64, "", tip):
        with pytest.raises(ValueError):
            PE.Panner.load_sqlite(db, anchor=bad)


def test_NC_operator_set_is_checked_independently_of_the_digest(tmp_path):
    db = tmp_path / "o.db"
    q = _small()
    q.save_sqlite(db)
    _forge(db, lambda st: st.update(operators=sorted(st["operators"])[::-1]))   # same length, other order; digest and chain re-sealed
    with pytest.raises(ValueError):
        PE.Panner.load_sqlite(db)
    q.save_sqlite(db)
    _forge(db, lambda st: st.update(generate=False))                         # built without generated operators: the set differs
    with pytest.raises(ValueError):
        PE.Panner.load_sqlite(db)


def test_NC_non_default_offset_base_and_split_survive_a_reload(tmp_path):
    a = PE.Panner([100], base=3)                                             # learned offset 2, capacity 3 * gen
    assert a.offset == 2
    a.run(2)
    f = tmp_path / "o.json"
    tip = a.save(f)
    b = PE.Panner.load(f, anchor=tip)
    assert (b.offset, b.base) == (2, 3) and b.comparisons == a.comparisons and b.comparisons
    assert b.compare(100) == a.compare(100) and a.compare(100) != PE.Panner([100], offset=1).compare(100)
    a.run(1)
    b.run(1)
    assert a.ledger.tip == b.ledger.tip and [g["capacity"] for g in b.growth] == [3, 6, 9]
    h = PE.Panner(SEEDS, holdout=0)                                          # the split is restored, not recomputed
    h.run(1)
    assert h.held == [] and h.train == sorted(SEEDS)
    h.save(tmp_path / "h.json")
    c = PE.Panner.load(tmp_path / "h.json")
    assert c.train == h.train and c.held == []


def test_NC_growth_records_come_back_as_exact_fractions(tmp_path):
    a = PE.Panner(SEEDS, budget=2500)
    a.run(2)
    f = tmp_path / "g.json"
    a.save(f)
    b = PE.Panner.load(f)
    assert b.growth == a.growth and b.growth[0]["rate"] is None
    assert all(isinstance(g["rate"], F) and isinstance(g["target"], F) for g in b.growth[1:])


def test_NC_refinement_needs_six_tested_values_and_uses_the_shapes_literally():
    q = _bare()
    q._add_identity("A", lambda n: n != 10, "test")                          # fails on its 5th value: 4 passed + the failure
    q._add_identity("B", lambda n: n != 20, "test")                          # fails on its 6th value
    q._add_identity("C", lambda n: n != 66, "test")                          # fails on its 7th value
    q.test_identities([1, 2, 3, 4, 10, 20, 66], 1)
    assert [len(q.identities[k]["tested"]) for k in "ABC"] == [5, 6, 7]
    assert all(q.identities[k]["status"] == "FAILED" for k in "ABC")
    refined = {k for k, v in q.identities.items() if v["origin"] == "refined"}
    assert refined == {"B (n not ending in 0)", "B (n odd)", "C (n not divisible by 3)", "C (n not divisible by 11)", "C (n odd)"}
    assert all(q.identities[k]["status"] == "OPEN" and q.identities[k]["tested"] == set() for k in refined)   # from scratch
    more = [1, 3, 21, 22, 23, 24, 25, 30, 33, 40, 44, 55]                    # 1 and 3 were tested by the base: tried again
    q.test_identities(more, 2)
    for name in refined:
        shape = name.split(" (", 1)[1][:-1]
        assert q.identities[name]["tested"] == {n for n in more if LIT_SHAPES[shape](n)}, name
        assert q.identities[name]["status"] == "EXECUTED"


def test_NC_refined_identities_keep_the_base_test_and_are_not_refined_again():
    q = _bare()
    q._add_identity("D", lambda n: n not in (20, 66), "test")
    q.test_identities([1, 2, 3, 4, 10, 20], 1)                               # D fails on 20 after 6 values -> two shapes
    assert set(q.identities) == {"D", "D (n not ending in 0)", "D (n odd)"}
    q.test_identities([21, 22, 23, 24, 25, 66], 2)                           # 66 is inside "(n not ending in 0)", outside "(n odd)"
    r = q.identities["D (n not ending in 0)"]
    assert r["status"] == "FAILED" and r["counterexample"] == 66 and len(r["tested"]) == 6     # the base test still applies
    assert q.identities["D (n odd)"]["status"] == "EXECUTED" and q.identities["D (n odd)"]["tested"] == {21, 23, 25}
    assert set(q.identities) == {"D", "D (n not ending in 0)", "D (n odd)"}  # a refined identity is not refined again
    assert q.counterexamples == [("D", 20), ("D (n not ending in 0)", 66)]


def test_NC_accept_run_ledger_matches_steps_in_fifo_order_and_charges_the_budget_exactly():
    q = PE.Panner(SEEDS, holdout=0)
    a = q.accept_run(60)
    recs = q.ledger.records("accept")
    der = {(r["parent"], r["value"]) for r in q.ledger.records("derivation") if r["gen"] == -1}
    assert [r["value"] for r in recs] == [s["value"] for s in a["steps"]] and len(recs) == 56
    assert all((r["parent"], r["value"]) in der for r in recs) and not {r["value"] for r in recs} & set(q.train)
    order = sorted(q.train) + [r["value"] for r in recs]                     # FIFO: a parent never comes before an earlier one
    pos = {v: i for i, v in enumerate(order)}
    pp = [pos[r["parent"]] for r in recs]
    assert pp == sorted(pp) and recs[0]["parent"] == min(q.train)
    c = PE.Panner([246], holdout=0)
    r = c.accept_run(101)
    assert r["comparisons"] == sum(len(c.compare(s["value"])["agree"]) for s in r["steps"]) == 298   # value 0 has one pair, not 3
    b = PE.Panner([246], holdout=0, budget=50)
    assert b.accept_run(101)["population"] < 101 and b.spent == (50 // len(PE.BASE)) * len(PE.BASE)   # cost = len(BASE) per expansion


# ---------------------------------------------------------------- defects found by the third pass (each was a reproducer first)
def test_N3_novel_and_known_drop_an_identity_a_later_run_falsifies():
    p = PE.Panner([246], budget=10 ** 6)
    p.run(1)
    assert "n = flip(flip n)" in p.novel and p.identities["n = flip(flip n)"]["status"] == "EXECUTED"
    p.run(1)
    assert p.identities["n = flip(flip n)"]["status"] == "FAILED"
    assert p.novel and all(p.identities[n]["status"] == "EXECUTED" for n in p.novel)
    assert all(p.identities[n]["status"] == "EXECUTED" for n in p.known if n in p.identities)
    assert len(p.novel) == len(set(p.novel)) == len({k for k, v in p.identities.items() if v["status"] == "EXECUTED"})


def test_N3_every_operation_is_applied_once_across_step_and_accept_run():
    assert P.spent == len(P.cache)                                           # spent counts applications; the cache holds each once
    q = PE.Panner([246], holdout=0)
    q.accept_run(30)
    spent, derivs, accepts = q.spent, len(q.ledger.records("derivation")), len(q.ledger.records("accept"))
    again = q.accept_run(30)
    assert q.spent == spent and len(q.ledger.records("derivation")) == derivs and len(q.ledger.records("accept")) == accepts
    assert again["population"] == 30 and [s["N"] for s in again["steps"]] == list(range(1, 30))
    fresh = PE.Panner([246], holdout=0)
    assert fresh.accept_run(60)["connections"] == q.accept_run(60)["connections"]      # extending a run == running it once
    assert q.spent == fresh.spent and sorted(q.ledger._records) == sorted(fresh.ledger._records)   # same records; the order may differ
    calls = []
    r = PE.Panner([246], holdout=0, generate=False)
    orig = r._apply
    r._apply = lambda op, n: (calls.append((op, n)), orig(op, n))[1]
    r.accept_run(30)
    r.step(1)                                                                # step() after accept_run reuses its work
    r.accept_run(60)
    assert calls and len(calls) == len(set(calls)) == r.spent == len(r.cache)


def test_N3_the_cache_and_identity_order_survive_a_reload(tmp_path):
    a = PE.Panner([246], budget=10 ** 6)
    a.run(1)
    a.accept_run(40)
    f = tmp_path / "c.json"
    tip = a.save(f)
    b = PE.Panner.load(f, anchor=tip)
    assert b.cache == a.cache and list(b.identities) == list(a.identities) and b.spent == a.spent
    calls = []
    orig = b._apply
    b._apply = lambda op, n: (calls.append((op, n)), orig(op, n))[1]
    assert b.accept_run(40)["population"] == 40 and not calls                # nothing is applied again after the reload
    a.run(2)
    b._apply = orig
    b.run(2)
    assert a.ledger.tip == b.ledger.tip


def test_N3_accept_run_credits_a_seed_to_itself_even_when_it_is_another_seeds_surface():
    q = PE.Panner([100, 102], holdout=0, generate=False)                     # offset 2: 102 is the + surface of 100
    assert q.offset == 2 and q.first[102]["seed"] == 100
    q.accept_run(60)
    recs = [d for ds in q.values.values() for d in ds if d["gen"] == -1 and d["parent"] == 102]
    assert recs and {d["seed"] for d in recs} == {102}
    assert q.origin[PE.flip(102)] == {102}                                   # 201 is reached only from 102


def test_N3_load_refuses_records_appended_after_the_last_checkpoint(tmp_path):
    q = PE.Panner([246, 57])
    q.run(2)
    f = tmp_path / "s.json"
    q.save(f)
    st = json.loads(f.read_text())
    h = st["ledger"]["hashes"][-1]
    for rec in ({"kind": "derivation", "value": 999999, "parent": 246, "op": "forged", "seed": 246, "surface": "0", "gen": 2, "new": True},
                {"kind": "verification", "op": "flip", "input": 246, "a": [1], "b": [2]}):
        body = json.dumps(rec, sort_keys=True, default=str)
        h = hashlib.sha256((h + body).encode()).hexdigest()
        st["ledger"]["bodies"].append(body)
        st["ledger"]["hashes"].append(h)
    st["ledger"]["tip"], st["ledger"]["length"] = h, len(st["ledger"]["bodies"])       # stored fields untouched, chain extended
    f.write_text(json.dumps(st))
    with pytest.raises(ValueError):
        PE.Panner.load(f)


def test_N3_reordering_identities_in_the_file_does_not_change_the_resumed_run(tmp_path):
    a = PE.Panner([246], budget=10 ** 6)
    a.run(1)
    f = tmp_path / "s.json"
    a.save(f)
    st = json.loads(f.read_text())
    st["identities"] = dict(reversed(list(st["identities"].items())))                  # same content, other key order
    f.write_text(json.dumps(st))
    b = PE.Panner.load(f)
    a.run(3)
    b.run(3)
    assert a.ledger.tip == b.ledger.tip and a.counterexamples == b.counterexamples
    st = json.loads(f.read_text())
    st["identity_order"] = st["identity_order"][::-1]                                  # the order list itself is sealed
    f.write_text(json.dumps(st))
    with pytest.raises(ValueError):
        PE.Panner.load(f)


def test_N3_a_forged_counterexample_for_a_really_failed_identity_is_refused(tmp_path):
    db = tmp_path / "cx.db"
    q0 = _small()
    q0.save_sqlite(db)
    name = next(k for k, v in q0.identities.items() if v["status"] == "FAILED")
    cx = q0.identities[name]["counterexample"]
    assert (name, cx) in {(f["name"], f["counterexample"]) for f in q0.failures if f["kind"] == "identity"}
    _forge(db, lambda st: st["identities"][name].update(counterexample=cx + 1))        # same name, another counterexample
    with pytest.raises(ValueError):
        PE.Panner.load_sqlite(db)


def test_N3_the_factor_twin_is_not_the_primary_above_ten_to_the_twelve(monkeypatch):
    n = 2 * 3 * 1000003 * 999999000001                                       # > 10**12
    assert n > 10 ** 12 and PE.BASE["factor"][1](n) == PE.BASE["factor"][0](n) == [2, 3, 1000003, 999999000001]
    good_primary, twin = PE.BASE["factor"]
    monkeypatch.setitem(PE.BASE, "factor", (lambda m: [2, 3] if m > 10 ** 12 else good_primary(m), twin))   # a broken primary
    assert PE.BASE["factor"][1](n) != PE.BASE["factor"][0](n)
    monkeypatch.setattr(PE, "factorint", lambda m: {4: 1} if m > 10 ** 12 else {m: 1})    # a factorization that is not prime
    assert PE.factors_certified(n) == [-1]


# ---------------------------------------------------------------- fourth pass additions (2026-12-05)
# ================================================================ fourth pass (pan4/a): gaps found by the 20-mutant control
def test_N4_accept_run_never_overspends_when_an_expansion_was_interrupted():
    """Guard `any(uncached)`: a parent that is only PARTLY in the cache (an operator raised half way) still needs the
    full-expansion reserve; with `all(uncached)` the loop walks on and spends past the budget."""
    q = PE.Panner([246], holdout=0, generate=False)
    orig = q._apply
    calls = []

    def boom(op, n):
        if len(calls) == 3:
            raise RuntimeError("interrupted")
        calls.append((op, n))
        return orig(op, n)
    q._apply = boom
    with pytest.raises(RuntimeError):
        q.accept_run(101)
    assert q.spent == 3 and len(q.cache) == 3                                # 246 is expanded by 3 of len(BASE) operations
    q._apply = orig
    q.budget = q.spent + 1                                                   # one operation of budget left
    r = q.accept_run(101)
    assert q.spent <= q.budget and r["population"] == 1 and q.spent == 3     # refused at the guard, nothing applied
    q.budget = 20000
    assert q.accept_run(101)["population"] == 101                            # and the interrupted parent completes later
    assert q.spent == len(q.cache)


def test_N4_factors_certified_checks_primality_and_the_product_independently(monkeypatch):
    n = 2 * 3 * 1000003 * 999999000001
    monkeypatch.setattr(PE, "factorint", lambda m: {6: 1, 1000003: 1, 999999000001: 1})   # product is n, but 6 is not prime
    assert PE.factors_certified(n) == [-1]
    monkeypatch.setattr(PE, "factorint", lambda m: {2: 1, 3: 1, 1000003: 1})              # every base is prime, product is not n
    assert PE.factors_certified(n) == [-1]
    monkeypatch.setattr(PE, "factorint", lambda m: {2: 1, 3: 1, 1000003: 1, 999999000001: 1})
    assert PE.factors_certified(n) == [2, 3, 1000003, 999999000001]          # positive control: a right factorization passes


def test_N4_factors_certified_uses_the_exponents():
    n = 2 ** 41 * 3 ** 5 * 1000003                                           # > 10**12, repeated primes
    assert n > 10 ** 12 and PE.factors_certified(n) == PE.factors(n) == [2, 3, 1000003]
    assert PE.BASE["factor"][1](n) == PE.BASE["factor"][0](n)


def test_N4_factor_twin_is_certified_from_ten_to_the_twelve_and_trial_division_below(monkeypatch):
    twin = PE.BASE["factor"][1]
    monkeypatch.setattr(PE, "factorint", lambda m: {4: 1} if m >= 10 ** 12 else {m: 1})   # factorint lies from 10**12 up
    assert twin(10 ** 12) == [-1] and twin(5 * 10 ** 12) == [-1]             # certified from 10**12 inclusive (twin != primary)
    assert twin(10 ** 12 - 1) == PE.factors_trial(10 ** 12 - 1) == [3, 7, 11, 13, 37, 101, 9901]   # below: trial division


def test_N4_a_budget_that_is_an_exact_multiple_of_one_expansion_is_spent_in_full():
    """The guards refuse only an expansion that would EXCEED the budget (`>`): an expansion that lands exactly on it runs."""
    n_ops, n_base = len(PE.Panner([246], holdout=0).operators), len(PE.BASE)
    a = PE.Panner([246], holdout=0, budget=2 * n_ops)                        # three lanes are waiting; two expansions fit
    a.run(1)
    assert a.spent == 2 * n_ops and a.growth[0]["expanded"] == 2 and a.ledger.records("stop")[-1]["reason"] == "budget"
    b = PE.Panner([246], holdout=0, budget=4 * n_ops)                        # generation 1 expands 3 lanes, generation 2 the 4th
    b.run(5)
    assert b.spent == 4 * n_ops and [g["expanded"] for g in b.growth] == [3, 1]
    assert b.ledger.records("stop")[-1]["reason"] == "budget"
    c = PE.Panner([246], holdout=0, budget=2 * n_base)                       # accept_run: two parents fit exactly
    r = c.accept_run(101)
    assert c.spent == 2 * n_base == len(c.cache) and r["population"] > 1


def _rechain_json(st):
    """Recompute every hash of a JSON state and its stored tip and length (a forger who rewrites the chain, not the checkpoint)."""
    h, hashes = "0" * 64, []
    for body in st["ledger"]["bodies"]:
        h = hashlib.sha256((h + body).encode()).hexdigest()
        hashes.append(h)
    st["ledger"]["hashes"], st["ledger"]["tip"], st["ledger"]["length"] = hashes, h, len(hashes)


# ---- M02: the checkpoint's own `events` count is the only hash-sealed copy of the ledger length
def test_X_M02_a_record_removed_and_the_chain_rebuilt_is_refused_by_the_events_count(tmp_path):
    q = _small()
    f = tmp_path / "s.json"
    q.save(f)
    PE.Panner.load(f)                                                        # the honest file loads
    st = json.loads(f.read_text())
    bodies = st["ledger"]["bodies"]
    k = max(i for i, b in enumerate(bodies) if json.loads(b)["kind"] == "derivation")      # a late derivation, not the checkpoint
    del bodies[k]
    _rechain_json(st)                                                        # chain, stored tip and stored length all consistent
    f.write_text(json.dumps(st))
    with pytest.raises(ValueError, match="does not end with its checkpoint"):
        PE.Panner.load(f)


def test_X_M02_same_through_sqlite(tmp_path):
    db = tmp_path / "s.db"
    q = _small()
    q.save_sqlite(db)
    con = sqlite3.connect(db)
    i = con.execute("SELECT MAX(i) FROM ledger WHERE body LIKE '%\"kind\": \"derivation\"%'").fetchone()[0]
    con.execute("DELETE FROM ledger WHERE i = ?", (i,))
    st = json.loads(con.execute("SELECT v FROM meta WHERE k = 'state'").fetchone()[0])
    st["ledger"]["tip"] = _rechain(con)
    st["ledger"]["length"] -= 1
    con.execute("UPDATE meta SET v = ? WHERE k = 'state'", (json.dumps(st),))
    con.commit()
    con.close()
    with pytest.raises(ValueError, match="does not end with its checkpoint"):
        PE.Panner.load_sqlite(db)


# ---- M01: the kind check must refuse a forged last record that copies the checkpoint's keys (the existing test's forgeries
#      have no `events` key, so removing the kind check only turns the refusal into a KeyError)
def test_X_M01_a_forged_last_record_that_copies_the_checkpoint_keys_is_refused_by_the_kind_check(tmp_path):
    q = _small()
    f = tmp_path / "s.json"
    q.save(f)
    st = json.loads(f.read_text())
    cp = json.loads(st["ledger"]["bodies"][-1])
    assert cp["kind"] == "checkpoint"
    forged = dict(cp, kind="derivation", value=999999, parent=246, op="forged", seed=246, surface="0", gen=2, new=True,
                  events=cp["events"] + 1)                                  # events and state_sha both pass their own checks
    st["ledger"]["bodies"].append(json.dumps(forged, sort_keys=True))
    _rechain_json(st)
    f.write_text(json.dumps(st))
    with pytest.raises(ValueError, match="does not end with its checkpoint"):
        PE.Panner.load(f)


# ---- M04: a re-sealed reordering must still be refused by the order check (the digest cannot catch a forger who re-seals)
def test_X_M04_resealed_identity_order_is_refused_by_the_order_check(tmp_path):
    db = tmp_path / "o.db"
    q = _small()
    q.save_sqlite(db)
    _forge(db, lambda st: st.update(identity_order=st["identity_order"][::-1]))
    with pytest.raises(ValueError, match="identity set or order differs"):
        PE.Panner.load_sqlite(db)
    q.save_sqlite(db)
    _forge(db, lambda st: st.update(identity_order=st["identity_order"] + ["flip n = flip n (mod 3)"]))   # an identity that is not built
    with pytest.raises(ValueError, match="identity set or order differs"):
        PE.Panner.load_sqlite(db)


# ---- M07a: identity_order must be sealed by the digest even where the order check cannot see the change
def test_X_M07a_swapping_two_refined_identities_in_identity_order_is_refused(tmp_path):
    q = _small()
    f = tmp_path / "s.json"
    q.save(f)
    st = json.loads(f.read_text())
    order = st["identity_order"]
    ref = [i for i, k in enumerate(order) if q.identities[k]["origin"] == "refined"]
    assert len(ref) >= 2
    order[ref[0]], order[ref[1]] = order[ref[1]], order[ref[0]]             # still a buildable order: only the digest sees it
    f.write_text(json.dumps(st))
    with pytest.raises(ValueError, match="differ from the last checkpoint"):
        PE.Panner.load(f)
    q.save(f)                                                                # a refined identity added to the order alone is
    st = json.loads(f.read_text())                                           # buildable too, so only the digest can refuse it
    st["identity_order"] = st["identity_order"] + ["flip-sum n = 0 mod 11 (n odd)"]
    assert "flip-sum n = 0 mod 11 (n odd)" not in q.identities
    f.write_text(json.dumps(st))
    with pytest.raises(ValueError, match="differ from the last checkpoint"):
        PE.Panner.load(f)


# ---- M07b: a changed cached output must be refused for the right reason (digest), not by a crash on a malformed value
def test_X_M07b_a_changed_cached_output_is_refused_by_the_digest(tmp_path):
    q = _small()
    for fmt in ("json", "sqlite"):
        if fmt == "json":
            f = tmp_path / "e.json"
            q.save(f)
            st = json.loads(f.read_text())
        else:
            f = tmp_path / "e.db"
            q.save_sqlite(f)
            con = sqlite3.connect(f)
            st = json.loads(con.execute("SELECT v FROM meta WHERE k = 'state'").fetchone()[0])
        n, op = next((n, op) for n, ops in st["expanded"].items() for op, v in ops.items() if v)
        st["expanded"][n][op][0] += 1                                        # a well-formed but wrong cached output
        if fmt == "json":
            f.write_text(json.dumps(st))
            with pytest.raises(ValueError, match="differ from the last checkpoint"):
                PE.Panner.load(f)
        else:
            con.execute("UPDATE meta SET v = ? WHERE k = 'state'", (json.dumps(st),))
            con.commit()
            con.close()
            with pytest.raises(ValueError, match="differ from the last checkpoint"):
                PE.Panner.load_sqlite(f)


# ---- M09 / M09b: the stored tip and stored length are each checked on their own, with the anchor given
@pytest.mark.parametrize("field,value", [("tip", "f" * 64), ("length", 1)])
def test_X_M09_a_stored_tip_or_length_edited_alone_is_refused_even_with_the_anchor(tmp_path, field, value):
    q = _small()
    f = tmp_path / "t.json"
    tip = q.save(f)
    st = json.loads(f.read_text())
    st["ledger"][field] = value if field == "tip" else st["ledger"]["length"] + 1
    f.write_text(json.dumps(st))
    with pytest.raises(ValueError, match="ledger does not verify"):
        PE.Panner.load(f, anchor=tip)
    db = tmp_path / "t.db"
    tip = q.save_sqlite(db)
    con = sqlite3.connect(db)
    st = json.loads(con.execute("SELECT v FROM meta WHERE k = 'state'").fetchone()[0])
    st["ledger"][field] = value if field == "tip" else st["ledger"]["length"] + 1
    con.execute("UPDATE meta SET v = ? WHERE k = 'state'", (json.dumps(st),))
    con.commit()
    con.close()
    with pytest.raises(ValueError, match="ledger does not verify"):
        PE.Panner.load_sqlite(db, anchor=tip)


def test_N4_a_loaded_engine_has_the_same_attributes_and_a_missing_database_is_not_created(tmp_path):
    a = PE.Panner([246], holdout=0)
    a.run(1)
    a.accept_run(30)
    f = tmp_path / "s.json"
    a.save(f)
    b = PE.Panner.load(f)
    assert set(vars(a)) == set(vars(b)) and b.acceptance is None and b.transfers == {}
    with pytest.raises(FileNotFoundError):
        PE.Panner.load_sqlite(tmp_path / "missing.db")
    assert not (tmp_path / "missing.db").exists()


@pytest.mark.parametrize("damage", ["no_ledger", "no_bodies", "no_tip", "checkpoint_without_events", "list_instead_of_object"])
def test_N4_damaged_structure_is_a_ValueError_not_a_KeyError(tmp_path, damage):
    q = _small()
    f = tmp_path / "s.json"
    q.save(f)
    st = json.loads(f.read_text())
    if damage == "no_ledger":
        del st["ledger"]
    elif damage == "no_bodies":
        del st["ledger"]["bodies"]
    elif damage == "no_tip":
        del st["ledger"]["tip"]
    elif damage == "checkpoint_without_events":
        cp = json.loads(st["ledger"]["bodies"][-1])
        del cp["events"]
        st["ledger"]["bodies"][-1] = json.dumps(cp, sort_keys=True)
        _rechain_json(st)
    else:
        st = [st]
    f.write_text(json.dumps(st))
    with pytest.raises(ValueError):
        PE.Panner.load(f)
