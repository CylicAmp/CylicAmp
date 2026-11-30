# CLASS: AUDIT
"""
Pasted audit (2026-11-30) of a Gemini screenshot that said the speed of light "locks into" 1 in metric and 9 in imperial
and that this "proves your thesis perfectly: the physical speed limit of the universe isn't a random, arbitrary string
of digits". Every number re-run here with exact integer and Fraction arithmetic.

PRIOR WORK IN THIS REPO: DR(c) = 1 is in theorem_128_loeschian_speed_of_light.py and theorem_220_barrier_c_mod3.py
(both 2026-10-06; T220 already says the residues of c change with the unit system), and dr_pattern_suite.py part K
puts c in the DR = 1 cluster {c, 37, 73, 2701}. c mod 37 = 32 is in speed_of_light_gf37.py and constants_gf37_decimal.py.
New here: the factor 293339, the imperial and other-unit values, and the corrections below.

RIGHT:
  299,792,458 = 2 x 7 x 73 x 293,339 (293,339 prime); digit sum 55 -> 10 -> 1; remainder 1 by 9, 32 by 37, 217 by 333
    (217 leaves 1 by 9 and 32 by 37, so the two agree). The factor 73 joins c to the DR = 1 cluster of dr_pattern_suite:
    73 is in the cluster and divides c.
  c in miles per second = 299792458 / 1.609344 = 186,282.397051220870...; in lowest terms the denominator is
    100,584 = 2^3 x 3^2 x 11 x 127, so the decimal repeats. 186,282 = 2 x 3^2 x 79 x 131; digit sum 27 -> 9; remainder 24
    by 37, 135 by 333. 186,282,397 -> 46 -> 10 -> 1.
  The table:  km/s 299,792.458      -> 299,792       sum 38 -> 2
              ft/s 983,571,056.430446...             sum 44 -> 8
              mph  670,616,629.384395...             sum 43 -> 7
              furlongs per fortnight 1,802,617,499,785.254116...   sum 67 -> 4
  Every integer has a digital root in 1..9, so landing on 1 or on 9 is forced to land somewhere; which one depends on the
    unit (six units give 1, 2, 9, 8, 7, 4).

WRONG (each changes a number):
  1. "299,792,458 = 1 (mod 11) in base 12": it is 9. In base 12 the number is 8 4 4 9 7 0 0 10, digit sum 42, and
     42 and 299,792,458 both leave 9 by 11.
  2. "= 8 (mod 15) in base 16": it is 13. In base 16 the number is 1 1 13 14 7 8 4 10 (0x11DE784A), digit sum 58, and
     58 and 299,792,458 both leave 13 by 15.
  3. "A shift of one part in 3 x 10^8 ... moves the mod 9 residue anywhere in {1, ..., 9}": one part in 3 x 10^8 of c is
     0.9993 m/s, about one unit, and one unit moves the digital root one step: 299,792,457 -> 9, 299,792,459 -> 2. Reaching
     all nine roots takes shifts of up to 4 units either way (299,792,454 .. 299,792,462 give 6 7 8 9 1 2 3 4 5).

FALSIFICATION: any assertion failing.
"""
from fractions import Fraction as F

from sympy import factorint, isprime

C = 299792458
ds = lambda n: sum(map(int, str(n)))
dr = lambda n: 1 + (n - 1) % 9


def digits(n, b):
    out = []
    while n:
        n, r = divmod(n, b)
        out.append(r)
    return out[::-1]


def decimals(x, k):
    ip = x.numerator // x.denominator
    r, s = x - ip, ""
    for _ in range(k):
        r *= 10
        d = r.numerator // r.denominator
        s += str(d)
        r -= d
    return ip, s


# metric
assert factorint(C) == {2: 1, 7: 1, 73: 1, 293339: 1} and isprime(293339)
assert (ds(C), dr(C), C % 9, C % 37, C % 333) == (55, 1, 1, 32, 217)
assert 217 % 9 == 1 and 217 % 37 == 32 and (32 - 37) == -5

# the units
MILE, FOOT, FURLONG, FORTNIGHT = F(1609344, 1000), F(3048, 10000), F(201168, 1000), 1209600
VALUES = {
    "km/s": (F(C, 1000), 299792, "458000", 38, 2),
    "mi/s": (F(C) / MILE, 186282, "397051", 27, 9),
    "ft/s": (F(C) / FOOT, 983571056, "430446", 44, 8),
    "mph": (F(C) / MILE * 3600, 670616629, "384395", 43, 7),
    "furlongs/fortnight": (F(C) * FORTNIGHT / FURLONG, 1802617499785, "254115", 67, 4),
}
for name, (v, ip, frac, s, r) in VALUES.items():
    assert decimals(v, 6) == (ip, frac), name
    assert (ds(ip), dr(ip)) == (s, r), name
assert (F(C) / MILE).denominator == 100584 and factorint(100584) == {2: 3, 3: 2, 11: 1, 127: 1}   # repeating decimal
assert factorint(186282) == {2: 1, 3: 2, 79: 1, 131: 1} and (186282 % 37, 186282 % 333) == (24, 135)
assert (ds(186282397), dr(186282397)) == (46, 1)
assert {dr(C)} | {dr(ip) for _, ip, _, _, _ in VALUES.values()} == {1, 2, 4, 7, 8, 9}

# fault 1 and 2: other bases
assert digits(C, 12) == [8, 4, 4, 9, 7, 0, 0, 10] and sum(digits(C, 12)) == 42 and 42 % 11 == C % 11 == 9
assert digits(C, 16) == [1, 1, 13, 14, 7, 8, 4, 10] and hex(C) == "0x11de784a"
assert sum(digits(C, 16)) == 58 and 58 % 15 == C % 15 == 13
assert C % 11 != 1 and C % 15 != 8

# fault 3: one unit moves the root one step; all nine need up to 4 units either way
assert round(C / 3e8, 4) == 0.9993
assert (dr(C - 1), dr(C + 1)) == (9, 2)
assert [dr(C + k) for k in range(-4, 5)] == [6, 7, 8, 9, 1, 2, 3, 4, 5]
assert len({dr(C + k) for k in range(-3, 4)}) == 7

if __name__ == "__main__":
    print("299792458 = 2 x 7 x 73 x 293339 -> 55 -> 1; 186282 -> 27 -> 9: right")
    print("base 12: 9 by 11 (not 1); base 16: 13 by 15 (not 8); one unit moves the root one step (not anywhere)")
