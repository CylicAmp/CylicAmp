# CLASS: AUDIT
"""
Michael's Rules FARM — Boolean gate exhaustive verification.

Checks:
- t=0: 5-bit gate, 32 assignments, exactly 1 accepted (all-ones).
- t=1: 5+6=11-bit gate with 1 transition, 2048 assignments, 1 accepted.
- t=2: 5+12=17-bit gate with 2 transitions, 131072 assignments, 1 accepted.
- h propagates monotonically (nxt <= h at every step).
- h = all(bits) at every endpoint — the AND gate is the unique solution.
- 1024 set union identity checks (|A∪B| = |A| + |B| - |A∩B|) over all
  32×32 pairs of subsets of {0,1,2,3,4}.

Scope: formal Boolean predicates and finite set identities;
not semantic transition validation.
"""
from itertools import product
import json
from pathlib import Path


def farm():
    rows = []
    for t in range(3):
        total = accepted = 0
        for bits in product((0, 1), repeat=6 * t + 5):
            h = int(all(bits[:5]))
            for k in range(t):
                nxt = h * int(all(bits[5 + 6 * k:11 + 6 * k]))
                assert nxt <= h
                h = nxt
            assert h == int(all(bits))
            total += 1
            accepted += h
        assert accepted == 1
        rows.append(dict(transitions=t, assignments=total, accepted=accepted))
    sets = [{i for i in range(5) if mask >> i & 1} for mask in range(32)]
    for a in sets:
        for b in sets:
            assert len(a | b) == len(a) + len(b) - len(a & b)
    return dict(
        status="PASS",
        historical=rows,
        union_checks=1024,
        scope="Formal Boolean predicates and finite set identities; "
              "not semantic transition validation",
    )


if __name__ == "__main__":
    result = farm()
    Path(__file__).with_name(
        "michaels_rules_farm_receipt.json"
    ).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
