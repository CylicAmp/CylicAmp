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
