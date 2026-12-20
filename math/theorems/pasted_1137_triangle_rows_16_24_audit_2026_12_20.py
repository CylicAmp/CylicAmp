# CLASS: AUDIT
"""
Audit of the pasted document "Completing the 15-row 1137 triangle down to Row 24" (2026-12-20; it arrived with the owner's words
"run the V29 modules through EGOR"). Source as given: records/pasted_1137_triangle_rows_16_24_as_given_2026_12_20.md.

THE TRIANGLE, as the paste's rows fix it: the stream 1137 1137 1137 ... is written into rows of 1, 2, 3, ... digits, each row continuing
where the last one stopped (row n starts at stream position T_(n-1) = (n-1)n/2, phase T_(n-1) mod 4). Rows 1-3 are 1 / 13 / 711 and
row 15 is 137113711371137, as the paste shows. The SHIFTED triangle is the same through row 14; row 15 starts one digit later
(371137113711371) and every later row continues from there. Both triangles were rebuilt here and every row 15 .. 24 of the paste's
table is the rebuilt row, digit for digit.

VERDICTS (right / wrong, with the number)
  table, rows 15 .. 24: all 20 strings, all 20 digital roots and every residue named -- right:
      pure  15: dr 2, 51 mod 73, 41 mod 137        shifted 15: dr 2, 1 mod 37
      pure  16: dr 3, 0 mod 30003                   shifted 16: dr 3, 0 mod 30003
      pure  17: dr 4, 1 mod 73, 1 mod 137           shifted 17: dr 4, 1 mod 73, 1 mod 137
      pure  18: dr 7, 13 mod 73, 13 mod 137         shifted 18: dr 4, 37 mod 73, 37 mod 137
      pure  19: dr 3, 54 mod 73, 26 mod 137         shifted 19: dr 8, 113 mod 137
      pure  20: dr 6, 61 mod 73, 12 mod 137         shifted 20: dr 6, 32 mod 73, 126 mod 137
      pure  21: dr 9, 29 mod 37, 29 mod 73          shifted 21: dr 4, 35 mod 37, 35 mod 73
      pure  22: dr 5, 59 mod 73, 67 mod 137         shifted 22: dr 8, 0 mod 37, 1 mod 137
      pure  23: dr 8, 11 mod 37, 233 mod 333        shifted 23: dr 8, 11 mod 37, 51 mod 73, 41 mod 137, 233 mod 333
      pure  24: dr 9, 0 mod 303,060,303             shifted 24: dr 9, 0 mod 303,060,303
    The shifted row-15 cell "2 / 7 | R15" carries a 7 with no label (one cell more than the header); it is not a checkable claim.
  row 15: shifted - pure = 234023402340234 = 234 x 1000100010001 (R_4 = 1 + 10^4 + 10^8 + 10^12) -- right.
  row 23: shifted - pure = 23402340234023402340234 = 234 x R_6, R_6 = 1 + 10^4 + ... + 10^20 = 100010001000100010001 -- right;
    R_6 = 3 * 7 * 13 * 37 * 73 * 137 * 9901 * 99990001 -- right (= (10^24 - 1)/(10^4 - 1)). 234 R_6 is divisible by 9, 37, 73, 137, 333
    and by 303,060,303, so the two row-23 strings agree mod all of them (both 212,142,212 mod 303,060,303) -- right.
  303,060,303 = 3^2 * 7 * 13 * 37 * 73 * 137 = 3 * 10101 * 10001 -- right.
  row 24: pure = 1137 R_6 = 379 * (303,060,303 * 9901 * 99990001), shifted = 1371 R_6 = 457 * (the same frame); both 666 mod 999;
    1137 = 3 * 379, 1371 = 3 * 457, 379 and 457 prime -- right.
  sums of all 24 rows: pure 134,951,968,016,186,346,828,522 (dr 9, 0 mod 6, 1 mod 73, 27 mod 137); shifted
    176,148,568,484,233,151,508,990 (dr 9, 0 mod 6, 0 mod 10) -- right.
  "the full 24-row digital-root cycle": the row digital roots repeat with smallest period 24 (rows 1 .. 400 checked) -- right
    (row phase T_(n-1) mod 4 has period 8, 3n mod 9 period 3; lcm 24).
  shells (shell 1 = the perimeter, 3N - 3 cells; peeling a size-N triangle leaves a size N - 3 one):
      15 rows: 120 cells, sum 360; perimeter 42 (35.0 %), sum 126; interior 78 (65.0 %), sum 234; core 1 / 13 / 711 (sum 14) -- right.
      pure 20: 210 = 52 * 4 + 2, sum 626 (dr 5); perimeter 57 (27.14 %), sum 169 = 13^2; shell 2: 48 cells, sum 144 = 12^2;
               interior 153 (72.86 %), sum 457 (prime, dr 7); core (3 cells) 1 / 13 (sum 5) -- right.
      pure 24: 300 = 75 * 4, sum 900 = 30^2; perimeter 69 (23.00 %), sum 207 = 23 * 9; interior 231 (77.00 %), sum 693 = 77 * 9;
               shell 6: 24 cells, sum 72; core (6 cells) 1 / 71 / 711 (sum 18); 207/69 = 72/24 = 18/6 = 3 exactly -- right.
      shifted 24: 300, sum 900; perimeter 69, sum 203 (dr 5); interior 231, sum 697 (dr 4); core 1 / 11 / 113 (sum 8) -- right.
    The 15-row core 1 / 13 / 711 and the 20-row core 1 / 13 sit in the middle of the triangle (rows 9-11 and 13-14), and their digits
    are those of rows 1-3 and 1-2 -- right.
  S(10) = 693 for Brick 4: the six-tracks brick sum S(m) = (m + 1)(m(m + 2) + 2d)/2 with d = 3, m = 10: 11 * 126 / 2 = 693 -- right.
  diamonds: 29 rows (1 -> 15 -> 1): 2 * 120 - 15 = 225 = 15^2 cells; 2 * 360 - 47 = 673, prime (row 15's digit sum is 47);
    678 - 5 = 673; 73, 173, 373, 673, 773 are the primes ending in 73 below 1000 -- right.
    30 rows (1 -> 15 | 15 -> 1): 240 = 60 * 4 cells, 720 = 6! = 80 * 9 -- right.
  Faults that change a number: none.

CONNECTIONS (asserted below: the file exists and holds the line)
  pasted_1137_repeated_blocks_audit_2026_12_19.py   N_k = 1137 repeated k times; all of 37, 73, 137, 333 divide exactly when 6 | k,
                                                    first at k = 6, the 24-digit 113711371137113711371137 -- the pure row 24 here.
  pasted_decade_lock_six_tracks_audit_2026_12_19.py  S(m) = (m + 1)(m(m + 2) + 2d)/2 (S(10) = 693 at d = 3); the 73 decade primes.
"""
from pathlib import Path

from sympy import factorint, isprime

ROOT = Path(__file__).resolve().parents[2]
PASTE = (ROOT / "records" / "pasted_1137_triangle_rows_16_24_as_given_2026_12_20.md").read_text(encoding="utf-8")
SEED = "1137"


def dr(n):
    return 1 + (n - 1) % 9


def triangle(n_rows, shift_at=None):
    rows, pos = [], 0
    for n in range(1, n_rows + 1):
        if n == shift_at:
            pos += 1
        rows.append("".join(SEED[(pos + i) % 4] for i in range(n)))
        pos += n
    return rows


P, H = triangle(24), triangle(24, shift_at=15)
assert P[:3] == ["1", "13", "711"] and P[14] == "137113711371137" and H[14] == "371137113711371"
assert P[:14] == H[:14]

# ---------- the table ----------
CLAIM = {  # row: (pure dr, {q: residue}, shifted dr, {q: residue})
    15: (2, {73: 51, 137: 41}, 2, {37: 1}),
    16: (3, {30003: 0}, 3, {30003: 0}),
    17: (4, {73: 1, 137: 1}, 4, {73: 1, 137: 1}),
    18: (7, {73: 13, 137: 13}, 4, {73: 37, 137: 37}),
    19: (3, {73: 54, 137: 26}, 8, {137: 113}),
    20: (6, {73: 61, 137: 12}, 6, {73: 32, 137: 126}),
    21: (9, {37: 29, 73: 29}, 4, {37: 35, 73: 35}),
    22: (5, {73: 59, 137: 67}, 8, {37: 0, 137: 1}),
    23: (8, {37: 11, 333: 233}, 8, {37: 11, 73: 51, 137: 41, 333: 233}),
    24: (9, {303060303: 0}, 9, {303060303: 0}),
}
for n, (dp, rp, dh, rh) in CLAIM.items():
    p, h = P[n - 1], H[n - 1]
    assert f"| {n} | {p} | {dp} / " in PASTE and f"| {h} | {dh} / " in PASTE, n
    assert dr(int(p)) == dp and dr(int(h)) == dh, n
    assert all(int(p) % q == r for q, r in rp.items()) and all(int(h) % q == r for q, r in rh.items()), n
assert "| 371137113711371 | 2 / 7 | R15; m37=1 |" in PASTE                    # the unlabelled 7
assert P[15] == SEED * 4 and H[15] == "1371" * 4 and 30003 == 3 * 73 * 137

# ---------- the cross-stream locks ----------
R4 = sum(10 ** (4 * j) for j in range(4))
R6 = sum(10 ** (4 * j) for j in range(6))
assert R4 == 1000100010001 and R6 == 100010001000100010001 == (10 ** 24 - 1) // (10 ** 4 - 1)
assert int(H[14]) - int(P[14]) == 234023402340234 == 234 * R4
assert int(H[22]) - int(P[22]) == 23402340234023402340234 == 234 * R6
assert R6 == 3 * 7 * 13 * 37 * 73 * 137 * 9901 * 99990001
F = 303060303
assert factorint(F) == {3: 2, 7: 1, 13: 1, 37: 1, 73: 1, 137: 1} and F == 3 * 10101 * 10001
for q in (9, 37, 73, 137, 333, F):
    assert 234 * R6 % q == 0 and int(P[22]) % q == int(H[22]) % q
assert int(P[22]) % F == int(H[22]) % F == 212142212
assert int(P[23]) == 1137 * R6 == 379 * (F * 9901 * 99990001) and int(H[23]) == 1371 * R6 == 457 * (F * 9901 * 99990001)
assert int(P[23]) % 999 == int(H[23]) % 999 == 666
assert 1137 == 3 * 379 and 1371 == 3 * 457 and isprime(379) and isprime(457)
SP, SH = sum(int(r) for r in P), sum(int(r) for r in H)
assert SP == 134951968016186346828522 and (dr(SP), SP % 6, SP % 73, SP % 137) == (9, 0, 1, 27)
assert SH == 176148568484233151508990 and (dr(SH), SH % 6, SH % 10) == (9, 0, 0)
for s in ("134,951,968,016,186,346,828,522", "176,148,568,484,233,151,508,990"):
    assert s in PASTE

# ---------- the 24-row digital-root cycle ----------
BIG = triangle(424)
DRS = [dr(int(r)) for r in BIG]
period = next(L for L in range(1, 200) if all(DRS[i] == DRS[i + L] for i in range(400)))
assert period == 24


# ---------- shells ----------
def shells(rows):
    N = len(rows)
    out, k = [], 0
    while N - 3 * k > 0:
        sub = {(r, c) for r in range(2 * k + 1, N - k + 1) for c in range(k + 1, r - k + 1)}
        inner = {(r, c) for r in range(2 * k + 3, N - k) for c in range(k + 2, r - k)}
        shell = sub - inner
        out.append((N - 3 * k, len(shell), sum(int(rows[r - 1][c - 1]) for r, c in shell), sorted(shell)))
        k += 1
    return out


def core_rows(shell):
    rows = {}
    for r, c in shell[3]:
        rows.setdefault(r, []).append(c)
    return sorted(rows)


TRI = {"15": P[:15], "20": P[:20], "24": P, "24s": H}
SH_ = {k: shells(v) for k, v in TRI.items()}
for k, v in TRI.items():
    assert sum(len(r) for r in v) == sum(c for _, c, _, _ in SH_[k])          # the shells partition the triangle
TOT = {k: (sum(len(r) for r in v), sum(int(d) for r in v for d in r)) for k, v in TRI.items()}
assert TOT == {"15": (120, 360), "20": (210, 626), "24": (300, 900), "24s": (300, 900)}
assert 210 == 52 * 4 + 2 and 300 == 75 * 4 and 900 == 30 ** 2 and dr(626) == 5
PER = {k: SH_[k][0][1:3] for k in TRI}
assert PER == {"15": (42, 126), "20": (57, 169), "24": (69, 207), "24s": (69, 203)}
assert all(PER[k][0] == 3 * len(TRI[k]) - 3 for k in TRI)
INT = {k: (TOT[k][0] - PER[k][0], TOT[k][1] - PER[k][1]) for k in TRI}
assert INT == {"15": (78, 234), "20": (153, 457), "24": (231, 693), "24s": (231, 697)}
assert [round(100 * c / TOT[k][0], 2) for k, (c, _) in INT.items()] == [65.0, 72.86, 77.0, 77.0]
assert [round(100 * c / TOT[k][0], 2) for k, (c, _) in PER.items()] == [35.0, 27.14, 23.0, 23.0]
assert 169 == 13 ** 2 and isprime(457) and dr(457) == 7 and 207 == 23 * 9 and 693 == 77 * 9 and dr(203) == 5 and dr(697) == 4
assert SH_["20"][1][1:3] == (48, 144) and 144 == 12 ** 2
assert SH_["24"][5][1:3] == (24, 72) and SH_["24"][-1][1:3] == (6, 18)
assert 207 * 24 == 72 * 69 and 18 * 69 == 207 * 6                               # means 3, 3, 3
CORE = {k: ["".join(TRI[k][r - 1][c - 1] for rr, c in SH_[k][-1][3] if rr == r) for r in sorted({r for r, _ in SH_[k][-1][3]})]
        for k in TRI}
assert CORE == {"15": ["1", "13", "711"], "20": ["1", "13"], "24": ["1", "71", "711"], "24s": ["1", "11", "113"]}
assert [sum(int(d) for d in "".join(v)) for v in CORE.values()] == [14, 5, 18, 8]
assert sorted({r for r, _ in SH_["15"][-1][3]}) == [9, 10, 11] and sorted({r for r, _ in SH_["20"][-1][3]}) == [13, 14]
assert CORE["15"] == P[:3] and CORE["20"] == P[:2]                              # middle of the triangle = its apex rows

# ---------- S(10) = 693 (six tracks, Brick 4) ----------
SIX = (ROOT / "math" / "theorems" / "pasted_decade_lock_six_tracks_audit_2026_12_19.py").read_text(encoding="utf-8")
assert "S(m) = (m + 1)(m(m + 2) + 2d)/2." in SIX


def S(m, d):
    return (m + 1) * (m * (m + 2) + 2 * d) // 2


bricks = list(range(1, 200))
assert S(10, 3) == 693 == sum(bricks[3 + (10 - 1) * (10 + 2) // 2: 3 + (10 - 1) * (10 + 2) // 2 + 11])

# ---------- diamonds ----------
row15 = sum(int(d) for d in P[14])
assert row15 == 47 and 2 * 120 - 15 == 225 == 15 ** 2 and 2 * 360 - row15 == 673 and isprime(673) and 678 - 5 == 673
assert [p for p in range(73, 1000, 100) if isprime(p)] == [73, 173, 373, 673, 773]
assert 2 * 120 == 240 == 60 * 4 and 2 * 360 == 720 == 6 * 5 * 4 * 3 * 2 * 1 == 80 * 9

# ---------- connections ----------
BLK = (ROOT / "math" / "theorems" / "pasted_1137_repeated_blocks_audit_2026_12_19.py").read_text(encoding="utf-8")
assert "first at k = 6, the 24-digit 113711371137113711371137" in BLK and P[23] == "113711371137113711371137"

print("1137 triangle rows 15 .. 24: 20 rows, 20 digital roots, every lock right; row 23 differs by 234 R_6, row 24 = 379 / 457 x the "
      "303,060,303 * 9901 * 99990001 frame; sums 134,951,968,016,186,346,828,522 and 176,148,568,484,233,151,508,990; dr period 24; "
      "shells 126/234, 169/144/457, 207/693, 203/697; cores 1/13/711, 1/13, 1/71/711, 1/11/113; diamonds 225, 673, 240, 720")
