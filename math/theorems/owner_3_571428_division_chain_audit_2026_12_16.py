# CLASS: AUDIT
"""
The owner's lines, 2026-12-16 (as written):

    6×4=2+4=6
    42×67=2814

    3.571428÷7=0.510204=6+6=1+2=3
    510+204=714=7+14=2+1=3

    7÷3.571428=1.9600003136
    7×3.571428=24.999996
    73×0.571428=41.714244
    73÷0.5714428=127.7501277501
    0.571428÷7=0.0816325714

    730÷.5714428
    5+7=12
    12+1=13
    13+44=57

CLEANED (an "=" chain carries each result forward; a two-digit total is written as its digits):

    6 x 4 = 24 -> 2 + 4 = 6                      (the nines check of 42 x 67: 4 + 2 = 6, 6 + 7 = 13 -> 4; 2814 -> 15 -> 6)
    42 x 67 = 2814
    3.571428 / 7 = 0.510204 -> 5 + 1 + 0 = 6, 2 + 0 + 4 = 6 -> 6 + 6 = 12 -> 1 + 2 = 3
    510 + 204 = 714 -> 7 + 14 = 21 -> 2 + 1 = 3
    7 / 3.571428 = 1.9600003136...
    7 x 3.571428 = 24.999996
    73 x 0.571428 = 41.714244
    73 / 0.571428 = 127.7501277501...            (typo: 0.5714428 for 0.571428 -- the result is the one for 0.571428)
    0.571428 / 7 = 0.0816325714...
    730 / .5714428 -> 5 + 7 = 12 -> 12 + 1 = 13 -> 13 + 44 = 57

CHECKS -- every line right:
  * 3.571428 / 7 = 0.510204 exactly (7 x 510204 = 3571428); digit sum 12 (with or without the zeros) -> 3.
  * 510 + 204 = 714 -> 7 + 14 = 21 -> 3: cutting a number into pieces and adding keeps the digit sum mod 9, so both chains end
    on 3 (the same rule as the 8 cuts of math/theorems/pasted_egor_boundary_core_audit_report_audit_2026_12_16.py).
  * The numbers are 25/7 and 4/7 cut at six places:  3.571428 = 25/7 x (1 - 0.00000016) and 0.571428 = 4/7 x (1 - 0.000001),
    exactly.  So
      7 x 3.571428  = 25 - 0.000004                                  = 24.999996
      7 / 3.571428  = 1.96 / (1 - 0.00000016) = 1.96 + 0.0000003136 + ...   (3136 = 196 x 16 = 56 x 56)  = 1.9600003136000501...
      73 x 0.571428 = 292/7 - 292/7 x 0.000001                       = 41.714244
      73 / 0.571428 = 127.75 / (1 - 0.000001) = 127.75 repeated every 6 places = 127.750127750127...
      0.571428 / 7 = 0.081632571428571...
  * 73 / 0.5714428 (as typed) = 127.7468191...; the 127.7501277501 is 73 / 0.571428.
  * 730 / .5714428 (as typed) = 1277.468191...; 730 / 0.571428 = 1277.501277501... (no result was written for this line).
  * 5 + 7 = 12, 12 + 1 = 13, 13 + 44 = 57: right -- the pieces 5, 7, 1, 44 of .5714428 as typed.
Prior work in the repository on these periods: math/theorems/cyclic_142857.py, cyclic142857_audit.py,
cyclic_142857_decimal_gf37.py (1/7 = 0.142857...); math/theorems/pasted_neighbor_division_squeeze_audit_2026_10_21.py (1/49 =
0.020408163265..., whose multiple 25/49 = 0.510204081632... begins with the owner's 0.510204).
Framework run: records/gf37_audit_owner_3_571428_chain_2026_12_16.txt.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F

getcontext().prec = 50


def dsum(n):
    return sum(int(c) for c in str(n))


def dr(n):
    return 0 if n == 0 else 1 + (n - 1) % 9


def trunc(x, places):
    q = D(10) ** -places
    return x.quantize(q, rounding="ROUND_DOWN")


# 6 x 4 = 24 -> 2 + 4 = 6 ; 42 x 67 = 2814
assert 6 * 4 == 24 and 2 + 4 == 6
assert dr(42) == 6 and 6 + 7 == 13 and dr(67) == 4 and dr(2814) == 6 and 42 * 67 == 2814

# 3.571428 / 7 = 0.510204 -> 6 + 6 = 12 -> 3
assert D("3.571428") / 7 == D("0.510204") and 7 * 510204 == 3571428
assert 5 + 1 + 0 == 6 and 2 + 0 + 4 == 6 and 6 + 6 == 12 and 1 + 2 == 3
assert dsum(510204) == 12 and sum(int(c) for c in "510204" if c != "0") == 12 and dr(510204) == 3

# 510 + 204 = 714 -> 7 + 14 = 21 -> 3
assert 510 + 204 == 714 and 7 + 14 == 21 and 2 + 1 == 3 and dr(714) == 3
assert (510 + 204) % 9 == 510204 % 9 and (7 + 14) % 9 == 714 % 9         # cuts keep the value mod 9

# the two decimals are 25/7 and 4/7 cut at six places
assert F("3.571428") == F(25, 7) * (1 - F(16, 10 ** 8))
assert F("0.571428") == F(4, 7) * (1 - F(1, 10 ** 6))
assert str(D(25) / 7).startswith("3.571428571428") and str(D(4) / 7).startswith("0.571428571428")

# 7 / 3.571428 = 1.9600003136...
q = D(7) / D("3.571428")
assert trunc(q, 10) == D("1.9600003136")
assert str(q).startswith("1.96000031360005017600")
assert F(7) / F("3.571428") == F(49, 25) / (1 - F(16, 10 ** 8))
assert 196 * 16 == 3136 == 56 * 56 and F(196, 100) * F(16, 10 ** 8) == F(3136, 10 ** 10)

# 7 x 3.571428 = 24.999996 = 25 - 0.000004
assert 7 * D("3.571428") == D("24.999996") == 25 - D("0.000004")

# 73 x 0.571428 = 41.714244
assert 73 * D("0.571428") == D("41.714244")
assert F(73) * F("0.571428") == F(292, 7) - F(292, 7) / 10 ** 6

# 73 / 0.571428 = 127.7501277501... (the typed 0.5714428 gives 127.7468...)
r = D(73) / D("0.571428")
assert trunc(r, 10) == D("127.7501277501")
assert str(r).startswith("127.750127750127750127")
assert F(73) / F("0.571428") == F(511, 4) / (1 - F(1, 10 ** 6))
r_typed = D(73) / D("0.5714428")
assert trunc(r_typed, 4) == D("127.7468") and trunc(r_typed, 10) != D("127.7501277501")

# 0.571428 / 7 = 0.0816325714...
s = D("0.571428") / 7
assert trunc(s, 10) == D("0.0816325714") and str(s).startswith("0.08163257142857142857")

# 730 / .5714428 and the chain 5 + 7 = 12 -> 13 -> 57
assert trunc(D(730) / D("0.5714428"), 4) == D("1277.4681")
assert trunc(D(730) / D("0.571428"), 9) == D("1277.501277501")
assert 5 + 7 == 12 and 12 + 1 == 13 and 13 + 44 == 57
assert "5714428"[:4] == "5714" and "5714428"[3:5] == "44"

# factorizations used in the record
assert 510204 == 2 ** 2 * 3 * 17 * 41 * 61 and 3571428 == 7 * 510204 and 714 == 2 * 3 * 7 * 17
assert 571428 == 4 * 142857 == 2 ** 2 * 3 ** 3 * 11 * 13 * 37

print("6 x 4 = 24 -> 6; 3.571428 / 7 = 0.510204 -> 12 -> 3; 510 + 204 = 714 -> 21 -> 3: right")
print("7 / 3.571428 = 1.9600003136..., 7 x 3.571428 = 24.999996, 73 x 0.571428 = 41.714244, 0.571428 / 7 = 0.0816325714...: right")
print("73 / 0.571428 = 127.7501277501...: right (typed 0.5714428 gives 127.7468...); 5 + 7 + 1 + 44 = 57: right")
print("all assertions passed")
