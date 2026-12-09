"""tools/egor_enumerate_orbits.py: the owner's enumerator (632 core rules, families 2, 2, 2, 3, 2, 48 covers of size 637) and the generic
certificate `analyse`, checked by listing every subset of rules on random set systems, plus a ledger shaped like the owner's."""
import importlib.util
import json
import pathlib
import random

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("egor_enumerate_orbits", ROOT / "tools" / "egor_enumerate_orbits.py")
EO = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(EO)
CORE = set(range(1, 633))


def fam(over):
    d = {k: list(v) for k, v in EO.STUB_RESIDUAL.items()}
    d.update(over)
    return d


def test_the_owners_stub_gives_48_distinct_covers_of_size_637():
    covers = EO.verify_and_enumerate_orbits(CORE, EO.STUB_RESIDUAL)
    assert len(covers) == 48 and all(len(c) == 637 and CORE <= c for c in covers)
    assert len({frozenset(c) for c in covers}) == 48
    assert [len(f) for f in EO.STUB_RESIDUAL.values()] == [2, 2, 2, 3, 2] and 2 * 2 * 2 * 3 * 2 == 48


def test_the_stub_residual_ids_are_real_prime_divisors_of_P_m():
    for m, primes in EO.STUB_RESIDUAL.items():
        assert all((5 * pow(2, m, q) + 1) % q == 0 for q in primes)


@pytest.mark.parametrize("bad, message", [
    (lambda: EO.verify_and_enumerate_orbits(set(range(1, 632)), EO.STUB_RESIDUAL), "R_core size must be 632, got 631"),
    (lambda: EO.verify_and_enumerate_orbits(CORE, {k: v for k, v in list(EO.STUB_RESIDUAL.items())[:4]}), "Residual size must be 5, got 4"),
    (lambda: EO.verify_and_enumerate_orbits(CORE, fam({22419: [12637]})), "Mismatch in shapes"),
    (lambda: EO.verify_and_enumerate_orbits(CORE, fam({25357: [12637, 26813]})), "not pairwise disjoint"),
    (lambda: EO.verify_and_enumerate_orbits(CORE, fam({25357: [5, 26813]})), "overlap with R_core"),
])
def test_each_premise_of_the_owners_function_is_enforced(bad, message):
    with pytest.raises(AssertionError, match=message):
        bad()


def test_a_rule_private_to_two_exponents_makes_the_witness_map_non_injective():
    rules = {"a": {1, 2}, "b": {3}, "c": {3, 4}, "d": {4, 5}}           # exponents 1 and 2 are both private to a; 5 is private to d
    cert = EO.analyse(rules)
    assert cert["E"] == [1, 2, 5] and len(cert["E"]) == 3 and set(cert["core"]) == {"a", "d"} and cert["n_core"] == 2
    assert not cert["injective"]                                        # |E| = 3 but only 2 forced rules
    rules = {"a": {1}, "b": {2}, "c": {2, 3}}
    cert = EO.analyse(rules)
    assert cert["E"] == [1, 3] and cert["injective"] and cert["n_core"] == len(cert["E"])


def brute(rules, universe):
    names = list(rules)
    best, covers = None, []
    for mask in range(1 << len(names)):
        chosen = [names[i] for i in range(len(names)) if mask >> i & 1]
        u = set().union(*(rules[r] for r in chosen)) if chosen else set()
        if universe <= u:
            if best is None or len(chosen) < best:
                best, covers = len(chosen), [frozenset(chosen)]
            elif len(chosen) == best:
                covers.append(frozenset(chosen))
    return best, covers


def test_analyse_equals_exhaustive_search_on_random_ledgers():
    rnd = random.Random(7)
    exact = nontrivial = refused = 0
    for _ in range(700):
        nu, nr = rnd.randint(6, 11), rnd.randint(6, 11)
        dens = rnd.choice([0.15, 0.2, 0.25, 0.3])
        rules = {f"r{i}": {e for e in range(nu) if rnd.random() < dens} for i in range(nr)}
        universe = set().union(*rules.values())
        if not universe:
            continue
        cert = EO.analyse(rules)
        opt, covers = brute(rules, universe)
        assert cert["lower_bound"] <= opt
        if cert["opt"] is not None:
            exact += 1
            assert cert["opt"] == opt and cert["n_min_covers"] == len(covers)
            mine = {frozenset(c) for c in EO.enumerate_min_covers(cert["core"], [cert["families"][e] for e in cert["residual"]])}
            assert mine == set(covers)                               # exactly the minimum covers, no more and no fewer
            nontrivial += bool(cert["residual"])
        else:
            refused += 1
            assert not cert["no_cross_residual_rule"]
    assert exact > 300 and nontrivial > 30 and refused > 30


def test_a_ledger_shaped_like_the_owners_is_certified_637_and_48():
    rules, U = {}, set()
    for i in range(632):
        rules[f"core{i}"] = {10 ** 6 + i, 3 * 10 ** 6 + i % 7}                        # a private exponent each, plus shared ones
    shared = {3 * 10 ** 6 + k for k in range(7)}
    shared_rule = {"shared": shared | {4 * 10 ** 6}}                                  # (covers shared exponents only: never forced)
    residual = {22419: 2, 25357: 2, 32139: 2, 87019: 3, 94753: 2}
    for m, k in residual.items():
        for j in range(k):
            rules[f"res{m}_{j}"] = {m}
    rules.update(shared_rule)
    cert = EO.analyse(rules)
    assert cert["n_core"] == 632 + 1 and cert["residual"] == [22419, 25357, 32139, 87019, 94753]    # the 4 * 10^6 exponent forces "shared"
    rules["shared"] = shared                                                          # now nothing is private to it
    cert = EO.analyse(rules)
    assert cert["n_core"] == 632 and cert["injective"] and cert["shape"] == [2, 2, 2, 3, 2] and cert["pairwise_disjoint"]
    assert cert["opt"] == 637 and cert["n_min_covers"] == 48 and cert["no_cross_residual_rule"]
    covers = EO.enumerate_min_covers(cert["core"], [cert["families"][e] for e in cert["residual"]])
    U = set().union(*rules.values())
    assert len(covers) == 48 and len({frozenset(c) for c in covers}) == 48
    for c in covers:
        assert len(c) == 637 and U <= set().union(*(rules[r] for r in c))
        assert all(not U <= set().union(*(rules[r] for r in c if r != x)) for x in c)   # minimal: no rule can be dropped


def test_analyse_marks_a_rule_covering_two_residual_exponents_as_not_exact():
    rules = {"a": {1}, "b": {1, 2}, "c": {2}, "d": {9}}                 # rule b covers both residual exponents 1 and 2
    cert = EO.analyse(rules)
    opt, covers = brute(rules, {1, 2, 9})
    assert cert["core"] == ["d"] and cert["residual"] == [1, 2] and not cert["no_cross_residual_rule"]
    assert cert["opt"] is None and cert["n_min_covers"] is None and cert["lower_bound"] == 1
    assert opt == 2 and covers == [frozenset({"b", "d"})] and cert["lower_bound"] < opt < len(cert["core"]) + len(cert["residual"]) + 1
    rules = {"x": {1, 2}, "y": {1}, "z": {2}, "w": {3}}
    cert = EO.analyse(rules)
    opt, _ = brute(rules, {1, 2, 3})
    assert opt == 2 and cert["lower_bound"] == 1 and cert["opt"] is None and len(cert["core"]) + len(cert["residual"]) == 3   # 3 would overstate OPT


def test_the_command_line_reads_a_ledger(tmp_path, capsys):
    f = tmp_path / "ledger.json"
    f.write_text(json.dumps({"a": [1, 2], "b": [2, 3], "c": [3]}))
    assert EO.main(["x", str(f)]) == 0
    out = capsys.readouterr().out
    assert "minimum covers" in out
    assert EO.main(["x"]) == 0 and "48 distinct minimum covers of size 637" in capsys.readouterr().out
