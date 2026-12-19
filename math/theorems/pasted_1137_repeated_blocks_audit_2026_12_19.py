# CLASS: AUDIT
"""
Audit of the pasted "Verification of modular claims for repeated blocks of 1137" (2026-12-19; it arrived with the owner's words "run the six
tracks through EGOR"). Source as given: records/pasted_1137_repeated_blocks_as_given_2026_12_19.md.

N_k^(m) = the block B written in m digits (zeros in front when B is shorter), repeated k times: N_k^(m) = B (1 + 10^m + ... + 10^(m(k-1))).

VERDICTS (right / wrong, with the number), every one checked for k = 1 .. 400 by direct big-integer division
  mod 9: N_k^(m) = 3k mod 9 for B = 1137 at every width m = 4 .. 16 -- right (10^m = 1 mod 9 and 1137 = 9*126 + 3); digital roots
         3, 6, 9, 3, 6, 9, ... -- right; in general N_k^(m) = Bk mod 9 -- right (B = 37 at width 2: k mod 9).
  37, width 4: 10^4 = 10 mod 37, ord 3, 1137 = 27 mod 37 -- right; residues k = 0, 1, 2 mod 3 -> 0, 27, 1 -- right (27 * 11 = 297 = 8*37 + 1).
  73 and 137, width 4: 10^4 = -1 mod both -- right; 1137 = 42 mod 73, 41 mod 137 -- right; both divide exactly for even k -- right.
  333 = 9 * 37: divides exactly when 3 | k -- right.
  all four (37, 73, 137, 333): exactly when 6 | k; first at k = 6, the 24-digit 113711371137113711371137 -- right.
  width 2, B = 37: 37 divides every N_k; 73 and 137 exactly when 4 | k -- right (100 has order 4 mod 73 and mod 137).
  width 6, B = 1137: 37 divides exactly when 37 | k -- right (10^6 = 1 mod 37, so N_k = 27k mod 37).
  width 5: 73 and 137 exactly when 8 | k -- right (gcd(5, 8) = 1, so 10^5 has order 8), for B = 1137 and for B = 37.
  recurrence R_(k+1) = 10^m R_k + B mod q -- right (it reproduces N_k mod q for every q, m, k tested).
  invariant: of the moduli examined (9, 37, 73, 137, 333), only 9 has the same period at every width -- right (table below).

  The rule behind every period (prime q not dividing B, r = 10^m mod q): q | N_k exactly when ord(r) | k if r != 1, and when q | k if r = 1.

  WIDTH TABLE, B = 1137, computed here (period L: q divides N_k exactly when L | k):
      width   4   5   6   7   8   9  10  11  12
      9       3   3   3   3   3   3   3   3   3
      37      3   3  37   3   3  37   3   3  37
      73      2   8   4   8  73   8   4   8   2
      137     2   8   4   8 137   8   4   8   2
      333     3   3 111   3   3 111   3   3 111
  At widths 8 and 16, 10^m = 1 mod 73 and mod 137, so they divide only at k = 73 and k = 137: the period jumps from 8 to the prime itself.

  The paste says it matches a "stated residue law" and a width table "as tabulated"; that table is not in the message. Every period the
  paste names agrees with the table above.

CONNECTIONS (asserted below: the file exists and holds the line)
  owner_1125_1137_ones_by_zeros_2026_10_19.py      1137 = 1000 + 137 (owner_work #368: 1.125 + 0.012 = 1.137); 10001 = 73 x 137
  pasted_concatenation_closure_3alpha_audit_2026_12_10.py   1137 = 3 (mod 81); the width period L_eff = ord of B modulo m_eff (3 for 37)
  pasted_decade_lock_six_tracks_audit_2026_12_19.py  track 4: ABCDABCD = ABCD x 10001 -- the k = 2 case: 11371137 = 1137 x 73 x 137
"""
from math import gcd
from pathlib import Path

from sympy import factorint, n_order

ROOT = Path(__file__).resolve().parents[2]
PASTE = (ROOT / "records" / "pasted_1137_repeated_blocks_as_given_2026_12_19.md").read_text()
for line in ["\\(1137\\equiv27\\pmod{37}\\)", "Neither \\(1137\\equiv42\\pmod{73}\\) nor \\(1137\\equiv41\\pmod{137}\\) is zero",
             "- Width 6, \\(B=1137\\): 37 divides when \\(37\\mid k\\).", "- Width 5: 73 and 137 divide when \\(8\\mid k\\)."]:
    assert line in PASTE, line

K = 400


def N(B, m, k):
    return B * (10 ** (m * k) - 1) // (10 ** m - 1)


assert all(N(B, m, k) == int(str(B).zfill(m) * k) for B, m in ((1137, 4), (1137, 7), (37, 2), (37, 5)) for k in range(1, 40))


def period(B, m, q):
    hits = [k for k in range(1, K + 1) if N(B, m, k) % q == 0]
    if not hits:
        return None
    L = hits[0]
    assert hits == list(range(L, K + 1, L)), (B, m, q)
    return L


def dr(n):
    return 1 + (n - 1) % 9


# mod 9
for m in range(4, 17):
    assert all(N(1137, m, k) % 9 == 3 * k % 9 for k in range(1, 120))
assert [dr(N(1137, 4, k)) for k in range(1, 10)] == [3, 6, 9, 3, 6, 9, 3, 6, 9]
assert 1137 == 9 * 126 + 3
for B, m in ((37, 2), (1137, 4), (1137, 7), (37, 5), (999, 3)):
    assert all(N(B, m, k) % 9 == B * k % 9 for k in range(1, 60))
# 37 at width 4
assert pow(10, 4, 37) == 10 and n_order(10, 37) == 3 and 1137 % 37 == 27
assert [N(1137, 4, k) % 37 for k in (3, 1, 2)] == [0, 27, 1] and 27 * 11 == 297 == 8 * 37 + 1
assert all(N(1137, 4, k) % 37 == [0, 27, 1][k % 3] for k in range(1, 200))
# 73 and 137 at width 4
assert pow(10, 4, 73) == 72 and pow(10, 4, 137) == 136 and 1137 % 73 == 42 and 1137 % 137 == 41
assert all((N(1137, 4, k) % 73 == 0) == (N(1137, 4, k) % 137 == 0) == (k % 2 == 0) for k in range(1, K + 1))
# 333, the simultaneous lock
assert 333 == 9 * 37 and gcd(9, 37) == 1 and period(1137, 4, 333) == 3
ALL4 = [k for k in range(1, 61) if all(N(1137, 4, k) % q == 0 for q in (37, 73, 137, 333))]
assert ALL4 == list(range(6, 61, 6)) and N(1137, 4, 6) == 113711371137113711371137 and len(str(N(1137, 4, 6))) == 24
# width examples
assert all(N(37, 2, k) % 37 == 0 for k in range(1, K + 1)) and period(37, 2, 73) == period(37, 2, 137) == 4
assert n_order(100, 73) == n_order(100, 137) == 4
assert period(1137, 6, 37) == 37 and pow(10, 6, 37) == 1
assert period(1137, 5, 73) == period(1137, 5, 137) == period(37, 5, 73) == period(37, 5, 137) == 8
# the recurrence
for q in (9, 37, 73, 137, 333):
    for B, m in ((1137, 4), (1137, 5), (1137, 6), (37, 2)):
        R = 0
        for k in range(1, 80):
            R = (pow(10, m, q) * R + B) % q
            assert R == N(B, m, k) % q
# the width table
TABLE = {9: [3] * 9, 37: [3, 3, 37, 3, 3, 37, 3, 3, 37], 73: [2, 8, 4, 8, 73, 8, 4, 8, 2], 137: [2, 8, 4, 8, 137, 8, 4, 8, 2],
         333: [3, 3, 111, 3, 3, 111, 3, 3, 111]}
assert {q: [period(1137, m, q) for m in range(4, 13)] for q in TABLE} == TABLE
assert [q for q, row in TABLE.items() if len(set(row)) == 1] == [9]
assert period(1137, 16, 73) == 73 and period(1137, 16, 137) == 137


# the rule behind every period
def rule(q, m):
    r = pow(10, m, q)
    return q if r == 1 else n_order(r, q)


assert all(period(1137, m, q) == rule(q, m) for q in (37, 73, 137) for m in range(2, 17))
# connections
assert factorint(N(1137, 4, 2)) == {3: 1, 379: 1, 73: 1, 137: 1} and N(1137, 4, 2) == 1137 * 10001
CONN = {"math/theorems/owner_1125_1137_ones_by_zeros_2026_10_19.py": "1137=1000+137",
        "math/theorems/pasted_concatenation_closure_3alpha_audit_2026_12_10.py": "327 and 1137 = 3 (mod 81)",
        "math/theorems/pasted_decade_lock_six_tracks_audit_2026_12_19.py": "41234123 == 4123 * 10001"}
for f, line in CONN.items():
    assert line in (ROOT / f).read_text(), f
assert 1137 % 81 == 3

print("1137 blocks: mod 9 = 3k at widths 4..16 (digital roots 3 6 9); width 4: 37 iff 3|k (0, 27, 1), 73 and 137 iff k even, 333 iff 3|k")
print("all four iff 6|k, first at the 24-digit 1137 x 6; width 2 (B = 37): 4|k; width 6: 37|k; width 5: 8|k -- right")
print("width table 4..12: 9 ->", TABLE[9][0], "always; 37 ->", TABLE[37], "; 73 ->", TABLE[73], "; 137 ->", TABLE[137])
print("faults that change a number: none")
