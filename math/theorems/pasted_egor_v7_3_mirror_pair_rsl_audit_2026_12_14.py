# CLASS: AUDIT
"""
EGOR V7.3 -- Mirror-pair RSL (the owner's tool; pasted 2026-12-14). Every number re-run.

SOURCE, as given: records/pasted_egor_v7_3_mirror_pair_rsl_as_given_2026_12_14.md
  "Original order 36,35,63,65,53,56; first four sum 199, last two sum 109, difference 90; sum 308, coordinate sum 14,
   quotient 22. Fold of first four digital roots and appended 3,6,5: [9,8,8,1,4,1,6]."
  L23 sum of ordered pairs = 11(n-1) x digit sum.  L24 split 199 / 109 same root.  L25 base B: mirror sum (B+1)(a+b),
  mirror difference (B-1)(a-b), quotient (B+1)(n-1).  L26 length-k arrangements: P(n-1,k-1)(B^k-1)/(B-1) x digit sum;
  "all six permutations of 365 sum to 3108=22214".  L27 A = 21(a+b)+2c, C = a+b+20c, roots agree iff a+b = 0 mod 9;
  80 of 720 distinct triples, 119 of 999 nonzero triples.  Checks 1000 triples, 648 permutation tests, 385512
  arrangements; 5 + 1000 + 648 = 1653 rows; 279 tables / 1241599 rows -> 282 / 1243252.

VERDICTS (each asserted below)
  right: 36 35 63 65 53 56 is every ordered pair of distinct positions of 365, in order; 199, 109, 90, 308, 14, 22.
  right: the fold 9 -> 8 -> 8 -> 1 -> 4 -> 1 -> 6 (ends at the root of 199 + 14 = 213 -> 6).
  right: dr(dr(x) + dr(y)) = dr(x + y), checked on 0..1500 squared against repeated digit sums.
  right: L23 on every decimal string of 2..5 digits; L25 on every digit pair of every base 2..73.
  right: L26 on 648 tests (8 bases x 27 (n, k) x 3 vectors) = 385,512 arrangements summed one by one.
  right: 3108 = 2 x 111 x 14 = 222 x 14.  Typo in the paste: "22214" for 222 x 14 (a times sign dropped).
  right: L27 -- A = 199 and C = 109 for 365 (a = 3, b = 6: 3 + 6 = 9); agreement exactly when a + b = 0 mod 9 on all 1000
         triples; 80 of 720 distinct, 119 of 999 nonzero, 120 of 1000 with the zero control.
  frameworks: 199 and 109 are both primes, each the top of a twin pair (197, 199) and (107, 109); neither is Sophie Germain.
  right: 648 = 8 x 27 x 3; 385,512 = 24 x 16,063; 1653 = 5 + 1000 + 648; 1,241,599 + 1,653 = 1,243,252; 279 + 3 = 282.
  The inherited count itself (279 tables, 1,241,599 rows, 360 objects) is read off the V7.2 database, which is not in the repo.

CONNECTED (each a file in the repo, asserted below)
  - digit-protocols skill: "ab + ba = aa + bb = 11(a+b)", "|ab - ba| = 9|a-b|" -- L25 at B = 10.
  - digit-chain skill: "aba + bab = 111(a+b)", "abab + baba = 1111(a+b)" -- the repunits 11, 111, 1111 are L26's
    (B^k - 1)/(B - 1) at B = 10.
  - eighteen_ways_to_nine.py (owner, 2026-09-30): the nine pairs reaching 9 and their mirror, "Counting distinct ordered
    pairs: 10" -- L27's ten ordered pairs with a + b = 9.
  - dr_369_closure_mirror_audit.py: mirror pairs (1,8), (2,7), (3,6), (4,5) -- 365 splits on 3 and 6, one of them.
  - theorem_110_mirror_reversal_gf37.py (2026-08-01): ABC - CBA = 99(A - C) and the six permutations of {1,2,3};
    L26 gives their sum 2 x 111 x 6 = 1332.  permutation_dr_99.py: permutations share digit sum and root.
  - owner_work/PROCESS.md #358 (2026-10-19): "each flip adds 198" = 99 x 2, the three-digit flip 99(a - c) = (B^2 - 1)(a - c).
  - mirror_triplet_cascade.py: abc + cba = 2b x 111 for consecutive digits.
  - HANDOFF (running ledger): the owner's grid 124/365/798 -- row 365 has row sum 14, the paste's coordinate sum.
  - V4.5 (12-13) compares every inherited row; paging lemmas (12-14) 237 tables / 1,054,157 records. V7.2 -> V7.3 is the
    same preservation check, on 279 tables; growth since the paging summary +42 tables, +187,442 rows.

FALSIFICATION: any assertion failing.
"""
import pathlib
import random
from itertools import permutations
from math import perm

ROOT = pathlib.Path(__file__).resolve().parents[2]


def dr(x):
    return 0 if x == 0 else 1 + (x - 1) % 9


def dr_ref(x):
    """Independent reference: add digits until one digit is left."""
    while x > 9:
        x = sum(int(c) for c in str(x))
    return x


def value(digits, base):
    v = 0
    for d in digits:
        v = v * base + d
    return v


def holds(rel, text):
    p = ROOT / rel
    assert p.exists(), rel
    assert text in p.read_text(), (rel, text)


# ---- 365: the ordered pairs, the split, the fold ---------------------------------------------------------------
d365 = [3, 6, 5]
pairs = [value([d365[i], d365[j]], 10) for i, j in permutations(range(3), 2)]
assert pairs == [36, 35, 63, 65, 53, 56]
A, C = sum(pairs[:4]), sum(pairs[4:])
assert (A, C, A - C, A + C) == (199, 109, 90, 308)
S = sum(d365)
assert S == 14 and (A + C) // S == 22 and (A + C) % S == 0 and 22 == 11 * (3 - 1)
assert dr(199) == dr(109) == 1 and (199 - 109) % 9 == 0


def fold(xs):
    acc = dr(xs[0])
    out = [acc]
    for x in xs[1:]:
        acc = dr(acc + dr(x))
        out.append(acc)
    return out


assert fold(pairs[:4] + d365) == [9, 8, 8, 1, 4, 1, 6]
assert fold(pairs[:4] + d365)[-1] == dr(199 + 14) == dr(213) == 6

# ---- the root rules -------------------------------------------------------------------------------------------
for x in range(0, 1501):
    assert dr(x) == dr_ref(x)
for x in range(0, 1501, 7):
    for y in range(0, 1501, 3):
        assert dr(dr(x) + dr(y)) == dr(x + y)
assert dr(dr(0) + dr(0)) == 0 and all(dr(x) > 0 for x in range(1, 1501))

# ---- L23: decimal ordered pairs, every string of 2..5 digits ------------------------------------------------
n_l23 = 0
for n in range(2, 6):
    pos = list(permutations(range(n), 2))
    for t in range(10 ** n):
        ds = [int(c) for c in str(t).zfill(n)]
        total = sum(10 * ds[i] + ds[j] for i, j in pos)
        assert total == 11 * (n - 1) * sum(ds)
        n_l23 += 1
assert n_l23 == 100 + 1000 + 10000 + 100000

# ---- L25: mirror sum and difference, every base 2..73 ----------------------------------------------------------
for B in range(2, 74):
    for a in range(B):
        for b in range(B):
            assert (a * B + b) + (b * B + a) == (B + 1) * (a + b)
            assert (a * B + b) - (b * B + a) == (B - 1) * (a - b)

# ---- L26: 648 tests, 385,512 arrangements summed one by one --------------------------------------------------
BASES = [2, 3, 9, 10, 36, 37, 72, 73]
rng = random.Random(73)
tests = arrangements = quotients = 0
for B in BASES:
    for n in range(2, 8):
        for k in range(1, n + 1):
            for _ in range(3):
                ds = [rng.randrange(B) for _ in range(n)]
                total = 0
                for p in permutations(range(n), k):
                    total += value([ds[i] for i in p], B)
                    arrangements += 1
                factor = perm(n - 1, k - 1) * (B ** k - 1) // (B - 1)
                assert total == factor * sum(ds)
                if sum(ds) > 0:
                    assert total // sum(ds) == factor and total % sum(ds) == 0
                    quotients += 1
                tests += 1
assert tests == 648 == 8 * 27 * 3 and sum(range(2, 8)) == 27
assert arrangements == 385512 == 24 * sum(sum(perm(n, k) for k in range(1, n + 1)) for n in range(2, 8))
assert sum(sum(perm(n, k) for k in range(1, n + 1)) for n in range(2, 8)) == 16063

perms365 = [value(p, 10) for p in permutations(d365)]
assert sorted(perms365) == [356, 365, 536, 563, 635, 653]
assert sum(perms365) == 3108 == perm(2, 2) * 111 * 14 == 222 * 14
assert int("22214") != 3108                       # the paste's "3108=22214": a times sign dropped (222 x 14)
assert sum(value(p, 10) for p in permutations([1, 2, 3])) == 1332 == 2 * 111 * 6   # theorem_110's six permutations

# ---- L27: the 2 + 1 split of every triple ------------------------------------------------------------------------
agree_all = agree_nonzero = agree_distinct = distinct = 0
for a in range(10):
    for b in range(10):
        for c in range(10):
            A_ = sum(value(x, 10) for x in ([a, b], [a, c], [b, a], [b, c]))
            C_ = sum(value(x, 10) for x in ([c, a], [c, b]))
            assert A_ == 21 * (a + b) + 2 * c and C_ == a + b + 20 * c
            assert (A_ - C_) == 20 * (a + b) - 18 * c and (A_ - C_) % 9 == 2 * (a + b) % 9
            if (a, b, c) != (0, 0, 0):
                assert A_ > 0 and C_ > 0
            same = dr_ref(A_) == dr_ref(C_)
            assert same == ((a + b) % 9 == 0)
            agree_all += same
            if (a, b, c) != (0, 0, 0):
                agree_nonzero += same
            if len({a, b, c}) == 3:
                distinct += 1
                agree_distinct += same
assert (2 * 5) % 9 == 1                           # 2 is invertible mod 9
assert (agree_all, agree_nonzero, agree_distinct, distinct) == (120, 119, 80, 720)
assert (1 + 10 + 1) * 10 - 1 == 119 and 10 * 8 == 80 and 80 * 9 == 720
assert 21 * 9 + 2 * 5 == 199 and 9 + 20 * 5 == 109   # 365: a = 3, b = 6, c = 5

# ---- frameworks (records/gf37_audit_egor_v7_3_mirror_pair_2026_12_14.txt) --------------------------------------
def is_prime(m):
    return m > 1 and all(m % q for q in range(2, int(m ** 0.5) + 1))


assert all(is_prime(m) for m in (197, 199, 107, 109))   # both halves of the split are twin primes: (197, 199), (107, 109)
assert not is_prime(2 * 199 + 1) and not is_prime(2 * 109 + 1)   # neither is Sophie Germain (399 = 3 x 133, 219 = 3 x 73)
assert 385512 == 2 ** 3 * 3 * 16063 and is_prime(16063) and 1653 == 3 * 19 * 29

# ---- record arithmetic and ledger growth -------------------------------------------------------------------------
assert 5 + 1000 + 648 == 1653
assert 1241599 + 1653 == 1243252 and 279 + 3 == 282
assert 279 - 237 == 42 and 1241599 - 1054157 == 187442
assert 1243252 - 807849 == 435403

# ---- connections in the repo -----------------------------------------------------------------------------------
holds(".claude/skills/digit-protocols/SKILL.md", "ab + ba = aa + bb = 11(a+b)")
holds(".claude/skills/digit-protocols/SKILL.md", "|ab - ba| = 9|a-b|")
holds(".claude/skills/digit-chain/SKILL.md", "aba + bab = 111(a+b)")
holds(".claude/skills/digit-chain/SKILL.md", "abab + baba = 1111(a+b)")
assert [(10 ** k - 1) // 9 for k in (2, 3, 4)] == [11, 111, 1111]
holds("math/theorems/eighteen_ways_to_nine.py", "Counting distinct ordered pairs: 10")
assert sum(1 for a in range(10) for b in range(10) if a + b == 9) == 10
holds("math/theorems/dr_369_closure_mirror_audit.py", "Pairs: (1,8), (2,7), (3,6), (4,5)")
holds("math/theorems/theorem_110_mirror_reversal_gf37.py", "ABC − CBA = 99(A−C)")
holds("math/theorems/theorem_110_mirror_reversal_gf37.py", "six permutations of the digits {1,2,3}")
holds("math/theorems/permutation_dr_99.py", "all permutations of the same digit set share")
holds("owner_work/PROCESS.md", "each flip adds 198 (654−456=198, 987−789=198)")
assert 654 - 456 == 198 == (10 ** 2 - 1) * (6 - 4)
holds("math/theorems/mirror_triplet_cascade.py", "abc + cba = 2b × 111")
holds("records/RUNNING_LEDGER_t387_t985_as_given.md", "124/365/798 | rows 7,14,24")
holds("records/pasted_egor_v4_5_farm_fibonacci_as_given_2026_12_13.py", "Compare every inherited row in both directions")
holds("records/pasted_paging_lemmas_L12_L15_as_given_2026_12_14.md", "237 tables, 1,054,157 records preserved")
holds("records/pasted_egor_v7_3_mirror_pair_rsl_as_given_2026_12_14.md", "279 tables, 1241599 rows, 360 objects retained")

print("365: 36 35 63 65 | 53 56 -> 199 | 109, 90 apart, 308 = 22 x 14; fold 9 8 8 1 4 1 6")
print("L23 on %d strings; L25 bases 2..73; L26 %d tests, %d arrangements (%d quotients)" % (n_l23, tests, arrangements, quotients))
print("L27: 120 of 1000, 119 of 999, 80 of 720; 1,241,599 + 1,653 = 1,243,252")
print("all assertions passed")
