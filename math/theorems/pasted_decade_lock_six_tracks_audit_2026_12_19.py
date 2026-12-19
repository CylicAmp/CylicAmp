# CLASS: AUDIT
"""
Audit of the pasted "six structural tracks" document (2026-12-19), every number recomputed.
Source as given: records/pasted_decade_lock_six_tracks_as_given_2026_12_19.md (labelled "document:", no other words).

THE PASTE'S OWN DEFINITIONS, AS IT GIVES THEM
  right-split  T_R(n) = floor(n/10) + (n mod 10)
  left-split   T_L(n) = d_lead + n_tail
  stream of a seed = the seed's digits repeated; two cuts are used:
    "triangular slicer"      lengths 1, 2, 3, ...   (tracks 2 and 6: 137 -> 1, 37, 137, 1371, 37137, ...)
    "137 partition lengths"  lengths 2, 3, 4, ...   (tracks 1, 4, 5: 137 -> 13, 713, 7137, 13713, ...)
  The paste does not say which cut each track uses; the numbers decide it (below), and every number is
  right under its own cut.
  EGOR V7.6 branch: n - 1 = 2^a 3^b u, gcd(u, 6) = 1, h = a + 2b, L(h) = 1 + floor(h/2); the component is
  the run of n -> (3n + 1)/4 while it stays whole.
  Bricks: bricks 1, 2, 3, ... ; start at brick 1 + d; cut into lengths m + 1 = 2, 3, 4, ...; each cut summed.

VERDICTS (right / wrong, with the number)
  1. Decade lock: exactly 9 two-digit xy with x + y = 10 -- right; T_R(xy) = 10 and T_R(1xy) = 20 for all 9 --
     right (T_R(1xy) = 10 + x + y). Factorizations 119 = 7*17, 128 = 2^7, 146 = 2*73, 155 = 5*31, 164 = 4*41,
     182 = 2*7*13; 137, 173, 191 prime -- right. Decade ladders kxy, k = 0..9: 19 -> 19 419 619 719 919;
     37 -> 37 137 337 937; 73 -> 73 173 373 673 773; 91 -> 191 491 691 991; 28 46 55 64 82 none -- right.
     Both xy and 1xy prime only for 37/137 and 73/173 -- right inside the nine. Over ALL two-digit xy there are 7:
     13/113, 31/131, 37/137, 67/167, 73/173, 79/179, 97/197 -- the triad's 167 and 197 are two of them.
     Roles: 719 = chunk 2 of the 197 stream under the 2,3,4 cut (19 | 719 | 7197) -- right; 28 and 55 are the
     n_min of the h = 6 and h = 7 components -- right; 64 = the positive root of sqrt(n) = 2 n^(1/3) (n^(1/6) = 2;
     n = 0 also solves) -- right; 12 + 34 = 46; 37*27 = 999; 73*137 = 10001; T_R(856) = 91 = 7*13 -- right.
  2. T_R / T_L table, all 7 rows (values, gaps 0 0 18 234 3420 23418 234234 = 9 * 0 0 2 26 380 2602 26026,
     residues 1 10 1 2 36 27 3 mod 37) -- right. The blank display formula re-derived:
         T_L - T_R of (137)^k || 1 = 371...371 - 137...137 = 234 * (10^(3k) - 1)/999 = 234 repeated k times;
     and T_L((137)^k || 1) = 1 + 371 repeated k times = k + 1 mod 37 (1000 = 1 and 371 = 1 mod 37) -- right,
     the linear climb. 1671 -> 504, 1971 -> 774, steps of 270 -- right: for 1ab1 the gap is 9(ab - 11) and ab
     steps by 30. Every gap is a multiple of 9 because T_R(n) and T_L(n) both keep n mod 9 (forced).
  3. Branch lock: 17 -> 13 -> 10, 113 -> 85 -> 64, 2193 -> 1645 -> 1234 (h = 4, u = 1, 7, 137),
     65 -> 49 -> 37 -> 28 (h = 6), 129 -> 97 -> 73 -> 55 (h = 7) -- right; L(4) = 3, L(6) = L(7) = 4 -- right;
     exits 5, 32 -> 1, 617 prime, 14 -> 7, 55 odd -- right. 1233 = 9*137, 5678 = 2*17*167 -- right.
     Why h is invariant: (3n + 1)/4 = 1 + 2^(a-2) 3^(b+1) u, so a drops by 2 and b rises by 1; the run stops at
     a = 1 or 0, so it visits every (a, b) with a + 2b = h: L(h) = 1 + floor(h/2) (forced). Each step is two
     steps of the Collatz shortcut T with parity word 1, 0 (the T of the EGOR Tao audit of today).
  4. 999 = 27*37, period of 1/37 = 3, 027 digit sum 9; 10001 = 73*137, periods of 1/73 and 1/137 = 8,
     01369863 and 00729927, digit sums 36 -- right (36 is forced: 10^4 = -1 makes the two halves add to 9999).
     Phase periods: the start of chunk k is k(k-1)/2, which repeats mod 3 with period 3 and mod 4 with period 8
     -- right. 41234123 = 7*19*31*73*137 and 7137137 = 7*73*13967 (13967 prime) -- right: these are the
     length-8 and length-7 chunks of the 2,3,4 cut. (Under the 1,2,3 slicer of track 6 they are 12341234 =
     2*73*137*617, still 0 mod 73 and 137 -- every 8-digit chunk of a period-4 stream is ABCD * 10001 -- and
     1371371, which is 66 mod 73.) 7137 = 13713 = 13713713 = 13 and 2341 = 12 mod 137, equal to the length-2
     chunks 13 and 12 -- right.
  5. Bricks: the blank closed form re-derived: the m-th cut (length m + 1) starts at brick 1 + d + (m-1)(m+2)/2,
         S(m) = (m + 1)(m(m + 2) + 2d)/2.
     3 | S(m) for every m >= 1 exactly when 3 | d -- right (m = 1 gives S = 3 + 2d). The 3x3 grids of digital
     roots for d = 0, 3, 6 are exactly 333/666/999, 936/369/693, 639/963/396 -- right. d = 3 and d = 6 are Latin
     squares on {3, 6, 9}; the d = 6 grid is the left-right mirror of the d = 3 grid -- right; d = 9 gives d = 0's
     grid again (S grows by 9(m + 1)) -- right.
  6. Chunks, primes (lengths 1..9) and T_R of all seven seeds -- right in every cell; 343 = 7^3, 91 = 7*13 -- right.

  Reply-level faults (a number changes): none.
  Wording kept here only: "only two pairs in base 10" is right inside the nine and not over all two-digit xy (7);
  "167 stays prime" -- 1671, 67167, 167167 between them are composite; T_L(137) = 1 is listed first in the climb
  but 137 is not of the form (137)^k || 1 (that family starts 1, 1371, 1371371 -> 1, 2, 3).

FORCED / CONTINGENT
  forced: the 9-element decade lock and T_R = 10, 20; every gap a multiple of 9; the 234-repeat gaps and the
  k + 1 climb; the 270 steps; h-invariance and L(h); 10001 | ABCDABCD; digit sums 36; 13713 = 13713713 = 13
  mod 137 (137*100 + 13, 137137*100 + 13); the brick closed form and the 3 | d rule; the mirror of the d = 3
  and d = 6 grids (a finite fact: S mod 9 has period 9 in m and in d, and the check covers every m mod 9).
  contingent (one residue in 73 or 137): 7137137 = 0 mod 73; 7137 = 13 mod 137 (7000 = 51*137 + 13);
  2341 = 12 mod 137 (2341 = 10*1234 - 9999 = 10*1 + 2, using 1234 = 9*137 + 1).

CONNECTIONS (asserted below: the file exists and holds the line)
  math/theorems/digits_137_and_7.py           block_137 == '00729927'
  math/theorems/connection_7518.py            10**4 + 1 == 73 * 137
  math/theorems/cipher_123_1234.py            1234 mod 37 = 13; trinity {3, 6, 9} -- the only digital roots of
                                              the brick sums when 3 | d
  math/theorems/theorem_325_rotation_walk_shapes_gf37.py   123 / 312 / 231, rotation abc -> cab: the d = 6
                                              grid rotates its rows the same way (639 -> 963 -> 396); the d = 3
                                              grid rotates the other way (936 -> 369 -> 693, abc -> bca)
  math/theorems/pasted_egor_tao_pettis_audit_2026_12_19.py  the shortcut map T: (3n + 1)/4 = T(T(n)) on the
                                              parity word 1, 0
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

from sympy import factorint, isprime, n_order

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "records" / "pasted_decade_lock_six_tracks_as_given_2026_12_19.md"
PASTE = SRC.read_text()


def TR(n):
    return n // 10 + n % 10


def TL(n):
    s = str(n)
    return int(s[0]) + (int(s[1:]) if len(s) > 1 else 0)


def cut(seed, lengths):
    s, out, i = str(seed), [], 0
    for L in lengths:
        out.append(int("".join(s[(i + j) % len(s)] for j in range(L))))
        i += L
    return out


def dr(n):
    return 0 if n == 0 else 1 + (n - 1) % 9


# ---------- the paste says what it says ----------
for line in ["| 19 | 119 (7 \\cdot 17) | No | 19, 419, 619, 719, 919 (5) | 719 = Chunk 2 of 197 stream |",
             "| 1371371 | 137138 | 371372 | 234234 (9 \\cdot 26026) | 3 |",
             "| (h = 4,\\; u = 137) | 3 | 2193 → 1645 → 1234 | 617 (prime) | 1234 - 1 = 3² × 137 |",
             "41234123 = 7 \\cdot 19 \\cdot 31 \\cdot \\mathbf{73} \\cdot \\mathbf{137}",
             "| 167 | 1, 67, 167, 1671, 67167 | 67, 167, 1671671, 67167167 | 1, 13, 23, 168, 6723 |",
             "  9  3  6                   6  3  9"]:
    assert line in PASTE, line

# ---------- track 1: decade lock ----------
LOCK = [n for n in range(10, 100) if n // 10 + n % 10 == 10]
assert LOCK == [19, 28, 37, 46, 55, 64, 73, 82, 91]
assert TR(1) == 1 and all(TR(n) == 10 and TR(100 + n) == 20 for n in LOCK)
FACT = {119: {7: 1, 17: 1}, 128: {2: 7}, 146: {2: 1, 73: 1}, 155: {5: 1, 31: 1}, 164: {2: 2, 41: 1},
        182: {2: 1, 7: 1, 13: 1}}
assert all(factorint(k) == v for k, v in FACT.items()) and all(isprime(p) for p in (137, 173, 191))
LADDER = {19: [19, 419, 619, 719, 919], 28: [], 37: [37, 137, 337, 937], 46: [], 55: [], 64: [],
          73: [73, 173, 373, 673, 773], 82: [], 91: [191, 491, 691, 991]}
assert {xy: [100 * k + xy for k in range(10) if isprime(100 * k + xy)] for xy in LOCK} == LADDER
BOTH = [(xy, 100 + xy) for xy in LOCK if isprime(xy) and isprime(100 + xy)]
assert BOTH == [(37, 137), (73, 173)]
ALL2 = [(xy, 100 + xy) for xy in range(10, 100) if isprime(xy) and isprime(100 + xy)]
assert ALL2 == [(13, 113), (31, 131), (37, 137), (67, 167), (73, 173), (79, 179), (97, 197)]
assert {167, 197} <= {b for _, b in ALL2}
assert cut(197, range(2, 5)) == [19, 719, 7197]          # 719 = chunk 2 of the 2,3,4 cut
assert cut(197, range(1, 4))[1] == 97                      # (chunk 2 of the 1,2,3 slicer is 97)
assert [n for n in range(0, 10 ** 4) if n ** 3 == 64 * n ** 2 and n > 0] == [64]  # sqrt(n) = 2 n^(1/3) <=> n^3 = 64 n^2
assert 12 + 34 == 46 and 37 * 27 == 999 and 73 * 137 == 10001 and TR(856) == 91 == 7 * 13
assert int(str(37)[::-1]) == 73 and int(str(28)[::-1]) == 82

# ---------- track 2: T_R and T_L ----------
ROWS = [(1, 1, 1, 0, 1), (37, 10, 10, 0, 10), (137, 20, 38, 18, 1), (1371, 138, 372, 234, 2),
        (37137, 3720, 7140, 3420, 36), (137137, 13720, 37138, 23418, 27), (1371371, 137138, 371372, 234234, 3)]
assert [r[0] for r in ROWS] == cut(137, range(1, 8))
for n, r, l, g, m in ROWS:
    assert TR(n) == r and TL(n) == l and l - r == g and l % 37 == m and g % 9 == 0
assert [g // 9 for *_, g, _ in ROWS] == [0, 0, 2, 26, 380, 2602, 26026]
for k in range(1, 30):
    n = int("137" * k + "1")
    assert TL(n) - TR(n) == 234 * (10 ** (3 * k) - 1) // 999 == int("234" * k)
    assert TL(n) % 37 == (k + 1) % 37
assert TL(1) % 37 == 1
GAPS = [TL(int(f"1{ab}1")) - TR(int(f"1{ab}1")) for ab in (37, 67, 97)]
assert GAPS == [234, 504, 774] and GAPS[1] - GAPS[0] == GAPS[2] - GAPS[1] == 270
assert all(TL(int(f"1{ab}1")) - TR(int(f"1{ab}1")) == 9 * (ab - 11) for ab in range(10, 100))
assert all(TR(n) % 9 == n % 9 == TL(n) % 9 for n in range(1, 200000))


# ---------- track 3: the EGOR V7.6 branch ----------
def branch(n):
    m, a, b = n - 1, 0, 0
    while m % 2 == 0:
        m, a = m // 2, a + 1
    while m % 3 == 0:
        m, b = m // 3, b + 1
    return a, b, m


def component(n):
    out = [n]
    while (3 * out[-1] + 1) % 4 == 0:
        out.append((3 * out[-1] + 1) // 4)
    return out


COMP = {(4, 1): [17, 13, 10], (4, 7): [113, 85, 64], (4, 137): [2193, 1645, 1234],
        (6, 1): [65, 49, 37, 28], (7, 1): [129, 97, 73, 55]}
for (h, u), c in COMP.items():
    assert c[0] == 1 + 2 ** h * u and component(c[0]) == c and len(c) == 1 + h // 2
    for x in c:
        a, b, uu = branch(x)
        assert a + 2 * b == h and uu == u
assert COMP[(4, 1)][-1] // 2 == 5 and isprime(5) and COMP[(4, 137)][-1] // 2 == 617 and isprime(617)
assert COMP[(4, 7)][-1] == 64 == 2 ** 6 and COMP[(6, 1)][-1] // 2 == 14 and 14 // 2 == 7 and COMP[(7, 1)][-1] % 2 == 1
assert 1234 - 1 == 9 * 137 == 3 ** 2 * 137 and factorint(5678) == {2: 1, 17: 1, 167: 1}
assert all(isprime(p) for p in (137, 167, 197, 97))
# invariance for every n: (3n+1)/4 keeps h and u; every start 1 + 2^h u runs through all floor(h/2)+1 classes
for n in range(2, 20000):
    a, b, u = branch(n)
    if a >= 2:
        assert branch((3 * n + 1) // 4) == (a - 2, b + 1, u)
    else:
        assert (3 * n + 1) % 4 != 0
for h in range(0, 15):
    for u in (1, 5, 7, 11, 137):
        assert len(component(1 + 2 ** h * u)) == 1 + h // 2


def Tc(n):  # Collatz shortcut, as in the EGOR Tao audit of 2026-12-19 (s = 1)
    return (3 * n + 1) // 2 if n & 1 else n // 2


for (h, u), c in COMP.items():
    for x, y in zip(c, c[1:]):
        assert x % 2 == 1 and Tc(x) % 2 == 0 and Tc(Tc(x)) == y

# ---------- track 4: 999 and 10001 ----------
assert 37 * 27 == 999 == 10 ** 3 - 1 and n_order(10, 37) == 3 and f"{10 ** 3 // 37:03d}" == "027"
assert sum(map(int, "027")) == 9
assert 73 * 137 == 10001 == 10 ** 4 + 1 and n_order(10, 73) == n_order(10, 137) == 8
B73, B137 = f"{(10 ** 8 - 1) // 73:08d}", f"{(10 ** 8 - 1) // 137:08d}"
assert (B73, B137) == ("01369863", "00729927") and sum(map(int, B73)) == sum(map(int, B137)) == 36
assert int(B73[:4]) + int(B73[4:]) == int(B137[:4]) + int(B137[4:]) == 9999
assert [k * (k - 1) // 2 % 3 for k in range(1, 7)] == [k * (k - 1) // 2 % 3 for k in range(4, 10)]
assert min(p for p in range(1, 20) if all((k * (k - 1) // 2) % 4 == ((k + p) * (k + p - 1) // 2) % 4
                                          for k in range(1, 40))) == 8
P137, P1234 = cut(137, range(2, 10)), cut(1234, range(2, 10))
assert P137 == [13, 713, 7137, 13713, 713713, 7137137, 13713713, 713713713]
assert P1234 == [12, 341, 2341, 23412, 341234, 1234123, 41234123, 412341234]
assert factorint(41234123) == {7: 1, 19: 1, 31: 1, 73: 1, 137: 1} and 41234123 == 4123 * 10001
assert factorint(7137137) == {7: 1, 73: 1, 13967: 1} and isprime(13967)
assert all(int(w * 2) % 10001 == 0 for w in ("1234", "2341", "3412", "4123"))
S1234, S137 = cut(1234, range(1, 10)), cut(137, range(1, 10))
assert S1234[7] == 12341234 and factorint(12341234) == {2: 1, 73: 1, 137: 1, 617: 1}
assert S137[6] == 1371371 and 1371371 % 73 == 66
assert P137[0] % 137 == P137[2] % 137 == P137[3] % 137 == P137[6 - 0] % 137 == 13
assert 13713713 % 137 == 13 and 2341 % 137 == 12 == P1234[0] % 137 and P1234[2] == 2341
assert 13713 == 137 * 100 + 13 and 13713713 == 137137 * 100 + 13 and 7000 == 51 * 137 + 13
assert 2341 == 10 * 1234 - 9999 and 1234 % 137 == 1 and (10 * 1 + 2) % 137 == 12

# ---------- track 5: bricks ----------
def brick_sums(d, M):
    out, start = [], 1 + d
    for m in range(1, M + 1):
        out.append(sum(range(start, start + m + 1)))
        start += m + 1
    return out


for d in range(0, 30):
    S = brick_sums(d, 60)
    assert S == [(m + 1) * (m * (m + 2) + 2 * d) // 2 for m in range(1, 61)]
    assert all(s % 3 == 0 for s in S) == (d % 3 == 0)
    assert S[0] == 3 + 2 * d
    assert [dr(s) for s in S[:9]] * 6 == [dr(s) for s in S[:54]]       # 9-term cycle
GRID = {d: [[dr(s) for s in brick_sums(d, 9)[3 * r:3 * r + 3]] for r in range(3)] for d in (0, 3, 6, 9)}
assert GRID[0] == [[3, 3, 3], [6, 6, 6], [9, 9, 9]]
assert GRID[3] == [[9, 3, 6], [3, 6, 9], [6, 9, 3]]
assert GRID[6] == [[6, 3, 9], [9, 6, 3], [3, 9, 6]]
assert GRID[9] == GRID[0]
for d in (3, 6):
    g = GRID[d]
    assert all(sorted(r) == [3, 6, 9] for r in g) and all(sorted(c) == [3, 6, 9] for c in zip(*g))
assert GRID[6] == [r[::-1] for r in GRID[3]]                          # left-right mirror
assert all(GRID[3][i + 1] == GRID[3][i][1:] + GRID[3][i][:1] for i in range(2))   # abc -> bca
assert all(GRID[6][i + 1] == GRID[6][i][-1:] + GRID[6][i][:-1] for i in range(2))  # abc -> cab
for d in range(0, 9):                                                  # period 9 in m and in d
    assert all((brick_sums(d, 40)[i] - brick_sums(d, 40)[i + 9]) % 9 == 0 for i in range(31))
    assert all((brick_sums(d, 40)[i] - brick_sums(d + 9, 40)[i]) % 9 == 0 for i in range(40))

# ---------- track 6: seven seeds, lengths 1..9 ----------
TABLE = {37: ([3, 73, 737, 3737, 37373], [3, 73], [3, 10, 80, 380, 3740]),
         73: ([7, 37, 373, 7373, 73737], [7, 37, 373], [7, 10, 40, 740, 7380]),
         137: ([1, 37, 137, 1371, 37137], [37, 137], [1, 10, 20, 138, 3720]),
         167: ([1, 67, 167, 1671, 67167], [67, 167, 1671671, 67167167], [1, 13, 23, 168, 6723]),
         197: ([1, 97, 197, 1971, 97197], [97, 197, 97197197], [1, 16, 26, 198, 9726]),
         1234: ([1, 23, 412, 3412, 34123], [23, 34123], [1, 5, 43, 343, 3415]),
         5678: ([5, 67, 856, 7856, 78567], [5, 67], [5, 13, 91, 791, 7863])}
for seed, (first5, primes, trs) in TABLE.items():
    c = cut(seed, range(1, 10))
    assert c[:5] == first5 and [x for x in c if isprime(x)] == primes and [TR(x) for x in first5] == trs
assert TR(3412) == 343 == 7 ** 3 and TR(856) == 91 == 7 * 13
assert not any(isprime(x) for x in cut(137, range(1, 10))[3:])
assert [x for x in cut(167, range(1, 10))[3:6] if isprime(x)] == []

# ---------- frameworks (records/gf37_audit_decade_lock_six_tracks_2026_12_19.txt) ----------
TWIN = [p for p in (19, 173, 191, 617, 167, 197, 13967, 34123, 1671671, 67167167, 97197197, 2341)
        if isprime(p) and (isprime(p - 2) or isprime(p + 2))]
assert TWIN == [19, 191, 617, 197, 2341]                    # (17,19) (191,193) (617,619) (197,199) (2339,2341)
SG = [p for p in (173, 191, 113, 617, 167, 197, 13967, 34123, 1671671, 67167167, 97197197) if isprime(2 * p + 1)]
assert SG == [173, 191, 113, 1671671] and 2 * 1671671 + 1 == 3343343 and not isprime(2 * 3343343 + 1)
SAFE = [q for q in (167, 197, 13967, 34123, 617, 1671671, 67167167, 97197197) if isprime((q - 1) // 2)]
assert SAFE == [167, 13967] and (167 - 1) // 2 == 83 and (13967 - 1) // 2 == 6983

# ---------- connections ----------
CONN = {"math/theorems/digits_137_and_7.py": "assert block_137 == '00729927'",
        "math/theorems/connection_7518.py": "assert 10**4 + 1 == 73 * 137",
        "math/theorems/cipher_123_1234.py": "TRINITY = {3, 6, 9}",
        "math/theorems/theorem_325_rotation_walk_shapes_gf37.py": "Right rotation abc -> cab",
        "math/theorems/pasted_egor_tao_pettis_audit_2026_12_19.py": "def T(n, s):"}
for f, line in CONN.items():
    assert line in (ROOT / f).read_text(), f
assert 1234 % 37 == 13

print("decade lock: 9 numbers, T_R 10 and 20 -- right; both prime inside the nine: 37/137, 73/173; over all xy: 7 pairs")
print("T_R/T_L: 7 rows right; gap of (137)^k||1 = 234 repeated k times, T_L = k+1 mod 37; 234 504 774 step 270")
print("branch: 5 components right, h = a + 2b invariant, L(h) = 1 + floor(h/2); each step = T(T(n)) on parity 1,0")
print("999 / 10001: periods 3 and 8, digit sums 9 and 36; 41234123 and 7137137 factor as given (2,3,4 cut)")
print("bricks: S(m) = (m+1)(m(m+2)+2d)/2; 3 | S for all m <=> 3 | d; grids 333/666/999, 936/369/693, 639/963/396")
print("seven seeds: chunks, primes and T_R right in every cell; 3412 -> 343 = 7^3, 856 -> 91 = 7*13")
print("frameworks: twins 19 191 617 197 2341; Sophie Germain 173 191 113 1671671 (-> 3343343); safe 167 13967")
print("faults that change a number: none")
