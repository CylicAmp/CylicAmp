# CLASS: COMPUTATION
"""
The owner, 2026-12-14: "run the fourth level through EGOR with 65,610" -- after the tertiary level (egor_tertiary_level_7290_2026_12_13.py) and the
corrected periods of the nested 9-cycle (pasted_egor_nested_9_cycle_810_audit_2026_12_13.py: level 4 = 65,610, not 81,000).

THE FOURTH LEVEL, built the way each level was built from the one before:
  primary    root of n, inputs n = 7 + 10k                          -> 7 on n = 7 + 90t                    (period 90)
  secondary  root of t = (n - 7) / 90                                -> 7 on n = 637 + 810u    (t = 7)       (period 810)
  tertiary   root of u = (n - 637) / 810                             -> 7 on n = 6307 + 7290v  (u = 7)       (period 7,290)
  fourth     Q(n) = root of v = (n - 6307) / 7290                    -> repeats every 9 values of v          (period 65,610)

  v   n       P S T Q   base 9     n - 6307 in base 9
  0   6307    7 7 7 0   8577       0
  1   13597   7 7 7 1   20577      11000
  2   20887   7 7 7 2   31577      22000
  3   28177   7 7 7 3   42577      33000
  4   35467   7 7 7 4   53577      44000
  5   42757   7 7 7 5   64577      55000
  6   50047   7 7 7 6   75577      66000
  7   57337   7 7 7 7   86577      77000     <- the first fourth-level 7: the seed of a fifth level
  8   64627   7 7 7 8   107577     88000
  9   71917   7 7 7 9   118577     110000    <- 71917 - 6307 = 65,610 = 110000 in base 9
  10  79207   7 7 7 1   130577     121000
  11  86497   7 7 7 2   141577     132000

RESULTS:
  * Q(n) = the 729s digit of n - 6307 in base 9 (0 where Q is 9: v = 9 -> 110000), as T was the 81s digit of n - 637 and S the 9s digit of n - 7:
    level r reads base-9 digit r - 1 of the distance from its seed. 7290 = 11000 in base 9, so n - 6307 = v x 11000.
  * the last three base-9 digits stay 577 along the whole run (7290 leaves 0 by 729); the 729s digit of n is (v + 8) by 9, 8 from the seed 6307 = 8577_9.
  * the whole step-10 stream: the last four base-9 digits of n = 7 + 10k run through all 6,561 states once every 6,561 steps, so the four-level register
    repeats exactly every 65,610 = lcm(10, 6561) = 10 x 9^4 = 110000 in base 9. The four-sevens state 7777_9 = 5740 comes once per period, at
    k = 5166, n = 51667 (primary 7, secondary 7, tertiary 9 -- it is not on the fourth-level run; the triple 777 was on the tertiary run, at its seed 637).
  * cross-harvest with 37 and 73: lcm(65610, 37, 73) = 65610 x 2701 = 177,212,610 = 7290 x 24,309 = 2 x 3^8 x 5 x 37 x 73.
  * the periods so far, each 9 times the last: 90 -> 810 -> 7,290 -> 65,610, in base 9 110 -> 1100 -> 11000 -> 110000.
  * through the repo's EGOR engine (egor_engine.py: in n - 1, normal n, out n + 1; accept x > 0): one fourth-level cycle (v = 1..9) planted and run --
    9 processed, 27 comparisons, population 27, 27 edges, 0 boundary; every register value's three surfaces have roots 6, 7, 8.

FALSIFICATION: any assertion failing.
"""
import pathlib
import sys
from math import lcm

from sympy import factorint

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from egor_engine import Engine  # noqa: E402


def dr(x):
    return 0 if x == 0 else 1 + (x - 1) % 9


def b9(n):
    d = []
    while n:
        n, r = divmod(n, 9)
        d.append(r)
    return int("".join(map(str, reversed(d)))) if d else 0


TABLE = [(0, 6307, 0, 8577, 0), (1, 13597, 1, 20577, 11000), (2, 20887, 2, 31577, 22000), (3, 28177, 3, 42577, 33000), (4, 35467, 4, 53577, 44000),
         (5, 42757, 5, 64577, 55000), (6, 50047, 6, 75577, 66000), (7, 57337, 7, 86577, 77000), (8, 64627, 8, 107577, 88000),
         (9, 71917, 9, 118577, 110000), (10, 79207, 1, 130577, 121000), (11, 86497, 2, 141577, 132000)]
assert 637 + 810 * 7 == 6307 and int("8577", 9) == 6307 and int("11000", 9) == 7290 and int("110000", 9) == 65610
for v, n, Q, base9, dist in TABLE:
    assert n == 6307 + 7290 * v
    assert (dr(n), dr((n - 7) // 90), dr((n - 637) // 810), dr(v)) == (7, 7, 7, Q)
    assert b9(n) == base9 and b9(n - 6307) == dist and b9(n) % 1000 == 577
    d729 = ((n - 6307) // 729) % 9
    assert d729 == v % 9 and (d729 == Q or (Q == 9 and d729 == 0) or (v == 0 and Q == 0))
    assert (n // 729) % 9 == (v + 8) % 9

# period of Q on its run: 9 values of v = 65,610 in n, and not less
assert all(dr((n - 6307) // 7290) == dr((n + 65610 - 6307) // 7290) for n in range(6307 + 7290, 2000000, 7290))
assert all(not all(dr((n - 6307) // 7290) == dr((n + 7290 * p - 6307) // 7290) for n in range(6307 + 7290, 600000, 7290)) for p in range(1, 9))

# the whole step-10 stream: last four base-9 digits, period exactly 65,610; 7777_9 once per period
states = [(7 + 10 * k) % 6561 for k in range(6561)]
assert len(set(states)) == 6561 and (7 + 10 * 6561) % 6561 == states[0]
assert [lcm(10, 9 ** r) for r in (1, 2, 3, 4)] == [90, 810, 7290, 65610]
assert int("7777", 9) == 5740 and [k for k in range(6561) if states[k] == 5740] == [5166] and 7 + 10 * 5166 == 51667
assert (dr(51667), dr((51667 - 7) // 90), dr((51667 - 637) // 810)) == (7, 7, 9) and (51667 - 6307) % 7290 != 0
assert [b9(p) for p in (90, 810, 7290, 65610)] == [110, 1100, 11000, 110000]

# cross-harvest with 37 and 73
assert lcm(65610, 37, 73) == 65610 * 2701 == 177212610 == 7290 * 24309
assert factorint(177212610) == {2: 1, 3: 8, 5: 1, 37: 1, 73: 1}

# through the repo's EGOR engine
REGISTER = [6307 + 7290 * v for v in range(1, 10)]
e = Engine(":memory:")
for x in REGISTER:
    e.plant(x)
assert e.run(9) == 9
c = e.counts()
assert (c["processed"], c["comparisons"], c["population"], c["edges"], c["boundary"]) == (9, 27, 27, 27, 0), c
assert {(dr(x - 1), dr(x), dr(x + 1)) for x in REGISTER} == {(6, 7, 8)}
e.close()

print("fourth Q(n) = root of (n - 6307)/7290 on n = 6307 + 7290v: 0 1 2 3 4 5 6 7 8 9 1 2 (v = 0..11); period 65,610 = 110000 in base 9")
print("Q = 729s digit of n - 8577_9 (0 for 9); whole stream: 6,561 states once per 65,610; 7777_9 at n = 51667 (k = 5166)")
print("lcm(65610, 37, 73) = 177,212,610 = 7290 x 24,309; EGOR engine: 9 processed, 27 comparisons, population 27, edges 27, roots 6 7 8")
print("all assertions passed")
