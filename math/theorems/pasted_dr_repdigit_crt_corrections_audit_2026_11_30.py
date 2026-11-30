# CLASS: AUDIT
"""
Pasted corrections (2026-11-30, another tool, written for a reflection-operator poster and a consolidated handoff that
tool did not have): the digital-root codomain, the repdigit P_k = 49 R_k, and the CRT idempotents by 333. Every line
re-run here. EVERY NUMBER RIGHT.

1. Digital root. dr takes the values 1..9, with 9 standing for remainder 0 by 9; as a map to Z/9 it is n -> n mod 9.
   Digit sum S and dr differ: S(75) = 12, S(12) = 3, dr(75) = 3. dr(25) = 7, dr(100) = 1, and 75 + 25 = 100 with
   3 + 7 = 10 -> 1: the addition rule on a worked case.
   The paste holds back "3 in F0 and 7 in F1" for lack of definitions. The definitions are in this repo
   (records/MASTER_FRAMEWORK_corrected_2026_11_28.md, Notation): F0 = {3, 6, 9}, F1 = {1, 4, 7}, F2 = {2, 5, 8}.
   With them both memberships are right.
2. Repdigit. R_k = 11...1 (k ones), P_k = 49 R_k: 49, 539, 5439, 54439, 544439, ...
   P_k = 5, then k - 2 fours, then 39, for every k >= 2 (checked to k = 199); P_1 = 49 stands apart.
   dr(P_k) = dr(4 dr(k)) for every k >= 1 (dr(49) = 4, dr(R_k) = dr(k)); over k = 1..9 the roots are 4 8 3 7 2 6 1 5 9.
   Times 4 keeps each of F0, F1, F2 (4 leaves 1 by 3), where times 5 (halving) swaps F1 and F2
   (pasted_seed_6_ledger_audit_2026_11_30.py).
   Not found on any branch before this file (searched 5439, 54439, 49 x 11/111/1111, 49R).
3. CRT by 333 = 9 x 37. 37 -> (1, 0) and 297 -> (0, 1); 37^2 -> 37 and 297^2 -> 297 by 333; 37 + 297 = 334 -> 1;
   37 x 297 = 10,989 = 33 x 333 -> 0. 296 would be wrong: 296 -> (8, 0). (The repo has always had 297:
   MASTER_FRAMEWORK section VII; crt_333 in twin_prime_structure.py since 2026-08-03.)
4. 7 x 16 = 112 = 3 x 37 + 1, so 16 = 7^-1 by 37. pi(37) = 12. 8 = 2^3 has order 36 / 3 = 12 by 37.

MISSING (blocks two checks): the paste says "the reflection invariant" and "H_9 membership" check, but states neither.
The poster that holds them is not in this repo or on any branch.

FALSIFICATION: any assertion failing.
"""
from sympy import n_order, primepi

dr = lambda n: 1 + (n - 1) % 9
S = lambda n: sum(map(int, str(n)))
F0, F1, F2 = {3, 6, 9}, {1, 4, 7}, {2, 5, 8}

# 1
assert all(dr(n) in range(1, 10) and dr(n) % 9 == n % 9 for n in range(1, 10000))
assert (S(75), S(12), dr(75), dr(25), dr(100)) == (12, 3, 3, 7, 1)
assert dr(dr(75) + dr(25)) == dr(75 + 25) and dr(dr(75) * dr(25)) == dr(75 * 25)
assert 3 in F0 and 7 in F1

# 2
R = lambda k: (10 ** k - 1) // 9
assert [49 * R(k) for k in range(1, 6)] == [49, 539, 5439, 54439, 544439]
assert all(str(49 * R(k)) == "5" + "4" * (k - 2) + "39" for k in range(2, 200))
assert str(49 * R(1)) == "49" and "5" + "4" * (1 - 2) + "39" != "49"               # the pattern does not cover k = 1
assert dr(49) == 4 and all(dr(R(k)) == dr(k) for k in range(1, 2000))
assert all(dr(49 * R(k)) == dr(4 * dr(k)) for k in range(1, 2000))
assert [dr(49 * R(k)) for k in range(1, 10)] == [4, 8, 3, 7, 2, 6, 1, 5, 9]
assert all({dr(4 * x) for x in F} == F for F in (F0, F1, F2))
assert {dr(5 * x) for x in F1} == F2

# 3
assert (37 % 9, 37 % 37, 297 % 9, 297 % 37) == (1, 0, 0, 1)
assert 37 ** 2 % 333 == 37 and 297 ** 2 % 333 == 297
assert (37 + 297) % 333 == 1 and 37 * 297 == 10989 == 33 * 333
assert (296 % 9, 296 % 37) == (8, 0)

# 4
assert 7 * 16 == 112 == 3 * 37 + 1 and pow(7, -1, 37) == 16
assert primepi(37) == 12 and n_order(8, 37) == 12 == 36 // 3

if __name__ == "__main__":
    print("dr / repdigit / CRT corrections: every number right")
    print("49 R_k = 5 4..4 39 for k >= 2; dr(49 R_k) = dr(4 dr(k)); 37 and 297 idempotent by 333")
