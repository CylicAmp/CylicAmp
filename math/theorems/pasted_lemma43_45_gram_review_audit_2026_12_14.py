# CLASS: AUDIT
"""
Another tool's review of "Lemmas 43-45" (the Gram matrix of the 365 arrangements; EGOR, continuing V7.3), pasted by the owner
2026-12-14; claims kept in records/pasted_lemma43_45_gram_review_as_given_2026_12_14.md. Every number re-run, exactly (Fractions).

THE DOCUMENT (as the review quotes it) -- RIGHT, every number:
  L43  A = the 6 arrangements of the weights 100 10 1 on 3 6 5; Ax = 365 356 635 536 653 563; sum 3108 = 222 x 14.
  L44  A^T A = 17982 I + 2220 J (diagonal 20202); eigenvalues 24642 = 2 x 111^2 on the all-ones direction, 17982 twice.
  S5   Var(Y) = (17982 / 6) x (14 / 3) = 13986 = the population variance of the six numbers (direct: 83916 / 6).
  L45  M = (n-1)!/(n-k)!; diagonal M W; off-diagonal M (R^2 - W)/(n - 1); lambda_par = M R^2; lambda_perp = (M/(n-1))(nW - R^2) --
       right for every n = 2..6, k = 1..n and bases 2, 3, 7, 9, 10, 36, 37, 72, 73, 100 (checked entry by entry below).
  S7   base 7: 3,192 (direct from 194 188 320 332 272 290, mean 266); Gram [[4902, 798, 798], ...] right.
       base 37: 2,836,512 right.  base 10: 13,986 right.  base 100: 153,999,846 RIGHT.
  S8   no operator for the zeta zeros -- right (the map audit of the same day: spectral -> zeta is open).

THE REVIEW -- three verdicts wrong:
  1. "153,999,846 is wrong: (7/9) x 198,000,002 is not an integer" -- WRONG. lambda_perp at base 100 is 197,999,802, not
     198,000,002: 3 x 100,010,001 - 10,101^2 = 197,999,802 = 2 x 99^2 x 10,101, and 7 x 197,999,802 / 9 = 153,999,846 exactly.
  2. "a verified coincidence for this seed until the general identity is derived" -- the identity is general, and short:
     every row of A is a permutation of the weights (A 1 = R 1) and every column holds each weight M times (1^T A = M R 1^T), so
     Ax = mean(x) R 1 + A x_perp with A x_perp orthogonal to 1; hence Var(Y) = |A x_perp|^2 / N = x_perp^T (A^T A) x_perp / N =
     (lambda_perp / N) |x_perp|^2, since x_perp lies in the lambda_perp eigenspace. Checked on every (n, k, base) above with random
     digit vectors.
  3. Lemma 45 "confirmed for this seed but not the general case" -- the general count is two lines: column i holds each weight
     P(n-1, k-1) = M times (diagonal M W); columns i != j meet at an ordered pair of distinct weight slots P(n-2, k-2) times
     (off-diagonal P(n-2, k-2)(R^2 - W)), and P(n-2, k-2) = M/(n-1).
  Base 7 and base 37, "unverified" in the review: both right (computed here).

THE BLANKS (bases 36 and 72): for 3 6 5 and k = n = 3, Var = (14/9)(B - 1)^2 (B^2 + B + 1). It is a whole number exactly when
  B leaves 1 by 3 (then 9 divides (B - 1)^2): 7, 10, 37, 100 do; 36 and 72 do not. The two blank entries are the two fractions:
  base 36: 22,860,950 / 9 = 2,540,105 5/9      base 72: 371,007,518 / 9 = 41,223,057 5/9.

CONNECTED:
  - V7.3 (pasted_egor_v7_3_mirror_pair_rsl_audit_2026_12_14.py), L26: the sum of all arrangements = P(n-1, k-1)(B^k - 1)/(B - 1) x
    digit sum. That sum is 1^T A x = M R S: L26 is the all-ones direction of this Gram matrix (lambda_par = M R^2); the variance is all
    in the other direction (lambda_perp). 3108 = 222 x 14 is the same number in both.
  - frameworks: of the six arrangements, 653 is Sophie Germain (653 -> 1307) and 563 = 2 x 281 + 1 is a safe prime; 281 is the top pair
    (281, 283) of the four-pair chain 11 -> 101 -> 191 -> 281 of egor_twin_primes_199_109_2026_12_14.py.
  - 24642 = 2 x 111^2 = 2 x 12321 also stands as a five-digit palindrome in abcba_place_value_grid.py.

FALSIFICATION: any assertion failing.
"""
import pathlib
import random
from fractions import Fraction as F
from itertools import permutations
from math import factorial, perm

ROOT = pathlib.Path(__file__).resolve().parents[2]


def holds(rel, text):
    p = ROOT / rel
    assert p.exists(), rel
    assert text in p.read_text(), (rel, text)


def arrangement_matrix(n, k, B):
    """Rows: every ordered choice of k distinct positions out of n; the t-th chosen position gets weight B^(k-1-t)."""
    rows = []
    for pos in permutations(range(n), k):
        r = [0] * n
        for t, p in enumerate(pos):
            r[p] = B ** (k - 1 - t)
        rows.append(r)
    return rows


def gram(A, n):
    return [[sum(row[i] * row[j] for row in A) for j in range(n)] for i in range(n)]


def variance(ys):
    N = len(ys)
    m = F(sum(ys), N)
    return sum((y - m) ** 2 for y in ys) / N


def lemma45(n, k, B):
    w = [B ** e for e in range(k)]
    W, R = sum(v * v for v in w), sum(w)
    M = factorial(n - 1) // factorial(n - k)
    diag = M * W
    off = F(M * (R * R - W), n - 1)
    return M, W, R, diag, off, M * R * R, F(M, n - 1) * (n * W - R * R)


# ---- L43, L44, S5 at base 10 ----------------------------------------------------------------------------------------------
x = [3, 6, 5]
A = [[(100, 10, 1)[s] for s in sigma] for sigma in permutations(range(3))]   # the document's row order: weights permuted
assert sorted(map(tuple, A)) == sorted(map(tuple, arrangement_matrix(3, 3, 10)))   # same rows as the general build
Y = [sum(a * b for a, b in zip(row, x)) for row in A]
assert Y == [365, 356, 635, 536, 653, 563]
assert sum(Y) == 3108 == 222 * 14
G = gram(A, 3)
assert G == [[20202, 2220, 2220], [2220, 20202, 2220], [2220, 2220, 20202]] and 20202 == 17982 + 2220
lam_par, lam_perp = 17982 + 3 * 2220, 17982
assert lam_par == 24642 == 2 * 111 ** 2 and lam_perp == 17982
assert sum(G[0]) == lam_par                                    # the all-ones vector is an eigenvector
for v in ([1, -1, 0], [1, 0, -1]):                             # the plane orthogonal to it is the 17982 eigenspace
    assert [sum(G[i][j] * v[j] for j in range(3)) for i in range(3)] == [17982 * c for c in v]
dev = [y - 518 for y in Y]
assert sum(Y) / 6 == 518 and dev == [-153, -162, 117, 18, 135, 45] and sum(d * d for d in dev) == 83916
assert variance(Y) == 13986 == F(83916, 6)
xp = [c - F(14, 3) for c in x]
assert sum(c * c for c in xp) == F(14, 3)
assert F(17982, 6) * F(14, 3) == 13986

# ---- L45 and the variance identity, in general ---------------------------------------------------------------------------
rng = random.Random(45)
checked = 0
for B in (2, 3, 7, 9, 10, 36, 37, 72, 73, 100):
    for n in range(2, 7):
        for k in range(1, n + 1):
            A_ = arrangement_matrix(n, k, B)
            G_ = gram(A_, n)
            M, W, R, diag, off, lp, lq = lemma45(n, k, B)
            assert len(A_) == perm(n, k) and M == perm(n - 1, k - 1)
            assert all(G_[i][i] == diag for i in range(n))
            assert all(G_[i][j] == off for i in range(n) for j in range(n) if i != j)
            assert off == (perm(n - 2, k - 2) * (R * R - W) if k >= 2 else 0)
            assert diag + (n - 1) * off == lp and diag - off == lq
            assert all(sum(r) == R for r in A_)                                        # A 1 = R 1
            assert all(sum(r[j] for r in A_) == M * R for j in range(n))               # 1^T A = M R 1^T
            for _ in range(2):
                xv = [rng.randrange(B) for _ in range(n)]
                ys = [sum(a * b for a, b in zip(r, xv)) for r in A_]
                mean = F(sum(xv), n)
                assert variance(ys) == lq / len(A_) * sum((c - mean) ** 2 for c in xv)
                checked += 1
assert checked == 10 * 20 * 2

# ---- S7 ledger --------------------------------------------------------------------------------------------------------------
def var365(B):
    A_ = arrangement_matrix(3, 3, B)
    return variance([sum(a * b for a, b in zip(r, x)) for r in A_])


A7 = arrangement_matrix(3, 3, 7)
Y7 = [sum(a * b for a, b in zip(r, x)) for r in A7]
assert Y7 == [194, 188, 320, 332, 272, 290] and sum(Y7) == 1596 == 6 * 266
assert gram(A7, 3)[0] == [4902, 798, 798] and 4902 == 2 * (49 ** 2 + 7 ** 2 + 1) and 798 == 57 ** 2 - 2451
LEDGER = {7: 3192, 10: 13986, 37: 2836512, 100: 153999846}
for B, v in LEDGER.items():
    assert var365(B) == v, B
    assert var365(B) == F(14, 9) * (B - 1) ** 2 * (B * B + B + 1)
lq100 = lemma45(3, 3, 100)[6]
assert lq100 == 197999802 == 2 * 99 ** 2 * 10101 and lq100 != 198000002
assert F(7, 9) * lq100 == 153999846 and F(7, 9) * 198000002 != int(F(7, 9) * 198000002)   # the review's number was the wrong one
assert var365(36) == F(22860950, 9) and var365(72) == F(371007518, 9)
assert var365(36).denominator == 9 and var365(72).denominator == 9
for B in range(4, 200):
    assert (var365(B).denominator == 1) == (B % 3 == 1)

# ---- frameworks (records/gf37_audit_lemma43_45_gram_2026_12_14.txt) --------------------------------------------------
def is_prime(m):
    return m > 1 and all(m % q for q in range(2, int(m ** 0.5) + 1))


assert is_prime(653) and is_prime(1307) and not is_prime(2615)       # 653 is Sophie Germain: 653 -> 1307
assert is_prime(563) and is_prime(281)                                # 563 = 2 x 281 + 1 is a safe prime
assert all(is_prime(q) for q in (281, 283))                           # 281: the top pair of the chain 11 -> 101 -> 191 -> 281
holds("math/theorems/egor_twin_primes_199_109_2026_12_14.py", "(11, 13) (101, 103) (191, 193) (281, 283)")

# ---- connections ----------------------------------------------------------------------------------------------------------
holds("math/theorems/pasted_egor_v7_3_mirror_pair_rsl_audit_2026_12_14.py", "3108 = 2 x 111 x 14 = 222 x 14")
assert sum(Y) == 2 * 111 * 14 == lemma45(3, 3, 10)[0] * lemma45(3, 3, 10)[2] * 14            # M R S
holds("math/theorems/abcba_place_value_grid.py", "24642")
holds("records/pasted_lemma43_45_gram_review_as_given_2026_12_14.md", "153,999,846 is wrong")

print("L43 365 356 635 536 653 563 -> 3108 = 222 x 14; L44 17982 I + 2220 J, eigenvalues 24642, 17982, 17982")
print("Var = (lambda_perp / N)|x_perp|^2 general: %d random checks over 10 bases, n = 2..6, k = 1..n; L45 entry by entry" % checked)
print("ledger 7 -> 3192, 10 -> 13986, 37 -> 2836512, 100 -> 153999846 all right; 36 -> 22860950/9, 72 -> 371007518/9")
print("all assertions passed")
