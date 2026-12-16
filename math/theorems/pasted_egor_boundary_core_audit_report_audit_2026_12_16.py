# CLASS: AUDIT
"""
Audit of a pasted audit report (2026-12-16) on three pieces of EGOR material: I. the Boundary-Core Duality (repunits,
the 8-cut mask table), II. Lean Lemma 6 lemma_6_t428_mod7_resonance, III. the 7-digit 3-1-3 symmetric carrier sweep
and its build_affine. As given: records/pasted_egor_boundary_core_audit_report_as_given_2026_12_16.md.

VERDICT -- every number in the report re-run here is right:
  I.   1111 = 11 x 101; 2112 = 11 x (303 - 111) = 11 x 192; 1221 = 11 x 111 = R_2 R_3; 1221 - 111 = 1110 -> (1,1,1,0);
       (2112, 1221, 3333, 891) / 33 = (64, 37, 101, 27).
       The 8-cut masks are the 2^3 ways to cut a 4-digit string at its 3 gaps and add the pieces:
       2112 -> 2112 + 213 + 33 + 24 + 114 + 15 + 15 + 6 = 2532;  1221 -> 1221 + 123 + 33 + 15 + 222 + 24 + 24 + 6 = 1668;
       2532 - 1668 = 864, 2532 + 1668 = 4200; every row = 6 mod 9 on both sides (digit sum 6).
       The formula after "yields:" arrived empty; it is the weight of each position summed over the 8 masks,
         W = (B^3 + B^2 + 2B + 4,  2B^2 + 2B + 4,  4B + 4,  8),
         W1 - W2 - W3 + W4 = B^3 - B^2 - 4B + 4 = (B - 1)(B^2 - 4),
       so (a,b,b,a) - (b,a,a,b) = (a - b)(B - 1)(B^2 - 4) in every base: 1 x 9 x 96 = 864 at B = 10, a = 2, b = 1.
       Checked as polynomials and by brute force over every base 2..40 and every digit pair.
  II.  The statement: 2^L = 3^a mod 7 exactly when 2L = a mod 6 (9 = 2 mod 7, so 2^L = 3^(2L); ord_7(3) = 6), checked for
       all L, a < 600; L = 7, a = 2: 14 = 2 mod 6 -> 7 | 128 - 9 = 119 = 7 x 17.
       The import fix is right for this repository's Mathlib (v4.14.0, lean/lakefile.lean): interval_cases is declared in
       Mathlib/Tactic/IntervalCases.lean, which imports Mathlib.Tactic.FinCases (so FinCases cannot provide it), and the
       import closure of Mathlib.Data.ZMod.Basic (960 modules, 814 of Mathlib, fetched 2026-12-16 from
       raw.githubusercontent.com/leanprover-community/mathlib4/v4.14.0) does not contain IntervalCases.  The Lean file of
       Lemma 6 was not in the message, so its proof was not compiled here.
  III. Balanced wings (left sum = right sum), digits 0..9, first digit not 0: 55,252 - 4,840 = 50,412 pairs, x 10 pivots
       = 504,120; digits 1..9: 32,661 pairs, x 9 pivots = 293,949 -- by generating function and by direct count.
       a = 2 odd digits: equal wing sums give o_L = o_R mod 2, so the pivot is even and (o_L, o_R) is (2,0), (0,2) or
       (1,1) -- all three occur: 114,125 numbers (first digit 1..9), split (2,0) 23,465, (0,2) 21,465, (1,1) 69,195.
       build_affine: the map as the report describes the script (O: 3x + 1, E: x/2, D doubled only on E) gives D = 2^5 = 32
       and 32 - 9 = 23 for a 7-letter word with a = 2; the patch (D doubled on every letter) gives A = 9, D = 128,
       128 - 9 = 119, and its B is T428's B (math/theorems/theorem_428_parity_word_determinant_sieve.py, coeffs: B <- mB + 2^k)
       on all 128 words of length 7.  B % 7 != 0 -> 119 does not divide B -> x = B/119 is not an integer: right as a
       certificate.  Of the 21 words with a = 2, 14 have B % 7 != 0 (gap between the two O's not 2 or 5), 7 have 7 | B,
       and none has 119 | B -- no integer cycle point on any of the 21.
       The script itself was not in the message, so whether its D *= 2 sits under the E branch was not seen here.
"""
import importlib.util
import itertools
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def poly_mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                r[i + j] += x * y
    return r


def poly_pow(p, n):
    r = [1]
    for _ in range(n):
        r = poly_mul(r, p)
    return r


def digit_count(lo, hi, k):
    """counts[s] = number of k-digit strings with digits lo..hi summing to s"""
    return poly_pow([0] * lo + [1] * (hi - lo + 1), k)


# ---- I. repunits and quotients -------------------------------------------------------------------
R = lambda n: (10 ** n - 1) // 9
assert R(4) == 1111 == 11 * 101 and R(2) == 11 and R(3) == 111
X, Y = 2112, 1221
assert X == 11 * (303 - 111) == 11 * 192
assert Y == R(2) * R(3) == 11 * 111
assert R(2) * R(3) - R(3) == 1110 and [int(c) for c in "1110"] == [1, 1, 1, 0]
assert (X // 33, Y // 33, (X + Y) // 33, (X - Y) // 33) == (64, 37, 101, 27)
assert all(v % 33 == 0 for v in (X, Y, X + Y, X - Y))
assert X == 2 ** 6 * 3 * 11 and Y == 3 * 11 * 37 and X + Y == 3 * 11 * 101 and X - Y == 3 ** 4 * 11


# ---- I. the 8-cut masks ----------------------------------------------------------------------------
def cut_rows(digits, B=10):
    rows = []
    n = len(digits)
    for mask in itertools.product((0, 1), repeat=n - 1):      # mask[g] = 1: cut after position g
        total, piece = 0, 0
        for i, d in enumerate(digits):
            piece = piece * B + d
            if i == n - 1 or mask[i]:
                total += piece
                piece = 0
        rows.append(total)
    return rows


rx, ry = cut_rows([2, 1, 1, 2]), cut_rows([1, 2, 2, 1])
assert rx == [2112, 213, 33, 24, 114, 15, 15, 6]
assert ry == [1221, 123, 33, 15, 222, 24, 24, 6]
assert (sum(rx), sum(ry), sum(rx) - sum(ry), sum(rx) + sum(ry)) == (2532, 1668, 864, 4200)
assert {r % 9 for r in rx} == {6} and {r % 9 for r in ry} == {6}
assert [x - y for x, y in zip(rx, ry)] == [891, 90, 0, 9, -108, -9, -9, 0]


def weights(B):
    return [sum(cut_rows([1 if j == i else 0 for j in range(4)], B)) for i in range(4)]


for B in range(2, 41):
    W = weights(B)
    assert W == [B ** 3 + B ** 2 + 2 * B + 4, 2 * B ** 2 + 2 * B + 4, 4 * B + 4, 8], (B, W)
    assert W[0] - W[1] - W[2] + W[3] == B ** 3 - B ** 2 - 4 * B + 4 == (B - 1) * (B ** 2 - 4)
    for a in range(B):
        for b in range(B):
            assert sum(cut_rows([a, b, b, a], B)) - sum(cut_rows([b, a, a, b], B)) == (a - b) * (B - 1) * (B ** 2 - 4)
# as polynomials in B (coefficients low -> high): (B - 1)(B^2 - 4) = 4 - 4B - B^2 + B^3
assert poly_mul([-1, 1], [-4, 0, 1]) == [4, -4, -1, 1]
assert (2 - 1) * (10 - 1) * (10 ** 2 - 4) == 864

# ---- II. the mod-7 resonance -------------------------------------------------------------------------
assert 3 ** 2 % 7 == 2 and pow(3, 6, 7) == 1 and all(pow(3, k, 7) != 1 for k in range(1, 6))
for L in range(600):
    assert pow(2, L, 7) == pow(3, 2 * L, 7)                          # two_pow_eq_three_pow_two_mul
for a in range(600):
    assert pow(3, a + 6, 7) == pow(3, a, 7) and pow(3, a, 7) == pow(3, a % 6, 7)
for L in range(600):
    for a in range(0, 600, 7):
        assert (pow(2, L, 7) == pow(3, a, 7)) == ((2 * L - a) % 6 == 0)
for L in range(60):
    for a in range(60):
        assert (pow(2, L, 7) == pow(3, a, 7)) == ((2 * L - a) % 6 == 0)
assert 2 ** 7 - 3 ** 2 == 119 == 7 * 17 and (2 * 7 - 2) % 6 == 0
# the Mathlib facts (v4.14.0), as fetched; recorded, not re-fetched here (no network in CI)
INTERVAL_CASES_IMPORTS = ["Mathlib.Tactic.NormNum", "Mathlib.Tactic.FinCases", "Mathlib.Control.Basic"]
FINCASES_IMPORTS = ["Mathlib.Tactic.Core", "Mathlib.Lean.Expr.Basic", "Mathlib.Data.Fintype.Basic"]
assert "Mathlib.Tactic.FinCases" in INTERVAL_CASES_IMPORTS and "Mathlib.Tactic.IntervalCases" not in FINCASES_IMPORTS
lakefile = (ROOT / "lean/lakefile.lean").read_text()
assert '"https://github.com/leanprover-community/mathlib4" @ "v4.14.0"' in lakefile

# ---- III. the carrier counts ---------------------------------------------------------------------------
c09 = digit_count(0, 9, 3)
c19 = digit_count(1, 9, 3)
first_nonzero = poly_mul([0] + [1] * 9, digit_count(0, 9, 2))      # left wing with first digit 1..9
first_zero = digit_count(0, 9, 2)                                  # left wing with first digit 0
assert sum(x * x for x in c09) == 55252
assert sum(first_zero[s] * c09[s] for s in range(len(first_zero))) == 4840
assert sum(first_nonzero[s] * c09[s] for s in range(len(first_nonzero))) == 50412 == 55252 - 4840
assert 50412 * 10 == 504120
assert sum(x * x for x in c19) == 32661 and 32661 * 9 == 293949
# the generating functions of the report: x^27 in ((1-x^10)/(1-x))^6 and ^5, x^24 in ((1-x^9)/(1-x))^6
assert digit_count(0, 9, 6)[27] == 55252 and digit_count(0, 9, 5)[27] == 4840
assert digit_count(0, 8, 6)[24] == 32661
# direct count over wings
wings = [(w // 100, w // 10 % 10, w % 10) for w in range(1000)]
by_sum = {}
for w in wings:
    by_sum.setdefault(sum(w), []).append(w)
assert sum(len(v) ** 2 for v in by_sum.values()) == 55252
assert sum(1 for l in wings if l[0] for r in by_sum[sum(l)]) == 50412

# a = 2 odd digits among the 7
odd = lambda w: sum(d % 2 for d in w)
splits, pivots, n_a2 = {}, set(), 0
for l in wings:
    if l[0] == 0:
        continue
    for r in by_sum[sum(l)]:
        assert odd(l) % 2 == odd(r) % 2
        for p in range(10):
            if odd(l) + odd(r) + p % 2 == 2:
                n_a2 += 1
                pivots.add(p)
                splits[(odd(l), odd(r))] = splits.get((odd(l), odd(r)), 0) + 1
assert pivots == {0, 2, 4, 6, 8}
assert set(splits) == {(2, 0), (0, 2), (1, 1)}
N_A2 = n_a2
SPLITS = dict(sorted(splits.items()))
assert N_A2 == 114125 and SPLITS == {(0, 2): 21465, (1, 1): 69195, (2, 0): 23465}


# ---- III. build_affine ---------------------------------------------------------------------------------
def build_affine_as_described(word):
    """the map the report says the script implements: O -> 3x + 1, E -> x/2 (D doubled only on E)"""
    A, B, D = 1, 0, 1
    for step in word:
        if step == "O":
            A *= 3
            B = 3 * B + D
        else:
            D *= 2
    return A, B, D


def build_affine(word):
    """the report's patch: accelerated map, O -> (3x + 1)/2, E -> x/2, D = 2^len(word)"""
    A, B, D = 1, 0, 1
    for step in word:
        if step == "O":
            A *= 3
            B = 3 * B + D
        D *= 2
    return A, B, D


def step_accel(x, s):
    return (3 * x + 1) / 2 if s == "O" else x / 2


def step_plain(x, s):
    return 3 * x + 1 if s == "O" else x / 2


spec = importlib.util.spec_from_file_location("t428", ROOT / "math/theorems/theorem_428_parity_word_determinant_sieve.py")
t428 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t428)

words7 = ["".join(w) for w in itertools.product("OE", repeat=7)]
assert len(words7) == 128
for w in words7:
    A, B, D = build_affine(w)
    assert D == 128 and A == 3 ** w.count("O")
    assert (A, B) == t428.coeffs([s == "O" for s in w], 3)
    A0, B0, D0 = build_affine_as_described(w)
    assert D0 == 2 ** w.count("E")
    for x0 in (Fraction(0), Fraction(1), Fraction(5, 3), Fraction(-7)):
        v = x0
        u = x0
        for s in w:
            v = step_accel(v, s)
            u = step_plain(u, s)
        assert v == (A * x0 + B) / D and u == (A0 * x0 + B0) / D0

a2 = [w for w in words7 if w.count("O") == 2]
assert len(a2) == 21
for w in a2:
    A, B, D = build_affine(w)
    assert (A, D, D - A) == (9, 128, 119)
    A0, B0, D0 = build_affine_as_described(w)
    assert (A0, D0, D0 - A0) == (9, 32, 23) and 23 % 7 != 0
certified = [w for w in a2 if build_affine(w)[1] % 7 != 0]
sevens = [w for w in a2 if build_affine(w)[1] % 7 == 0]
assert len(certified) == 14 and len(sevens) == 7
for w in a2:
    i, j = [k for k, s in enumerate(w) if s == "O"]
    assert (build_affine(w)[1] % 7 == 0) == ((j - i) in (2, 5))
assert not any(build_affine(w)[1] % 119 == 0 for w in a2)

print("I: 1111, 2112, 1221, /33 -> 64, 37, 101, 27; 8 cuts -> 2532, 1668, 864, 4200; (a-b)(B-1)(B^2-4) in bases 2..40: right")
print("II: 2^L = 3^a mod 7 iff 2L = a mod 6: right; interval_cases needs Mathlib.Tactic.IntervalCases (v4.14.0): right")
print("III: 504,120 and 293,949 right; a = 2: %d numbers, pivot even, splits %s" % (N_A2, SPLITS))
print("III: build_affine patch = T428's B on all 128 words; a = 2: 14 certified by B % 7, 7 with 7 | B, none with 119 | B")
print("all assertions passed")
