#!/usr/bin/env python3
"""EGOR: preserve every modular witness when contracting a rule set.

Plant -> verify -> harvest -> replant, on P_m = 5*2^m+1 only.
Use the existing verified-core generator and minimum-cover certificate.
A chosen cover is an execution optimization, NOT a deletion of rules.
"""
import argparse
import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path

import egor_verified_core as core
import egor_enumerate_orbits as covers

ROOT = Path(__file__).resolve().parents[1]
SOURCES = (
    "tools/egor_regeneration.py",
    "tools/egor_verified_core.py",
    "tools/egor_enumerate_orbits.py",
    "math/theorems/egor_seed_regeneration_domino_audit_2026_12_28.py",
    "math/theorems/egor_domino_regeneration_ii_audit_2026_12_28.py",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def footprints(rules, lo, hi):
    """Return every rule, even if its footprint is empty in this window."""
    require(0 <= lo <= hi, "require 0 <= lo <= hi")
    out = {}
    for q, d, t, m0 in rules:
        require(q not in out, f"duplicate rule q={q}")
        start = lo + (m0 - lo) % d
        # q divides P_m, but if q == P_m it does not certify compositeness.
        # The bit-length guard avoids constructing huge P_m.
        while start <= hi and start < q.bit_length() and q >= 5 * (1 << start) + 1:
            start += d
        out[q] = set(range(start, hi + 1, d))
    return out


def reverse_index(fp, lo, hi):
    by_m = {m: [] for m in range(lo, hi + 1)}
    for q, ms in fp.items():
        for m in ms:
            by_m[m].append(q)
    return by_m


def choose_cover(fp, certificate):
    """Choose one exact minimum only where the certificate proves it.

    Otherwise use deterministic greedy completion; no optimality claim.
    """
    selected = set(certificate["core"])
    if certificate["opt"] is not None:
        selected.update(min(family) for family in certificate["families"].values())
        require(len(selected) == certificate["opt"], "exact cover mismatch")
        return selected, "exact_disjoint_residual_certificate"
    remaining = set(certificate["residual"])
    candidates = {q: ms & remaining for q, ms in fp.items() if q not in selected and ms & remaining}
    while remaining:
        q = max(candidates, key=lambda x: (len(candidates[x] & remaining), -x))
        gain = candidates.pop(q) & remaining
        require(bool(gain), "uncovered residual")
        selected.add(q)
        remaining -= gain
    return selected, "greedy_upper_bound_not_certified_minimum"


def summarize_window(fp, lo, hi, active, order=6):
    by_m = reverse_index(fp, lo, hi)
    histogram = Counter()
    a_hist = Counter()
    witness_totals = [0] * order
    inactive_totals = [0] * order
    inactive_only = []
    frontier = []
    for m, qs in by_m.items():
        w = len(qs)
        a = sum(q in active for q in qs)
        histogram[w] += 1
        a_hist[a] += 1
        if not w:
            frontier.append(m)
        elif not a:
            inactive_only.append(m)
        for k in range(1, order + 1):
            # Vandermonde: all subsets minus active-only subsets.
            total = math.comb(w, k)
            witness_totals[k - 1] += total
            inactive_totals[k - 1] += total - math.comb(a, k)
    full = {m for m, qs in by_m.items() if qs}
    active_covered = {m for m, qs in by_m.items() if any(q in active for q in qs)}
    require(len(full) + len(frontier) == hi - lo + 1, "window partition")
    require(full - active_covered == set(inactive_only), "inactive-only partition")
    require(sum(len(ms) for ms in fp.values()) == witness_totals[0], "incidence count")
    report = {
        "bounds_inclusive": [lo, hi],
        "exponents": hi - lo + 1,
        "classified": len(full),
        "unclassified": len(frontier),
        "classified_by_active": len(active_covered),
        "classified_by_inactive_only": len(inactive_only),
        "incidence_edges": witness_totals[0],
        "inactive_incidence_edges": inactive_totals[0],
        "rules_with_witnesses": sum(bool(ms) for ms in fp.values()),
        "inactive_rules_with_witnesses": sum(bool(ms) and q not in active for q, ms in fp.items()),
        "witness_count_histogram": dict(sorted(histogram.items())),
        "active_witness_count_histogram": dict(sorted(a_hist.items())),
        "witness_subsets_by_order": dict(enumerate(witness_totals, 1)),
        "witness_subsets_using_inactive_by_order": dict(enumerate(inactive_totals, 1)),
        "witness_index_sha256": digest(by_m),
        "unclassified_sha256": digest(frontier),
        "inactive_only_sha256": digest(inactive_only),
        "first_unclassified": frontier[:20],
        "first_inactive_only": inactive_only[:20],
        "first_inactive_only_witnesses": {m: by_m[m] for m in inactive_only[:20]},
    }
    return report, by_m, frontier, inactive_only


def regenerate(rules, lo, hi, next_span, order=6, supplied_active=None, certify_optimum=False):
    """Validate every rule; retain the full sparse ledger and next-window handoff."""
    require(not sys.flags.optimize, "run with assertions enabled (no python -O)")
    require(next_span > 0 and 1 <= order <= 20, "positive next span, order in 1..20")
    rules = sorted(rules)
    for rule in rules:
        core.validate_rule(*rule)
    fp = footprints(rules, lo, hi)
    # Analyse only the classified universe; unclassified means unknown, not prime.
    cert = covers.analyse(fp)
    if supplied_active is None:
        active, mode = choose_cover(fp, cert)
    else:
        active = set(supplied_active)
        require(active <= set(fp), "active list contains unknown rule")
        mode = "supplied_cover_not_certified_minimum"
    initial, first_index, unresolved, initial_misses = summarize_window(fp, lo, hi, active, order)
    require(not initial_misses, "chosen active set fails to cover the classified universe")
    require(cert["universe"] == initial["classified"], "certificate universe mismatch")
    solver = None
    if certify_optimum:
        # The legacy core classifier assumes every hit is a proper divisor.
        # Only call it when this precondition is true throughout the window.
        require(not rules or lo >= rules[-1][0].bit_length()
                or rules[-1][0] < 5 * (1 << lo) + 1,
                "solver requires every rule prime below the smallest P_m")
        solver = core.cover_summary(rules, lo, hi)
        require(solver["universe"] == initial["classified"], "solver universe mismatch")
        require(len(active) >= solver["optimum"], "active cover below solver optimum")
        if len(active) == solver["optimum"]:
            mode = "minimum_by_verified_core_milp"
    next_fp = footprints(rules, hi + 1, hi + next_span)
    nxt, next_index, next_unresolved, reclaimed = summarize_window(next_fp, hi + 1, hi + next_span, active, order)
    inactive = set(fp) - active
    require(len(active) + len(inactive) == len(rules), "rule partition")
    ledger = {
        "rules": [list(r) for r in rules],
        "active_rule_ids": sorted(active),
        "inactive_rule_ids": sorted(inactive),
        "initial_witnesses": first_index,
        "initial_unclassified": unresolved,
        "next_witnesses": next_index,
        "next_unclassified": next_unresolved,
        "next_inactive_only": reclaimed,
    }
    report = {
        "schema_version": 1,
        "claim_id": "EGOR-REGENERATION-WITNESS-001",
        "status": "EXECUTED",
        "input_specific": True,
        "definition": "P_m = 5*2^m+1; proper prime divisor witnesses for odd primes q != 5 only",
        "rule_count": len(rules),
        "rule_table_sha256": digest(ledger["rules"]),
        "active_count": len(active),
        "inactive_count": len(inactive),
        "active_ids_sha256": digest(ledger["active_rule_ids"]),
        "inactive_ids_sha256": digest(ledger["inactive_rule_ids"]),
        "selection": mode,
        "forced_core_count": cert["n_core"],
        "residual_exponents": len(cert["residual"]),
        "certificate_exact_minimum": cert["opt"],
        "certificate_minimum_cover_count": cert["n_min_covers"],
        "verified_core_solver_optimum": solver["optimum"] if solver else None,
        "witness_subset_order_limit": order,
        "initial": initial,
        "next": nxt,
        "ledger_sha256": digest(ledger),
        "sources": [{"path": p, "sha256": hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
                     if (ROOT / p).is_file() else None} for p in SOURCES],
        "limitations": [
            "A finite sieve does not certify primality of unclassified P_m.",
            "A greedy or supplied cover is not a proved minimum cover.",
            "Witness subsets are counted per exponent, not distinct global rule sets.",
            "The next window uses the unchanged rule table; no claim of new prime factors beyond its bound.",
        ],
    }
    return report, ledger


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--limit", type=int, default=10000, help="exclusive prime bound")
    p.add_argument("--lo", type=int, default=201)
    p.add_argument("--hi", type=int, default=1000)
    p.add_argument("--next-span", type=int, default=1000)
    p.add_argument("--order", type=int, default=6)
    p.add_argument("--active", type=Path, help="optional JSON list of active prime rule IDs")
    p.add_argument("--certify-optimum", action="store_true", help="compare the chosen cover with the existing exact-cover MILP")
    p.add_argument("--output", type=Path, help="write summary JSON")
    p.add_argument("--ledger", type=Path, help="write complete sparse witness ledger")
    args = p.parse_args()
    require(args.limit >= 3, "exclusive prime bound must be >= 3")
    require(not sys.flags.optimize, "run with assertions enabled (no python -O)")
    rules = core.build_rules(args.limit)
    active = json.loads(args.active.read_text()) if args.active else None
    report, ledger = regenerate(rules, args.lo, args.hi, args.next_span, args.order, active, args.certify_optimum)
    report["prime_bound_exclusive"] = args.limit
    for path, data in ((args.output, report), (args.ledger, ledger)):
        if path:
            path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
