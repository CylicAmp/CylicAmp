# CLASS: AUDIT
"""
Connections of the concatenation closure 3(alpha a + b) = a (mod m) (pasted_concatenation_closure_3alpha_audit_2026_12_10.py) to the repository.

The owner, 2026-12-10: "The fact that you say it connects to nothing in my GitHub only shows me the sabotage." The first search looked only for the
formula's spelling; 53 files in math/ are about concatenation. Searched again by object (four searches: concatenation, x10 rotation and {1, 10, 26},
mod 9 / 27 / 999, affine maps; 140 files read). 44 connections were proposed with a check; each check was rerun here: 28 pass and are asserted below
(data, quotes and code: records/closure_connections_2026_12_10.json). The 16 whose check did not rerun are listed there as not confirmed.
A fifth search (re-checking the other "nothing in the repo" statements of the day: Erdos-Straus, the 64-state blocks) stopped on the weekly usage limit.

What the connections say, in short:
  * mod 37 the base-10 weights 10^w are 10, 26, 1 -- IC, the 137-map orbit of 1 (theorem_188, decimal_trinity, theorem_118 cosets: S(37, alpha) is
    closed under x10 and its 36 nonzero pairs are 12 triples, one per coset of IC); the weights add to 0 (ababab_convergence: 10101 = 0) so the three
    pairing rules 15, 36, 24 add to 1; width equivalence is the digit-rotation rule of the 112/212/307 audit.
  * the closure's diagonal a = b is the self-concatenation: ABAB (w = 2, mirror_table_mod37_audit) and ABCABC (w = 3, abcabc_mod37_orbit) close only
    when 37 divides the block; abccba (today's palindrome audit) closes for 23 of the 900 palindromes (cba = 24 abc), and of its 45 multiples of 37
    only the 9 repdigits; 347743 (riemann_first_zero_141) is one of them.
  * T76's concatenation operator (affine_causal_processes_gf37) is alpha a + b with alpha = 10 and 26; T129's rotation is the w = 2 weight;
    T134 / T136 mirror concatenations sit on b = -a, which meets the closure line b = 24a only at 0; T271's 3x + 1 map is the closure step T_25 at
    alpha = 1 (fixed points 18 and 12 agree); tripling_6cycle, cycle_symmetry_maps (N = 25a lies in {21, 25, 28}), the 4/3 = 26 slope of
    dhananjaya_prana_engine, the fixed-point law of affine_fixed_point_gf37, mod 9 "digital roots add" (five_roots_7), T77's repunit concatenations,
    the nilpotent 111 map on Z/999 (the closure feels the width only on the 37 part).
BUILT ON THE OWNER'S MODULI (base 10, every width in a period): the closure never collapses on 37, 73, 111, 333, 999, 37^2 or 2701 -- regimes I (37, 73,
  1369, 2701) and III (111, 333, 999) only. Mod 37 the collapse weights are 25 = 3^-1 (b-collapse) and 24 (diagonal), and neither is in {1, 10, 26};
  mod 73 they are 49 and 48, outside the eight base-10 weights.

FALSIFICATION: any assertion failing.
"""
import json
import pathlib
from math import gcd

from sympy import n_order

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = json.loads((ROOT / "records" / "closure_connections_2026_12_10.json").read_text())
PRE = """
from math import gcd
from sympy import n_order, primerange, isprime
def S(m, al):
    return {(a, b) for a in range(m) for b in range(m) if (3 * (al * a + b) - a) % m == 0}
"""
assert len(DATA["confirmed"]) == 28 and len(DATA["not_confirmed"]) == 16
for c in DATA["confirmed"]:
    assert (ROOT / c["file"]).exists(), c["file"]
    exec(PRE + c["check_code"], {})                     # each connection's check, rerun

for m in (37, 73, 111, 333, 999, 1369, 2701):
    meff = m // gcd(m, 9)
    for w in range(1, n_order(10, meff) + 1):
        al = pow(10, w, m)
        assert gcd(3 * al - 1, m) == 1 and gcd(3 * al + 2, m) == 1          # no collapse at any width
assert pow(3, -1, 37) == 25 and (-2 * 25) % 37 == 24 and {pow(10, w, 37) for w in range(3)} == {1, 10, 26} == {pow(26, k, 37) for k in range(3)}
assert pow(3, -1, 73) == 49 and (-2 * 49) % 73 == 48 and not {48, 49} & {pow(10, w, 73) for w in range(8)}
print("28 connections rerun and right; the closure never collapses on 37, 73, 111, 333, 999, 37^2, 2701 in base 10")
print("all assertions passed")
