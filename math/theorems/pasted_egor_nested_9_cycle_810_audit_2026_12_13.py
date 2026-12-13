# CLASS: AUDIT
"""
Audit of "EGOR -- Nested 9-cycle and the 810 carrier" (the owner's EGOR output, pasted 2026-12-13; kept as given in
records/pasted_egor_nested_9_cycle_810_as_given_2026_12_13.md). It builds on the owner's two-level rule (inputs in steps of 10; primary = root,
secondary = root of the step count), which reached EGOR in the owner's own session.

RIGHT (re-run below):
  * 187 = 7 + 90 x 2; every n = 7 + 90t has root 7 (90 leaves 0 by 9). Inputs in steps of 10 move the root by 1 (10 leaves 1 by 9), so root 7 comes back
    every 9 steps = 90 -- the primary period.
  * secondary S(n) = root of t = (n - 7) / 90: 187 -> 2, 277 -> 3, ..., 817 -> 9, 907 -> 1, 997 -> 2 (every row of the table); root of t repeats every
    9 values of t = 810 in n -- the secondary period.
  * base 9, every row: 227, 337, 447, 557, 667, 777, 887, 1107, 1217, 1327.
  * "the secondary extracts the next base-9 digit": n = 9 x (10t) + 7, and the 9s digit is 10t by 9 = t by 9, the secondary's class -- right, with the
    zero/nine split: where the secondary is 9 the digit is 0 (817 -> 9, base 9 1107).
  * 637 = 7 x 81 + 7 x 9 + 7 = 777 in base 9 = 7^2 x 13. The 13 is forced: any base-9 repdigit ddd = d x 111_9 = d x 91 = d x 7 x 13, as any decimal ddd
    = d x 111 = d x 3 x 37 (the repo's 888 = 24 x 37 for every ddd, commit 9c277528).
  * L_r = 10 x 9^r: 90, 810 (levels 1 and 2).
  * lcm(810, 37, 73) = 810 x 37 x 73 = 2,187,810 = 90 x 24,309 = 2 x 3^4 x 5 x 37 x 73; 24,309 = 9 x 37 x 73 is the largest modulus of EGOR V4.5's
    census (pasted_egor_v4_5_farm_fibonacci_audit_2026_12_13.py). The factor 90 is 810 / 9.
WRONG (changes a number):
  * the period column of levels 3 and 4: 8,100 and 81,000 -> 7,290 and 65,610. 729 steps of size 10 is 7,290 and 6,561 steps is 65,610, which is also the
    paste's own L_r = 10 x 9^r at r = 3, 4; the table multiplied by 10 instead of 9.
CONNECTED: the owner's consecutive sums of 2026-11-22 (roots 3 5 7 9 2 4 6 8 1, one 9-cycle) and the one 9-cycle of x -> x + 1 under roots
  (HANDOFF, f_9) are the primary level; 24,309 is V4.5's carrier.

FALSIFICATION: any assertion failing.
"""
from math import lcm

from sympy import factorint


def dr(x):
    return 0 if x == 0 else 1 + (x - 1) % 9


def base9(n):
    d = []
    while n:
        n, r = divmod(n, 9)
        d.append(r)
    return int("".join(map(str, reversed(d))))


TABLE = [(187, 7, 2, 227), (277, 7, 3, 337), (367, 7, 4, 447), (457, 7, 5, 557), (547, 7, 6, 667),
         (637, 7, 7, 777), (727, 7, 8, 887), (817, 7, 9, 1107), (907, 7, 1, 1217), (997, 7, 2, 1327)]
assert 187 == 7 + 90 * 2
for n, prim, sec, b9 in TABLE:
    t = (n - 7) // 90
    assert (n - 7) % 90 == 0 and dr(n) == prim == 7 and dr(t) == sec and base9(n) == b9
    nines_digit = (n // 9) % 9
    assert nines_digit == t % 9 and (nines_digit == sec or (sec == 9 and nines_digit == 0))
assert [n for n, _, s, _ in TABLE if s == 9] == [817] and base9(817) == 1107

# periods: primary 90, secondary 810, the paste's L_r = 10 * 9^r
roots_step10 = [dr(7 + 10 * k) for k in range(9)]
assert roots_step10 == [7, 8, 9, 1, 2, 3, 4, 5, 6] and dr(7 + 90) == 7
assert all(dr((n - 7) // 90) == dr((n + 810 - 7) // 90) for n in range(97, 20000, 90))
assert not all(dr((n - 7) // 90) == dr((n + 90 - 7) // 90) for n in range(7, 2000, 90))
L = [10 * 9 ** r for r in range(1, 5)]
assert L == [90, 810, 7290, 65610]
assert [9 * 10, 81 * 10, 729 * 10, 6561 * 10] == L
PASTE_PERIODS = [90, 810, 8100, 81000]
assert PASTE_PERIODS[:2] == L[:2] and PASTE_PERIODS[2:] != L[2:]          # levels 3 and 4 wrong: 7,290 and 65,610

# 637 and the repdigits
assert 7 * 81 + 7 * 9 + 7 == 637 == int("777", 9)
assert factorint(637) == {7: 2, 13: 1}
assert int("111", 9) == 91 == 7 * 13 and all(int(str(d) * 3, 9) == d * 91 for d in range(1, 9))
assert all(int(str(d) * 3) == d * 111 == d * 3 * 37 for d in range(1, 10))

# the combined period
assert lcm(810, 37, 73) == 810 * 37 * 73 == 2187810 == 90 * 24309
assert factorint(2187810) == {2: 1, 3: 4, 5: 1, 37: 1, 73: 1} and 24309 == 9 * 37 * 73

print("table right in every row; secondary = 9s digit of n in base 9 (0 where the root is 9: 817 -> 1107)")
print("637 = 777_9 = 7^2 x 13 (ddd_9 = 91d); 2,187,810 = 90 x 24,309 right; levels 3, 4: 7,290 and 65,610, not 8,100 and 81,000")
print("all assertions passed")
