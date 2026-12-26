# CLASS: COMPUTATION
"""
DR equality: 123=222, 234=333, 345=444, ...
================================================
Owner's observation: consecutive triples share digital root with repdigit triples.

123 = 222 (DR 6)
234 = 333 (DR 9)
345 = 444 (DR 3)
456 = 555 (DR 6)
567 = 666 (DR 9)
678 = 777 (DR 3)
789 = 888 (DR 6)

The "=" is DR equality: same digit sum mod 9.

WHY IT WORKS
=============
Consecutive triple: 100a + 10(a+1) + (a+2) = 111a + 12.
Repdigit triple: 111(a+1) = 111a + 111.
Difference: 111a+111 - (111a+12) = 99.
DR(99) = 9 ≡ 0 mod 9. Adding 99 preserves the digital root.

GF(37) STRUCTURE
=================
111 = 3 × 37.
Every consecutive triple: 111a + 12 ≡ 12 mod 37. Always SA_ST_A (sovereign target).
Every repdigit triple: 111(a+1) ≡ 0 mod 37. Always SEAM.

The consecutive triples all land on 12 (sovereign target).
The repdigit triples all land on 0 (SEAM).
This is algebraic: 111 ≡ 0 mod 37, so 111a ≡ 0 for all a.

DR CYCLE
=========
Repdigit triple DRs cycle {3, 6, 9} — the trinity.
111→3, 222→6, 333→9, 444→3, 555→6, 666→9, 777→3, 888→6, 999→9.

CONNECTION TO 555
==================
555 = 15 × 37 = SEAM. This is also the number from the owner's
695 digit operation: 6+9=15 → 555. The repdigit triples are all
multiples of 37 by construction (111 = 3×37), and 555 = 5 × 111
appears in both the DR equality table and the γ₁ digit breakdown.
"""

import sys, os, pathlib
sys.path.append(str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import dr_pos as dr, orbit_of

def run():
    checks = []
    def c(name, cond):
        assert cond, f"FAILED: {name}"
        checks.append(name)

    c("111 = 3 × 37", 111 == 3 * 37)

    # DR equality for all 7 pairs
    for a in range(1, 8):
        consec = 111 * a + 12
        repdig = 111 * (a + 1)
        c(f"DR({consec}) = DR({repdig})", dr(consec) == dr(repdig))
        c(f"{consec} mod 37 = 12 SA_ST_A", consec % 37 == 12 and orbit_of(consec) == "SA_ST_A")
        c(f"{repdig} mod 37 = 0 SEAM", repdig % 37 == 0 and orbit_of(repdig) == "SEAM")

    # Difference is always 99
    for a in range(1, 8):
        consec = 111 * a + 12
        repdig = 111 * (a + 1)
        c(f"{repdig} - {consec} = 99", repdig - consec == 99)

    # DR cycle is {3, 6, 9}
    drs = [dr(111 * k) for k in range(1, 10)]
    c("repdigit DRs cycle {3,6,9}", set(drs) == {3, 6, 9})
    c("DR cycle is [3,6,9,3,6,9,3,6,9]", drs == [3,6,9,3,6,9,3,6,9])

    # 555 connection
    c("555 = 15 × 37", 555 == 15 * 37)
    c("555 = 3 × 5 × 37 SEAM", 555 == 3 * 5 * 37 and orbit_of(555) == "SEAM")
    c("555 palindrome", str(555) == str(555)[::-1])

    print(f"All {len(checks)} checks passed.")
    for name in checks:
        print(f"  ✓ {name}")

if __name__ == "__main__":
    run()
