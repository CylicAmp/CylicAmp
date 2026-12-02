# CLASS: AUDIT
"""
The owner's Running Ledger t387-t985 (kept in another tool), stored as given in records/RUNNING_LEDGER_t387_t985_as_given.md
and merged into records/HANDOFF_UNIFIED_2026_12_02.md (Section 22, Appendix D). Re-run here 2026-12-02.

RIGHT (re-run below): t441 statements 3, 4, 9, 10 (the rule and its counts: 1,223 twin centres below 100,000, 619 / 604 by
12, roots 401 / 419 / 403; clean N to 2,000 exactly "N even, N - 1 not prime"); the 3 x 3 grid counts (504 placements;
rows 1 hit 342 times and 3 hits 162; columns 108 / 324 / 72; G-sum roots 10 and 9 times; 16 D4 classes by Burnside;
the 12 spiral turns use exactly the pairings #3, #7, #15); t388's root formula; t395 (Pisano(37) = 76 = L9); t407;
t425 (11111 = 41 x 271); t440 (1089k reversal, 9801 and 8712, 3960/1089 = 40/11, 12/21 = 3 x Lucas, period 8);
t442 (168, 78,498, 8,169 twins, max gap 114, mod 6 split 39,231 / 39,265); t443 (2,788 / 2,651 / 2,729); t444 (Gauss
fold 33 / 35 / 34); t445 (differences at all seven cutoffs to 10^8: 3-6 = -3, 11, 18, 137, 1, 15, 458; 3-9 = 720 at
10^8); t446; t447 (2,651); t448 (8 of 25, 35 of 168; gaps 6:13,549, 2:8,169, 4:8,143, 12:8,005); t449; t456; t457 (6 and 7
columns; none clean to 600); t459 (B 6 / 26 / 144 / 813; C 4,788 / 4,803 / 1); t460 (9591 = 3 x 23 x 139; the gap list
to 10^7 and 1,807 lead changes); t464 (seed counts 1..9, 9..1); t465 (255 creases, 128 mountains, MMVMMVVMMMVVMVV,
511 = 7 x 73); t475 (196883 = 47 x 59 x 71; |Co0| = 8,315,553,613,086,720,000); t985 (136279841 is an emirp: 9).

FAULTS (each changes a value):
  1. t442 "cousin: 8,143": pairs p, p + 4 both prime up to 10^6 number 8,144; 8,143 counts consecutive primes 4 apart,
     which leaves out (3, 7) (t448's "4 (8,143)" for consecutive gaps is right).
  2. Statement 10 / t441 "no odd N qualifies up to 200": N = 1 is collision-free (its only number, 1, is not prime) and is
     the only odd one.
  3. t459 B "collisions are primes 6 apart": the first column (2, 5, 8) pairs 2 and 5, which are 3 apart.
  4. Grid, spiral finding 1, the reason given ("each row holds two ring cells next to each other"): the middle row's cells
     are ring steps 2 and 5, opposite on the ring. The finding is right; what forces it is that each row's two steps differ
     by an odd number (1, 3, 1), so one cell is 1 by 3 and the other 2 by 3.

LABEL NOTE: the ledger sorts twin pairs by the root of the pair sum, the repo's twin files by the root of the midpoint
(math/lemmas/twin_prime_dr_pair.py, math/theorems/twin_midpoint_dr_axis.py, 2026-10-06); 3 and 6 swap, so the ledger's
"root 3: 2,788" is the repo's "midpoint root 6: 2,788". Same counts.

FALSIFICATION: any assertion failing.
"""
from itertools import combinations, permutations

import numpy as np
from sympy import factorint, isprime, primepi

dr = lambda n: 1 + (n - 1) % 9
N = 10 ** 8
S = np.ones(N + 1, dtype=bool)
S[:2] = False
for p in range(2, int(N ** .5) + 1):
    if S[p]:
        S[p * p::p] = False
P = np.nonzero(S)[0]

# t441 statements
assert all([int(d) for d in str(1089 * k)] == [k, k - 1, 9 - k, 10 - k] and int(str(1089 * k)[::-1]) == 1089 * (10 - k)
           for k in range(1, 10))
seq = [12, 21]
while len(seq) < 40:
    seq.append(seq[-1] + seq[-2])
luc = [2, 1]
while len(luc) < 45:
    luc.append(luc[-1] + luc[-2])
assert all(seq[i] == 3 * luc[i + 3] for i in range(40)) and [dr(x) for x in seq[:8]] == [dr(x) for x in seq[8:16]]
assert {dr(x) for x in seq} <= {3, 6, 9}
lows = P[:-1][np.diff(P) == 2]
c = lows + 1
c5 = c[(c > 4) & (c + 1 < 100000)]
assert (len(c5), int((c5 % 12 == 0).sum()), int((c5 % 12 == 6).sum())) == (1223, 619, 604)
assert [sum(1 for x in c5 if dr(int(x)) == r) for r in (3, 6, 9)] == [401, 419, 403]
clean = lambda n: not any(S[k] and S[n + 1 - k] for k in range(1, n + 1))
assert all(clean(n) == (n == 2 or (n % 2 == 0 and not S[n - 1])) for n in range(2, 2001))
assert [n for n in range(1, 201) if clean(n) and n % 2] == [1]                                        # fault 2

# 3 x 3 grid
G = [1, 2, 3, 4, 5, 6, 7, 8, 9]
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
rows_hits, col_hits = {}, {}
for cells in combinations(range(9), 3):
    for order in permutations((3, 6, 9)):
        g, rest, it = [0] * 9, iter((1, 2, 4, 5, 7, 8)), iter(order)
        for i in range(9):
            g[i] = next(it) if i in cells else next(rest)
        rh = sum(dr(sum(g[i] for i in L)) in (3, 6, 9) for L in LINES[:3])
        ch = sum(dr(sum(g[i] for i in L)) in (3, 6, 9) for L in LINES[3:6])
        rows_hits[rh] = rows_hits.get(rh, 0) + 1
        col_hits[ch] = col_hits.get(ch, 0) + 1
assert rows_hits == {1: 342, 3: 162} and col_hits == {0: 108, 1: 324, 3: 72}
roots = {}
for cells in combinations(range(9), 3):
    r = dr(sum(G[i] for i in cells))
    roots[r] = roots.get(r, 0) + 1
assert roots == {1: 9, 2: 9, 3: 10, 4: 9, 5: 9, 6: 10, 7: 9, 8: 9, 9: 10}
assert (84 + 0 + 4 + 0 + 10 + 10 + 10 + 10) // 8 == 16 and 2 * 2 + 8 * 4 + 6 * 8 == 84
# spiral: ring cells r1c1 r1c2 r2c2 r3c2 r3c1 r2c1 = indices 0, 1, 4, 7, 6, 3 hold 1, 5, 4, 8, 7, 2 in grid 153/246/789
ring_idx, ring_val = [0, 1, 4, 7, 6, 3], [1, 5, 4, 8, 7, 2]
pairs_seen = set()
for direction in (1, -1):
    for k in range(6):
        g = [1, 5, 3, 2, 4, 6, 7, 8, 9]
        for j, idx in enumerate(ring_idx):
            g[idx] = ring_val[(j - k) % 6] if direction == 1 else ring_val[(-j - k) % 6]
        assert sorted(dr(sum(g[3 * r:3 * r + 3])) for r in range(3)) == [3, 6, 9] and g[2] + g[5] + g[8] == 18
        pairs_seen.add(frozenset(frozenset(x for x in g[3 * r:3 * r + 3] if x not in (3, 6, 9)) for r in range(3)))
assert pairs_seen == {frozenset({frozenset({1, 2}), frozenset({4, 8}), frozenset({5, 7})}),
                      frozenset({frozenset({1, 5}), frozenset({2, 4}), frozenset({7, 8})}),
                      frozenset({frozenset({1, 8}), frozenset({2, 7}), frozenset({4, 5})})}         # #3, #7, #15
step = {idx: j for j, idx in enumerate(ring_idx)}
assert abs(step[0] - step[1]) == 1 and abs(step[7] - step[6]) == 1                               # rows 1 and 3 neighbours
assert abs(step[4] - step[3]) == 3                                                                     # fault 4: row 2 opposite

# rows
assert all((dr(30 * k + 11), dr(30 * k + 13), dr(30 * k + 17), dr(30 * k + 19)) ==
           tuple(dr(x) for x in (3 * k + 2, 3 * k + 4, 3 * k + 8, 3 * k + 1)) for k in range(1, 200))
a, b, k = 0, 1, 0
while True:
    a, b, k = b, (a + b) % 37, k + 1
    if (a, b) == (0, 1):
        break
assert k == 76 == luc[9] and factorint(11111) == {41: 1, 271: 1}
assert [dr(2 + 5 * i) for i in range(9)] == [2, 7, 3, 8, 4, 9, 5, 1, 6]
assert [n for n in range(1000, 10000) if any(n == m * int(str(n)[::-1]) for m in range(2, 10))] == [8712, 9801]
lim = 10 ** 6
Pm = P[P <= lim]
assert (int(primepi(1000)), len(Pm), int((np.diff(Pm) == 2).sum()), int(np.diff(Pm).max())) == (168, 78498, 8169, 114)
assert (int((Pm % 6 == 1).sum()), int((Pm % 6 == 5).sum())) == (39231, 39265)
cousins = sum(1 for p in Pm if p + 4 <= lim and S[p + 4])
assert cousins == 8144 and int((np.diff(Pm) == 4).sum()) == 8143                                        # fault 1
lw = lows[(lows + 2 <= lim) & (lows > 3)]
sumroot = {r: sum(1 for p in lw if dr(int(2 * p + 2)) == r) for r in (3, 6, 9)}
assert sumroot == {3: 2788, 6: 2651, 9: 2729}
assert {r: sum(1 for p in lw if dr(int(p + 1)) == r) for r in (3, 6, 9)} == {3: 2651, 6: 2788, 9: 2729}  # label note


def rc(L):
    w = P[(P + 2 <= L)]
    w = w[S[w + 2]]
    w = w[w > 3]
    sm = (2 * (w + 1)) % 9
    sm = np.where(sm == 0, 9, sm)
    return {r: int((sm == r).sum()) for r in (3, 6, 9)}


cut = {L: rc(L) for L in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 2 * 10 ** 6, 10 ** 7, 10 ** 8)}
assert [cut[L][3] - cut[L][6] for L in sorted(cut)] == [-3, 11, 18, 137, 1, 15, 458] and cut[10 ** 8][3] - cut[10 ** 8][9] == 720
ctr = [int(p) + 1 for p in lows if 3 < p and p + 2 <= 10000]
fs = [ctr[i] + ctr[-1 - i] for i in range(len(ctr) // 2)]
assert [sum(1 for x in fs if dr(x) == r) for r in (3, 6, 9)] == [33, 35, 34]
assert [101 - p for p in range(2, 101) if S[p]][:5] == [99, 98, 96, 94, 90] and not any(S[101 - p] for p in range(2, 101) if S[p])
oe = lambda n: n % 2 == 1 and dr(n) % 2 == 0
assert sum(1 for p in lw if oe(int(p)) and oe(int(p) + 2)) == 2651
gaps, cnt = np.unique(np.diff(Pm), return_counts=True)
top = sorted(zip(cnt.tolist(), gaps.tolist()), reverse=True)[:4]
assert top == [(13549, 6), (8169, 2), (8143, 4), (8005, 12)]
assert sum(1 for q in P[P <= 100] if q > 2 and S[q - 2]) == 8 and sum(1 for q in P[P <= 1000] if q > 2 and S[q - 2]) == 35
assert factorint(232527) == {3: 1, 77509: 1} and factorint(232528) == {2: 4, 14533: 1} and 1000001 == 101 * 9901
assert [n for n in range(101, 140) if clean(n)][:10] == [106, 112, 116, 118, 120, 122, 124, 126, 130, 134]


def fold3(n):
    m = n // 3
    return [(j, 2 * m + 1 - j, 2 * m + j) for j in range(1, m + 1) if sum(S[x] for x in (j, 2 * m + 1 - j, 2 * m + j)) >= 2]


assert (len(fold3(99)), len(fold3(201)), len(fold3(300))) == (6, 7, 7) and all(fold3(3 * m) for m in range(1, 201))


def colB(nmax):
    out = []
    for base in range(0, nmax, 9):
        for j in (1, 2, 3):
            t = (base + j, base + j + 3, base + j + 6)
            if t[2] <= nmax and sum(S[x] for x in t) >= 2:
                out.append(t)
    return out


assert [len(colB(m)) for m in (99, 999, 9999, 99999)] == [6, 26, 144, 813] and colB(99)[0] == (2, 5, 8)   # fault 3
Pc = P[P <= 100000]
assert (sum(1 for p in Pc if p % 2 and dr(int(p)) % 2), sum(1 for p in Pc if p % 2 and dr(int(p)) % 2 == 0)) == (4788, 4803)
assert factorint(9591) == {3: 1, 23: 1, 139: 1}
op = P[(P % 2 == 1) & (P <= 10 ** 7)]
r9 = op % 9
r9 = np.where(r9 == 0, 9, r9)
cum = np.cumsum(np.where(r9 % 2 == 0, 1, -1))
at = lambda L: int(cum[np.searchsorted(op, L, side="right") - 1])
assert [at(L) for L in (100, 1000, 10 ** 4, 10 ** 5, 2 * 10 ** 5, 5 * 10 ** 5, 10 ** 6, 2 * 10 ** 6, 5 * 10 ** 6, 10 ** 7)] == \
       [-2, 3, -2, 15, 19, -29, 37, 40, 102, 154]
sg = np.sign(cum)
nz = sg[sg != 0]
assert int((nz[1:] != nz[:-1]).sum()) == 1807
assert [sum(1 for ab in range(10, 100) if ab // 10 + ab % 10 == s) for s in range(1, 19)] == list(range(1, 10)) + list(range(9, 0, -1))
fold = []
for _ in range(8):
    fold = fold + [1] + [1 - x for x in reversed(fold)]
assert (len(fold), sum(fold), "".join("M" if x else "V" for x in fold[:15])) == (255, 128, "MMVMMVVMMMVVMVV")
assert sum(2 ** k for k in range(9)) == 511 == 7 * 73
assert factorint(196883) == {47: 1, 59: 1, 71: 1} and 2 ** 22 * 3 ** 9 * 5 ** 4 * 7 ** 2 * 11 * 13 * 23 == 8315553613086720000
assert isprime(int(str(136279841)[::-1])) and int(str(136279841)[::-1]) == 148972631

if __name__ == "__main__":
    print("Running Ledger t387-t985: every re-run count right; 4 faults (cousins 8,144; N = 1; (2,5,8); spiral reason)")
