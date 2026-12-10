# CLASS: AUDIT
"""
Audit of the pasted "Structural Audit & Algebraic Proof: The 6-Digit Palindromic Modulo-37 Assertion" (owner's message, 2026-12-10; kept as given in
records/pasted_palindrome_abccba_mod37_as_given_2026_12_10.md).

PRIOR ART: palindrome_gf37.py (Theorem 56) already has ABCCBA = 27(A + C) + 20B (mod 37) and "for single digits: A + C = 2B", with 123321 and 135531 as examples
(also connection_map.py, the seam conditions). Its check loops A, B, C over 0..4 only, gives no bound argument and no count. What this paste adds: the bound
|a + c - 2b| <= 18 < 37 that turns the congruence into an equality, the check over all 1,000 triples, and the count 25 + 25 = 50.

RIGHT (every line re-run):
  * p(a, b, c) = 100001a + 10010b + 1100c is the numeral abccba; 10^k mod 37 = 1, 10, 26, 1, 10, 26 (26 = -11); coefficients 27, 20, 27 (27 = -10).
  * p = -10 (a + c - 2b) (mod 37) for all integers; exactly: p = 37 (2703a + 270b + 30c) - 10 (a + c - 2b), since 100011 = 37 x 2703, 9990 = 37 x 270, 1110 = 37 x 30.
  * -10 x 11 = -110 = -3 x 37 + 1, so 11 is the inverse of -10.
  * a + c - 2b runs over every integer from -18 to 18, and 0 is the only multiple of 37 there; so 37 | p exactly when a + c = 2b. Checked on all 1,000 triples.
  * 50 solutions = 25 (a, c even, b = 0..8) + 25 (a, c odd, b = 1..9); 950 others, all prime to 37.
FAULT THAT CHANGES A NUMBER:
  * "p(a, b, c) is the generic 6-digit symmetric palindrome": only for a = 1..9. With a = 0 the number has at most 5 digits and is not a palindrome
    (012210 is 12210); the only a = 0 form that reads as a palindrome is 0. So the 6-digit palindromes are 900, and 45 of them are multiples of 37 (the 5 solutions with
    a = 0 are 0, 12210, 24420, 36630, 48840, from (b, c) = (0, 0), (1, 2), (2, 4), (3, 6), (4, 8)). The paste's 50 of 1,000 is right for the 1,000 forms.
ALSO (not in the paste): every abccba is a multiple of 11 (100001 = 11 x 9091, 10010 = 11 x 910, 1100 = 11 x 100), so the 50 solutions are exactly the forms divisible by
  407 = 11 x 37 (123321 = 407 x 303). And abccba = abc x 1000 + cba = abc + cba (mod 37), with abc + cba = 101(a + c) + 20b = 222b = 6 x 37 x b when a + c = 2b.
FORCED: the whole result follows from 37 | 999 (10^3 = 1 mod 37) and 18 < 37 -- a base-10 rendering fact (forced-check skill), not a property of the numbers chosen.

FALSIFICATION: any assertion failing.
"""
import math

TRIPLES = [(a, b, c) for a in range(10) for b in range(10) for c in range(10)]
p = lambda a, b, c: 100001 * a + 10010 * b + 1100 * c

assert all(p(a, b, c) == int(f"{a}{b}{c}{c}{b}{a}") for a, b, c in TRIPLES)
assert [pow(10, k, 37) for k in range(6)] == [1, 10, 26, 1, 10, 26] and 26 - 37 == -11 and 1000 == 27 * 37 + 1 and 100 == 2 * 37 + 26
assert (100001 % 37, 10010 % 37, 1100 % 37) == (27, 20, 27) and 27 - 37 == -10
assert (100001 + 10, 10010 - 20, 1100 + 10) == (37 * 2703, 37 * 270, 37 * 30)
R = range(-25, 26)
assert all(p(a, b, c) == 37 * (2703 * a + 270 * b + 30 * c) - 10 * (a + c - 2 * b) for a in R for b in R for c in R)     # exact, any integers
assert (-10 * 11) % 37 == 1 and -110 == -3 * 37 + 1 and math.gcd(10, 37) == 1

deltas = {a + c - 2 * b for a, b, c in TRIPLES}
assert deltas == set(range(-18, 19)) and [m for m in range(-18, 19) if m % 37 == 0] == [0]
assert all((p(a, b, c) % 37 == 0) == (a + c == 2 * b) for a, b, c in TRIPLES)

SOL = [(a, b, c) for a, b, c in TRIPLES if p(a, b, c) % 37 == 0]
even = [t for t in SOL if t[0] % 2 == 0]
odd = [t for t in SOL if t[0] % 2 == 1]
assert len(SOL) == 50 and len(even) == 25 and len(odd) == 25 and all(a % 2 == c % 2 for a, _, c in SOL)
assert sorted({b for _, b, _ in even}) == list(range(0, 9)) and sorted({b for _, b, _ in odd}) == list(range(1, 10))
assert sum(1 for t in TRIPLES if math.gcd(p(*t), 37) == 1) == 950

# the fault: only a >= 1 gives a 6-digit palindrome
six = [t for t in TRIPLES if t[0] >= 1]
assert len(six) == 900 and all(len(str(p(*t))) == 6 and str(p(*t)) == str(p(*t))[::-1] for t in six)
zero_a = [t for t in TRIPLES if t[0] == 0]
assert [p(*t) for t in zero_a if str(p(*t)) == str(p(*t))[::-1]] == [0]
assert sum(1 for t in six if p(*t) % 37 == 0) == 45
assert sorted(p(*t) for t in SOL if t[0] == 0) == [0, 12210, 24420, 36630, 48840]
assert [(b, c) for a, b, c in SOL if a == 0] == [(0, 0), (1, 2), (2, 4), (3, 6), (4, 8)]

# also: the factor 11, and abc + cba
assert (100001, 10010, 1100) == (11 * 9091, 11 * 910, 11 * 100)
assert all(p(*t) % 11 == 0 for t in TRIPLES) and all((p(*t) % 407 == 0) == (t in SOL) for t in TRIPLES) and 123321 == 407 * 303
assert all(p(a, b, c) % 37 == ((100 * a + 10 * b + c) + (100 * c + 10 * b + a)) % 37 for a, b, c in TRIPLES)
assert all((100 * a + 10 * b + c) + (100 * c + 10 * b + a) == 222 * b for a, b, c in SOL) and 222 == 6 * 37

print("abccba = 37(2703a + 270b + 30c) - 10(a + c - 2b); 37 | abccba iff a + c = 2b on all 1,000 triples; 50 = 25 + 25 forms, 45 of the 900 six-digit palindromes; all 50 are multiples of 407")
print("all assertions passed")
