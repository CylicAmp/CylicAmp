#!/usr/bin/env python3
"""egor_enumerate_orbits.py -- the exact-cover certificate for P_m = 1 + 5 * 2^m, and the enumeration of its minimum covers.

The owner's script (2026-12-09), kept as `verify_and_enumerate_orbits` with the owner's constants as defaults (632 core rules,
residual families of sizes 2, 2, 2, 3, 2, 48 covers of size 637), plus what a replay on the real ledger needs:

  analyse(rules)            from a ledger {rule: set of exponents it certifies composite} compute the certificate: the exponents
                            covered by exactly one rule (E), whether the witness map is injective, the forced core, the residual
                            exponents the core leaves, their candidate families, whether the families are pairwise disjoint
                            (the premise that makes the bound |core| + |residual| exact), and the number of minimum covers.
  enumerate_min_covers      the core plus one rule from each family: every minimum cover when the premises hold.
  verify_and_enumerate_orbits   the owner's function, unchanged in behaviour.

    python3 tools/egor_enumerate_orbits.py                  the owner's synthetic stub: 48 covers of size 637
    python3 tools/egor_enumerate_orbits.py ledger.json      a ledger as JSON {"rule id": [exponent, ...], ...}

The stub's core is synthetic (ids 1..632). Its five residual families are real: every prime in them divides 1 + 5 * 2^m for its exponent
(math/theorems/pasted_dual_certificate_5_2m_plus_1_audit_2026_12_09.py), but which primes the real ledger holds for each exponent is not
known here (the primes dividing P_m are 3, 2, 3, 4, 2 in number below 10^7; the ledger's families are 2, 2, 2, 3, 2).
"""
import itertools
import json
import sys
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set


def analyse(rules: Dict[Any, Set[int]], universe: Optional[Set[int]] = None) -> Dict[str, Any]:
    """The certificate of a covering ledger. `universe` defaults to the union of the rules' footprints."""
    rules = {r: set(s) for r, s in rules.items()}
    U = set(universe) if universe is not None else set().union(*rules.values()) if rules else set()
    cov = {e: [r for r, s in rules.items() if e in s] for e in U}
    uncovered = sorted(e for e in U if not cov[e])
    E = sorted(e for e in U if len(cov[e]) == 1)
    phi = {e: cov[e][0] for e in E}
    core = set(phi.values())
    injective = len(core) == len(E)
    U_core = set().union(*(rules[r] for r in core)) if core else set()
    U_res = sorted(U - U_core)
    families = {e: list(cov[e]) for e in U_res}
    in_families = [r for fam in families.values() for r in fam]
    disjoint = len(in_families) == len(set(in_families))
    h4 = all(len(rules[r] & set(U_res)) == 1 for r in set(in_families))        # no rule covers two residual exponents
    exact = not uncovered and h4
    shape = [len(families[e]) for e in U_res]
    n_min = None
    if exact:
        n_min = 1
        for k in shape:
            n_min *= k
    return {"universe": len(U), "uncovered": uncovered, "E": E, "injective": injective, "core": sorted(core, key=str),
            "n_core": len(core), "residual": U_res, "families": families, "shape": shape, "pairwise_disjoint": disjoint,
            "no_cross_residual_rule": h4, "opt": len(core) + len(U_res) if exact else None, "lower_bound": len(core) + (len(U_res) if h4 else 0),
            "n_min_covers": n_min}


def enumerate_min_covers(core: Iterable[Any], families: Sequence[Sequence[Any]]) -> List[Set[Any]]:
    """The core plus one rule from each family (every minimum cover, when the families are pairwise disjoint and cross-free)."""
    core = set(core)
    out = []
    for choice in itertools.product(*families):
        out.append(core | set(choice))
    return out


def verify_and_enumerate_orbits(
    r_core: Set[int],
    residual_families: Dict[int, List[int]],
    expected_core: int = 632,
    expected_shapes: Sequence[int] = (2, 2, 2, 3, 2),
) -> List[Set[int]]:
    """The owner's function. Given R_core (size 632) and the residual dictionary
    {22419: [r1, r2], 25357: [r3, r4], 32139: [r5, r6], 87019: [r7, r8, r9], 94753: [r10, r11]}
    assert structural independence and construct the 48 minimum covers (the defaults are the owner's numbers)."""
    assert len(r_core) == expected_core, f"R_core size must be {expected_core}, got {len(r_core)}"
    assert len(residual_families) == len(expected_shapes), f"Residual size must be {len(expected_shapes)}, got {len(residual_families)}"
    family_lists = list(residual_families.values())
    actual_shapes = [len(fam) for fam in family_lists]
    assert actual_shapes == list(expected_shapes), f"Mismatch in shapes: {actual_shapes} vs {list(expected_shapes)}"
    all_residual_rules: List[int] = []
    for fam in family_lists:
        all_residual_rules.extend(fam)
    assert len(all_residual_rules) == len(set(all_residual_rules)), "Residual families are not pairwise disjoint!"
    assert set(all_residual_rules).isdisjoint(r_core), "Residual candidates overlap with R_core!"
    size = expected_core + len(expected_shapes)
    expected_count = 1
    for k in expected_shapes:
        expected_count *= k
    covers = enumerate_min_covers(r_core, family_lists)
    for cover in covers:
        assert len(cover) == size, f"Minimum cover size must be exactly {size}, got {len(cover)}"
    assert len(covers) == expected_count, f"Expected {expected_count} covers, got {len(covers)}"
    return covers


STUB_RESIDUAL = {
    22419: [12637, 17167],
    25357: [14957, 26813],
    32139: [27487, 38197],
    87019: [10253, 95327, 1887143],
    94753: [5171, 1160129],
}


def main(argv: Sequence[str]) -> int:
    if len(argv) > 1:
        ledger = {k: set(v) for k, v in json.load(open(argv[1])).items()}
        cert = analyse(ledger)
        print(json.dumps({k: v for k, v in cert.items() if k not in ("core", "E")}, default=str, indent=1))
        print(f"core {cert['n_core']} rules, residual {cert['residual']}, opt {cert['opt']}, minimum covers {cert['n_min_covers']}")
        return 0
    covers = verify_and_enumerate_orbits(set(range(1, 633)), STUB_RESIDUAL)
    print(f"Successfully generated {len(covers)} distinct minimum covers of size {len(covers[0])}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
