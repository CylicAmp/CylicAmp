# CLASS: COMPUTATION
"""
The owner, 2026-12-14: "run the 199 and 109 twin primes through EGOR" -- 199 and 109 are the two halves of the 365 split in EGOR
V7.3 (36 + 35 + 63 + 65 = 199, 53 + 56 = 109; pasted_egor_v7_3_mirror_pair_rsl_audit_2026_12_14.py), each the top of a twin pair:
(197, 199) and (107, 109).

1. THE PAIRS.  107 109 and 197 199 are prime; midpoints 108 and 198, root 9 each (108 -> 9, 198 -> 18 -> 9); 199 - 109 = 90.
   Both midpoints leave 18 by 90 (108 = 90 + 18, 198 = 180 + 18).

2. THROUGH THE REPO'S EGOR ENGINE (egor_engine.py: in n - 1, normal n, out n + 1; accept x > 0)
   run A, plant 109 and 199:   round 1: 109 -> 108 109 110, 199 -> 198 199 200 (processed 2, comparisons 6, population 6, edges 6)
                               round 2: 108 -> 107, 198 -> 197 (processed 6, comparisons 18, population 10, edges 18, boundary 0)
                               the lower twin is in(in(top)): 109 -> 108 -> 107, 199 -> 198 -> 197.
   run B, plant 108 and 198:   one round gives exactly 107 108 109 and 197 198 199 -- a twin pair is in and out of its midpoint;
                               roots in -> normal -> out = 8 -> 9 -> 1 for both.

3. THE EGOR LEVELS (nested 9-cycle, 2026-12-13: inputs in steps of 10, primary period 90, secondary 810)
   lower twins 17 + 90t:  t = 0 1 2 -> 17 107 197   root 8 each;  base 9: 18, 128, 238
   upper twins 19 + 90t:  t = 0 1 2 -> 19 109 199   root 1 each;  base 9: 21, 131, 241
   secondary = root of t: 0 1 2; every step adds 90 = 110 in base 9.  The first three rows of both runs are twin pairs:
   (17, 19) -> (107, 109) -> (197, 199); row 4 is 287 = 7 x 41 and 289 = 17 x 17.
   One secondary period on (810): 17 -> 827 (827, 829 twin); 107 -> 917 = 7 x 131; 197 -> 1007 = 19 x 53.

4. BASELINE (before reading anything into the chain): below 10^6 there are 8,169 twin pairs and 52 chains of 3 or more twin
   pairs 90 apart; the longest is 4, first at 11: (11, 13) (101, 103) (191, 193) (281, 283). The 17 chain is the second chain.
   No chain is longer than 4 (proved): 90 leaves 6 by 7, so five pairs 90 apart, p - k and p + 2 - k for k = 0..4 by 7, hit all
   seven classes by 7 and one member is a multiple of 7 larger than 7.

5. THROUGH V7.3 (mirror-pair RSL, same day)
   ordered pairs of the digits:  199 -> 418 = 22 x 19   109 -> 220 = 22 x 10   197 -> 374 = 22 x 17   107 -> 176 = 22 x 8
   all six orders:               199 -> 4218 = 222 x 19  109 -> 2220 = 222 x 10  197 -> 3774 = 222 x 17  107 -> 1776 = 222 x 8
   split ab ac ba bc | ca cb:    199 -> 228 | 190 roots 3 | 1    109 -> 39 | 181 roots 3 | 1
                                 197 -> 224 | 150 roots 8 | 6    107 -> 35 | 141 roots 8 | 6
   the roots differ (L27: a + b = 10 and 1, not 0 by 9); 199 and 109 give the same roots, and so do 197 and 107, because the
   middle 9 counts 0 by 9.

CONNECTED (asserted below):
  - twin_midpoint_dr_axis.py (T71, 2026-07-28): a twin midpoint has root 3, 6 or 9; (107, 109) is its root-9 example, and
    (17, 19), (197, 199) are root 9 as well. Its docstring had (5, 7) under root 3 (midpoint 6 -> 6) and (17, 19) under root 6
    (midpoint 18 -> 9); corrected 2026-12-14 in that file.
  - euler_quadratic_twin_audit.py: 197 = E(12) = 12 x 12 + 12 + 41 and 197 = B(7) = 4 x 49 + 1; (197, 199) is on both lists.
  - pasted_891_minus_109_audit_2026_10_20.py (owner #401): the step 109 = -100 - 10 + 1 down the rows 891 782 673 ...;
    891 is 198, the 197 / 199 midpoint, read backwards.
  - lucas_abbc_chain.py: the chain 4 7 11 18 29 47 76 123 is L(3)..L(10); the next is 76 + 123 = 199 = L(11).
  - pasted_egor_nested_9_cycle_810_audit_2026_12_13.py: the periods 90 and 810 used in 3.
  - operator_system_audit_2026_09_30.py: the Sophie pair 53 -> 107 (107 is a safe prime; 215 = 5 x 43 ends the chain).
  - The image sent with the request: records/pasted_absolute_shtuka_image_as_given_2026_12_14.md (claims and sources).

FALSIFICATION: any assertion failing.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from egor_engine import Engine  # noqa: E402


def dr(x):
    return 0 if x == 0 else 1 + (x - 1) % 9


def base9(n):
    d = ""
    while n:
        n, r = divmod(n, 9)
        d = str(r) + d
    return d or "0"


def sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return s


def holds(rel, text):
    p = ROOT / rel
    assert p.exists(), rel
    assert text in p.read_text(), (rel, text)


LIM = 10 ** 6
P = sieve(LIM + 400)

# ---- 1. the pairs ----------------------------------------------------------------------------------------------------
assert all(P[x] for x in (107, 109, 197, 199)) and not P[108] and not P[198]
assert (dr(108), dr(198)) == (9, 9) and 199 - 109 == 90 and 108 % 90 == 18 == 198 % 90
assert 108 == 2 ** 2 * 3 ** 3 and 198 == 2 * 3 ** 2 * 11

# ---- 2. through the EGOR engine ------------------------------------------------------------------------------------
e = Engine(":memory:")
for x in (109, 199):
    e.plant(x)
assert e.run(2) == 2
c = e.counts()
assert (c["processed"], c["comparisons"], c["population"], c["edges"], c["boundary"]) == (2, 6, 6, 6, 0), c
assert sorted(v for (v,) in e.db.execute("SELECT value FROM seeds")) == [108, 109, 110, 198, 199, 200]
assert e.run(4) == 4
c = e.counts()
assert (c["processed"], c["comparisons"], c["population"], c["edges"], c["boundary"]) == (6, 18, 10, 18, 0), c
parent = dict(((v, (p, op)) for v, p, op in e.db.execute("SELECT value, parent, op FROM seeds")))
assert parent[107] == (108, "in") and parent[108] == (109, "in")
assert parent[197] == (198, "in") and parent[198] == (199, "in")
kinds = dict(e.db.execute("SELECT kind, count(*) FROM edges GROUP BY kind").fetchall())
assert kinds == {"new": 8, "repeat": 10}, kinds
e.close()

e = Engine(":memory:")
for m in (108, 198):
    e.plant(m)
assert e.run(2) == 2
c = e.counts()
assert (c["processed"], c["comparisons"], c["population"], c["edges"], c["boundary"]) == (2, 6, 6, 6, 0), c
got = sorted(r for (r,) in e.db.execute("SELECT result FROM comparisons"))
assert got == [107, 108, 109, 197, 198, 199]
assert {(dr(m - 1), dr(m), dr(m + 1)) for m in (108, 198)} == {(8, 9, 1)}
e.close()

# ---- 3. the EGOR levels -------------------------------------------------------------------------------------------
low = [17 + 90 * t for t in range(4)]
up = [19 + 90 * t for t in range(4)]
assert low[:3] == [17, 107, 197] and up[:3] == [19, 109, 199]
assert all(P[a] and P[b] for a, b in zip(low[:3], up[:3]))
assert (low[3], up[3]) == (287, 289) and 287 == 7 * 41 and 289 == 17 * 17
assert [dr(x) for x in low[:3]] == [8, 8, 8] and [dr(x) for x in up[:3]] == [1, 1, 1]
assert [base9(x) for x in low[:3]] == ["18", "128", "238"] and [base9(x) for x in up[:3]] == ["21", "131", "241"]
assert base9(90) == "110" and base9(810) == "1100"
assert [dr(t) for t in range(3)] == [0, 1, 2]
assert [((x - 17) // 9) % 9 for x in low[:3]] == [0, 1, 2]          # the 9s digit of n - 17 is the secondary
assert P[827] and P[829] and 917 == 7 * 131 and 1007 == 19 * 53

# ---- 4. baseline: chains of twin pairs 90 apart ----------------------------------------------------------------------
tw = set(p for p in range(3, LIM) if P[p] and P[p + 2])
assert len(tw) == 8169
chains = []
for p in sorted(tw):
    if p - 90 in tw:
        continue
    L = 1
    while p + 90 * L in tw:
        L += 1
    if L >= 3:
        chains.append((p, L))
assert len(chains) == 52 and max(L for _, L in chains) == 4
assert chains[:2] == [(11, 4), (17, 3)]
assert all(P[x] for x in (11, 13, 101, 103, 191, 193, 281, 283))
assert 90 % 7 == 6
for r in range(7):                                                    # five pairs 90 apart hit every class by 7
    assert {(r + 90 * k) % 7 for k in range(5)} | {(r + 2 + 90 * k) % 7 for k in range(5)} == set(range(7))

# ---- 5. through V7.3 --------------------------------------------------------------------------------------------------
from itertools import permutations  # noqa: E402

V73 = {}
for n in (199, 109, 197, 107):
    ds = [int(ch) for ch in str(n)]
    pairs = [10 * ds[i] + ds[j] for i, j in permutations(range(3), 2)]
    six = sum(100 * ds[i] + 10 * ds[j] + ds[k] for i, j, k in permutations(range(3)))
    A, C = sum(pairs[:4]), sum(pairs[4:])
    V73[n] = (sum(pairs), six, A, C, dr(A), dr(C))
    assert sum(pairs) == 22 * sum(ds) and six == 222 * sum(ds)
assert V73 == {199: (418, 4218, 228, 190, 3, 1), 109: (220, 2220, 39, 181, 3, 1),
               197: (374, 3774, 224, 150, 8, 6), 107: (176, 1776, 35, 141, 8, 6)}
assert 21 * (1 + 9) + 2 * 9 == 228 and (1 + 9) % 9 != 0 and (1 + 0) % 9 != 0
assert 36 + 35 + 63 + 65 == 199 and 53 + 56 == 109                     # the 365 split of V7.3

# ---- frameworks (records/gf37_audit_twin_primes_199_109_2026_12_14.txt) -------------------------------------------------
assert P[53] and 2 * 53 + 1 == 107 and not P[2 * 107 + 1]           # 107 is a safe prime: 53 -> 107, and the chain stops (215 = 5 x 43)
assert not any(P[(q - 1) // 2] for q in (109, 197, 199))           # 109, 197, 199 are not safe
assert P[103] and P[193] and not P[203] and not P[195]             # cousins: (103, 107), (193, 197); 199 has none
holds("math/theorems/operator_system_audit_2026_09_30.py", "53 -> 107")

# ---- connections ---------------------------------------------------------------------------------------------------
holds("math/theorems/twin_midpoint_dr_axis.py", "Type C — midpoint DR=9: twin pair (17,19),(71,73),(107,109),(197,199),...")
holds("math/theorems/twin_midpoint_dr_axis.py", "Type B — midpoint DR=6: twin pair (5,7),(41,43),(59,61),...")
assert (dr(6), dr(12), dr(18), dr(30), dr(42), dr(60), dr(72)) == (6, 3, 9, 3, 6, 6, 9)
holds("math/theorems/euler_quadratic_twin_audit.py", 'check(twins_E[2] == (12, 197),"E n=12: (197,199)"')
holds("math/theorems/euler_quadratic_twin_audit.py", "def B(k):  return 4*k*k + 1")
assert 12 * 12 + 12 + 41 == 197 == 4 * 7 * 7 + 1
holds("math/theorems/pasted_891_minus_109_audit_2026_10_20.py", "-100 - 10 + 1 = -109")
assert 891 - 782 == 109 and int(str(198)[::-1]) == 891
holds("math/theorems/lucas_abbc_chain.py", "L(10)=123")
luc = [2, 1]
while len(luc) < 12:
    luc.append(luc[-1] + luc[-2])
assert luc[3:11] == [4, 7, 11, 18, 29, 47, 76, 123] and luc[11] == 199 == 76 + 123
holds("math/theorems/pasted_egor_nested_9_cycle_810_audit_2026_12_13.py", "L_r = 10 x 9^r: 90, 810")
holds("math/theorems/pasted_egor_v7_3_mirror_pair_rsl_audit_2026_12_14.py", "(197, 199) and (107, 109)")
holds("records/pasted_absolute_shtuka_image_as_given_2026_12_14.md", "Conceptual analogy -- not an established mathematical result.")

print("EGOR engine: plant 109 199 -> 108 110 198 200 -> 107 111 197 201 (6 processed, 18 comparisons, population 10, edges 18)")
print("plant 108 198 -> 107 108 109 | 197 198 199: twin pair = in and out of the midpoint, roots 8 9 1")
print("levels: 17 107 197 | 19 109 199 = rows t = 0 1 2 of 17 + 90t | 19 + 90t; row 3: 287 = 7 x 41, 289 = 17^2")
print("baseline < 10^6: 8,169 twin pairs, 52 chains of >= 3 at step 90, longest 4 (first at 11); none longer than 4 (by 7)")
print("all assertions passed")
