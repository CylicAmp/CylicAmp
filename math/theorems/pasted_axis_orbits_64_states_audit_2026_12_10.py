# CLASS: AUDIT
"""
Audit of a pasted JSON (owner's message, 2026-12-10, no code and no text with it; kept as given in records/pasted_axis_orbits_64_states_as_given_2026_12_10.json).

The program that wrote it is not in the message or the repository (no file has these keys). Every number in it is reproduced below by ONE construction, which the data
itself fixes:
  * 64 states = 6-bit strings; state n carries the bits of n - 1, most significant bit first (state 12 = "001011" = 11).
  * The 6 bits are the 6 points (i, j, k), i + j + k = 2, of a triangle of side 3, in the order (0,0,2) (0,1,1) (0,2,0) (1,0,1) (1,1,0) (2,0,0): rows i = 0, 1, 2 of
    lengths 3, 2, 1. row_signature = the number of 1s in each row (that is what makes the fiber signatures run over 0..3 x 0..2 x 0..1).
  * "axis" = the 6 permutations of the three coordinates i, j, k (the symmetries of the triangle), listed in itertools.permutations order: identity, swap(j,k),
    swap(i,j), the two 3-cycles, swap(i,k) -- fixed counts 2^6, 2^4, 2^4, 2^2, 2^2, 2^4 = 64, 16, 16, 4, 4, 16.
  * "transpose" = swap(i, j), the reflection (r, c) -> (c, r) of the staircase 3, 2, 1; "complement" = flip every bit.
  * The file is json.dumps(..., indent=2, sort_keys=True) with integer keys: the rebuild matches the pasted text character for character.

RIGHT (rebuilt and compared, and checked a second way where one exists):
  * weights 1, 6, 15, 20, 15, 6, 1 = C(6, k).
  * axis: 20 orbits = (64 + 16 + 16 + 4 + 4 + 16) / 6 (Burnside); orbit sizes 1 (x4), 3 (x12), 6 (x4); orbits by weight 1, 2, 4, 6, 4, 2, 1 = the coefficients of
    [(1+t)^6 + 3 (1+t)^2 (1+t^2)^2 + 2 (1+t^3)^2] / 6 (Polya). The 4 fixed states: all 0, all 1, the three corners, the three edge midpoints.
  * axis with complement (order 12): no state is fixed by complement-after-g for any g (identity: x = not x; a reflection fixes 2 cells; a rotation has odd 3-cycles),
    so 10 orbits = (120 + 0) / 12; sizes 2 (x2), 6 (x6), 12 (x2).
  * transpose: 16 = 2^4 fixed states, by weight 1, 2, 3, 4, 3, 2, 1 = the coefficients of (1+t)^2 (1+t^2)^2 (two fixed cells, two swapped pairs).
  * fibers: 24 signatures, size C(3, r0) C(2, r1) C(1, r2), total 64.
  * blocks 12, 19, 21, 44: bits, weights, row signatures, transpose flags and axis orbits [12, 38, 57], [7, 19, 21], [7, 19, 21], [44, 46, 58]
    (12 = two corners and the midpoint between them; 19 and 21 = two midpoints; 44 = three corners and one midpoint).
  * padding: a 3 x 6 rectangle has 18 cells, 6 used, 12 fixed zeros.
NOT REBUILT: "ragged_fixed_zeros": 9. It needs the ragged layout's row lengths, which the paste does not give (9 = 15 - 6 fits rows 6, 5, 4 or a 3 x 5 block, among
  others). Also not given: why the four blocks are 12, 19, 21 and 44.

FALSIFICATION: any assertion failing.
"""
import itertools
import json
import pathlib
from collections import Counter
from math import comb

import sympy

ROOT = pathlib.Path(__file__).resolve().parents[2]
TEXT = (ROOT / "records" / "pasted_axis_orbits_64_states_as_given_2026_12_10.json").read_text()
GIVEN = json.loads(TEXT)

CELLS = [(i, j, 2 - i - j) for i in range(3) for j in range(3 - i)]
assert CELLS == [(0, 0, 2), (0, 1, 1), (0, 2, 0), (1, 0, 1), (1, 1, 0), (2, 0, 0)]
POS = {c: k for k, c in enumerate(CELLS)}
bits = lambda x: format(x, "06b")                                   # MSB first: bit string position k = cell k
PERMS = list(itertools.permutations(range(3)))


def act(p, x):
    s = bits(x)
    out = ["0"] * 6
    for k, c in enumerate(CELLS):
        out[POS[tuple(c[p[t]] for t in range(3))]] = s[k]
    return int("".join(out), 2)


comp = lambda x: 63 - x
row_sig = lambda x: [bits(x)[0:3].count("1"), bits(x)[3:5].count("1"), bits(x)[5:6].count("1")]
transpose = lambda x: act((1, 0, 2), x)
weight = lambda x: bits(x).count("1")


def orbits(gens):
    seen, out = set(), []
    for x in range(64):
        if x in seen:
            continue
        orb = {g(x) for g in gens}
        seen |= orb
        out.append(sorted(orb))
    return out


AX = [lambda x, p=p: act(p, x) for p in PERMS]
AXC = AX + [lambda x, p=p: comp(act(p, x)) for p in PERMS]
ax_orbits, axc_orbits = orbits(AX), orbits(AXC)
rebuilt = {
    "axis_complement_fixed_counts": [sum(comp(act(p, x)) == x for x in range(64)) for p in PERMS],
    "axis_complement_orbit_sizes": dict(sorted(Counter(len(o) for o in axc_orbits).items())),
    "axis_complement_orbits": len(axc_orbits),
    "axis_fixed_counts": [sum(act(p, x) == x for x in range(64)) for p in PERMS],
    "axis_orbit_sizes": dict(sorted(Counter(len(o) for o in ax_orbits).items())),
    "axis_orbit_weights": dict(sorted(Counter(weight(o[0]) for o in ax_orbits).items())),
    "axis_orbits": len(ax_orbits),
    "blocks": {n: {"axis_orbit": sorted({act(p, n - 1) + 1 for p in PERMS}),
                   "bits": bits(n - 1), "row_signature": row_sig(n - 1), "transpose_fixed": transpose(n - 1) == n - 1, "weight": weight(n - 1)}
               for n in (12, 19, 21, 44)},
    "fibers": [{"signature": list(s), "size": c} for s, c in sorted(Counter(tuple(row_sig(x)) for x in range(64)).items())],
    "padding": {"ragged_fixed_zeros": GIVEN["padding"]["ragged_fixed_zeros"], "rectangular_3x6_fixed_zeros": 3 * 6 - 6},
    "states": 64,
    "transpose_weights": dict(sorted(Counter(weight(x) for x in range(64) if transpose(x) == x).items())),
    "weights": dict(sorted(Counter(weight(x) for x in range(64)).items())),
}
assert json.dumps(rebuilt, indent=2, sort_keys=True) == TEXT.rstrip("\n")        # character for character (the ragged 9 copied, not rebuilt)

# second ways
assert [comb(6, k) for k in range(7)] == list(GIVEN["weights"].values())
assert sum(GIVEN["axis_fixed_counts"]) / 6 == 20 == GIVEN["axis_orbits"] and sorted(GIVEN["axis_fixed_counts"]) == [4, 4, 16, 16, 16, 64]
t = sympy.symbols("t")
polya = sympy.Poly(sympy.expand(((1 + t) ** 6 + 3 * (1 + t) ** 2 * (1 + t ** 2) ** 2 + 2 * (1 + t ** 3) ** 2) / 6), t).all_coeffs()[::-1]
assert polya == [1, 2, 4, 6, 4, 2, 1] == list(GIVEN["axis_orbit_weights"].values())
assert (sum(GIVEN["axis_fixed_counts"]) + sum(GIVEN["axis_complement_fixed_counts"])) / 12 == 10 == GIVEN["axis_complement_orbits"]
assert sympy.Poly(sympy.expand((1 + t) ** 2 * (1 + t ** 2) ** 2), t).all_coeffs()[::-1] == [1, 2, 3, 4, 3, 2, 1] == list(GIVEN["transpose_weights"].values())
assert all(f["size"] == comb(3, f["signature"][0]) * comb(2, f["signature"][1]) * comb(1, f["signature"][2]) for f in GIVEN["fibers"])
assert len(GIVEN["fibers"]) == 4 * 3 * 2 and sum(f["size"] for f in GIVEN["fibers"]) == 64
fixed = sorted(bits(o[0]) for o in ax_orbits if len(o) == 1)
assert fixed == ["000000", "010110", "101001", "111111"]                          # all 0, midpoints, corners, all 1
corners = {POS[c] for c in CELLS if 2 in c}
assert corners == {0, 2, 5} and bits(12 - 1) == "001011" and {k for k in range(6) if "001011"[k] == "1"} == {2, 4, 5}   # corners (0,2,0), (2,0,0) + midpoint (1,1,0)
assert {k for k in range(6) if "101011"[k] == "1"} == {0, 2, 4, 5}                                                     # three corners + one midpoint
assert [len(o) for o in ax_orbits if (19 - 1) in o] == [3] and [o for o in ax_orbits if (19 - 1) in o] == [o for o in ax_orbits if (21 - 1) in o]
print("all 13 keys rebuilt from the triangle i + j + k = 2 with S3 on the axes; the text matches character for character; ragged 9 not rebuilt (layout not given)")
print("all assertions passed")
