"""Panning engine P04: one test per requirement R01-R35 of the owner's P04 audit (panning_engine.py)."""
import importlib.util
import pathlib
from fractions import Fraction as F

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("panning_engine", ROOT / "panning_engine.py")
PE = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(PE)
SEEDS = [14134725141, 246, 57, 1089]


def run(gens=3, **kw):
    p = PE.Panner(SEEDS, **kw)
    p.run(gens)
    return p


P = run()


def test_R01_three_surfaces():
    q = PE.Panner([100])
    assert q.frontier[100] == {"-": [99], "0": [100], "+": [101]}


def test_R02_reciprocal_population_growth():
    q = PE.Panner(SEEDS, base=4, budget=10 ** 6)
    q.run(3)
    exp = [g["expanded"] for g in q.growth]
    assert exp[:3] == [4, 8, 12] and [F(b - a, a) for a, b in zip(exp, exp[1:3])] == [F(1, 1), F(1, 2)]
    assert all(PE.capacity(g, 8) * (1 + F(1, g)) == PE.capacity(g + 1, 8) for g in range(1, 200))


def test_R03_exact_fractions():
    assert PE.window(7) == (F(6, 7), F(1), F(8, 7)) and all(isinstance(x, F) for x in PE.window(3))


def test_R04_immutable_ledger():
    L = PE.Ledger()
    L.append({"a": 1})
    L.append({"b": 2})
    assert L.verify() and not hasattr(L, "remove") and not hasattr(L, "pop")
    L._records[0] = '{"a": 9}'                                   # tampering is detected
    assert not L.verify()


def test_R05_independent_surface_recursion():
    seed = P.train[0]
    sides = P.frontier[seed]
    assert set(sides) == {"-", "0", "+"}
    assert {d["surface"] for ds in P.values.values() for d in ds if d["seed"] == seed} >= {"-", "0", "+"}


def test_R06_three_pair_comparison():
    c = P.compare(1089)
    assert set(c["agree"]) == {"-0", "0+", "-+"} and all(isinstance(v, list) for v in c["agree"].values())


def test_R07_automatic_replanting():
    gen1_new = {v for v, d in P.first.items() if d["gen"] == 1}
    expanded_gen2 = {d["parent"] for ds in P.values.values() for d in ds if d["gen"] == 2}
    assert expanded_gen2 and expanded_gen2 <= gen1_new | set(P.train) | {s - 1 for s in P.train} | {s + 1 for s in P.train}


def test_R08_compression_with_provenance():
    multi = [v for v, ds in P.values.items() if len(ds) > 1]
    assert multi and len(P.values) < len(P.ledger)                # stored once, every derivation kept
    assert all({"parent", "op", "seed", "surface", "gen"} <= set(d) for d in P.values[multi[0]])


def test_R09_paths_and_discoveries_separate():
    recs = P.ledger.records()
    assert sum(r["new"] for r in recs) == len(P.values) and any(not r["new"] for r in recs)


def test_R10_growth_recalculated():
    g = P.growth
    assert g[1]["rate"] == F(g[1]["expanded"] - g[0]["expanded"], g[0]["expanded"]) and g[1]["target"] == F(1, 1)


def test_R11_independent_verification():
    assert P.failures == [f for f in P.failures if f["kind"] != "verification"]     # the twins agreed on every event
    for op, (a, b) in PE.BASE.items():
        assert all(a(n) == b(n) for n in (1, 10, 246, 1089, 99991, 14134725141)), op


def test_R12_complete_modular_periods():
    assert PE.period(1, 2, 37) == 36 and PE.period(1, 2, 73) == 9 and PE.period(1, 26, 37) == 3 and PE.period(1, 2, 9) == 6


def test_R13_cross_domain_transfer():
    t = PE.transfer(2)
    assert {m: t[m]["order"] for m in t} == {9: 6, 37: 36, 73: 9, 333: 36}


def test_R14_persistent_learning(tmp_path):
    f = tmp_path / "s.json"
    P.save(f)
    q = PE.Panner.load(f)
    assert set(q.values) == set(P.values)
    assert {k for k, v in q.identities.items() if v["status"] == "FAILED"} >= {k for k, v in P.identities.items() if v["status"] == "FAILED"}


def test_R15_complete_execution_records():
    st = P.state()
    assert st["ledger_len"] == len(P.ledger) and st["ledger_tip"] == P.ledger.tip and st["growth"]


def test_R16_unsuccessful_tests_kept():
    assert any(f["kind"] == "identity" for f in P.failures)


def test_R17_invariants():
    inv = P.invariants()
    assert "flip-gap = 0 mod 9" in inv and inv["flip-gap = 0 mod 9"] > 0


def test_R18_status_classification():
    st = {k: v["status"] for k, v in P.identities.items()}
    assert st["flip-gap n = 0 mod 9"] == "PROVEN" and st["flip-sum n = 0 mod 11"] == "FAILED"
    assert set(st.values()) <= {"PROVEN", "VERIFIED", "FAILED", "OPEN"}


def test_R19_multidomain():
    ops = {d["op"] for ds in P.values.values() for d in ds}
    assert {"mod9", "mod37", "mod73", "mod333"} <= ops


def test_R20_observation_separate_from_population():
    assert PE.window(4) == (F(3, 4), 1, F(5, 4)) and PE.capacity(4, 8) == 32               # window shrinks, capacity grows
    assert PE.window(5)[2] - PE.window(5)[0] < PE.window(4)[2] - PE.window(4)[0] and PE.capacity(5, 8) > PE.capacity(4, 8)


def test_R21_new_operators():
    q = PE.Panner([246])
    made = q.generate_operators()
    assert "root.flip" in made and q.operators["root.flip"][0](1089) == [9] and q.operators["mod9.digits"][0](99) == [0]


def test_R22_learned_resolution():
    k, score = P.learn_resolution([10, 99, 246, 1000])
    assert k in (1, 2, 3) and score[k] == max(score.values())


def test_R23_connected_seeds():
    c = P.connections()
    assert c and all(len(s) > 1 for s in c.values())


def test_R24_heldout_testing():
    assert P.held and P.heldout_result and all(P.heldout_result.values())


def test_R25_minimal_representation():
    v = next(v for v, d in P.first.items() if d["gen"] == 2)
    path = P.minimal_path(v)
    assert path[-1] == v and path[0] in set(SEEDS) and len(path) >= 3


def test_R26_information_preserving_transfer():
    t = PE.transfer(3)
    assert t[37]["permutation"] and not t[9]["permutation"] and not t[333]["permutation"]


def test_R27_structural_detection():
    s = P.structures()
    assert s["fixed"]["root"] and all(1 <= n <= 9 for n in s["fixed"]["root"]) and s["flip 2-cycles"]


def test_R28_identity_generation():
    assert len(P.identities) >= 10 and all("test" in v for v in P.identities.values())


def test_R29_recursive_identity_testing():
    tested = {k: v["tested"] for k, v in P.identities.items() if v["status"] == "PROVEN"}
    assert tested and min(tested.values()) > len(SEEDS)                                     # re-tested every generation


def test_R30_novelty_tracking():
    nov = P.novelty(known=["flip-gap n = 0 mod 9"])
    assert "flip-gap n = 0 mod 9" not in nov and "root(flip n) = root n" in nov


def test_R31_counterexample_learning():
    assert ("n = flip(flip n)", 10) in P.counterexamples or any(n == "n = flip(flip n)" for n, _ in P.counterexamples)
    assert PE.flip(PE.flip(10)) != 10


def test_R32_knowledge_graph():
    g = P.graph
    assert len(g["nodes"]) == len(P.values) and len(g["edges"]) == len(P.ledger) - len(SEEDS)


def test_R33_evidence_based_selection():
    top = P.select(3)
    assert len(top) == 3 and len(P.values[top[0]]) == max(len(d) for d in P.values.values())


def test_R34_deduplication():
    assert len(P.values) == len(set(P.values)) and len(P.graph["nodes"]) == len(P.values)


def test_R35_budgeted_productive_recursion():
    q = PE.Panner(SEEDS, budget=50)
    q.run(10)
    assert q.spent <= 50 + len(PE.BASE) and len(q.growth) < 10


def test_requirements_listed():
    r = PE.requirements()
    assert list(r) == [f"R{i:02d}" for i in range(1, 36)]
    names = {n for n in globals() if n.startswith("test_R")}
    assert {n[5:8] for n in names} >= set(r)


def test_P04_egor_controller_one_acceptance_one_step():
    q = PE.Panner([246], holdout=0)
    a = q.accept_run(101)
    assert a["population"] == 101 and len(a["steps"]) == 100
    assert all(s["next"] == s["N"] + 1 and s["rate"] == F(1, s["N"]) for s in a["steps"])     # N (1 + 1/N) = N + 1
    assert [s["N"] for s in a["steps"]] == list(range(1, 101))
    assert a["connections"] > 0 and a["comparisons"] <= 3 * 100                                # repeats do not grow N


def test_P04_sqlite_restart(tmp_path):
    db = tmp_path / "egor.db"
    P.save_sqlite(db)
    q = PE.Panner.load_sqlite(db)
    assert set(q.values) == set(P.values) and q.ledger.tip == P.ledger.tip and q.ledger.verify()
    assert {k: v["status"] for k, v in q.identities.items()} == {k: v["status"] for k, v in P.identities.items()}
    import sqlite3
    con = sqlite3.connect(db)
    con.execute("UPDATE ledger SET body = '{}' WHERE i = 0")
    con.commit()
    con.close()
    try:
        PE.Panner.load_sqlite(db)
        assert False, "a tampered ledger must be refused"
    except ValueError:
        pass
