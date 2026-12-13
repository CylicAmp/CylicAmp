# CLASS: COMPUTATION
"""
The owner, 2026-12-13: "run the tertiary level through EGOR with 7,290" -- after the audit of "EGOR -- Nested 9-cycle and the 810 carrier"
(pasted_egor_nested_9_cycle_810_audit_2026_12_13.py), where the level-3 period was corrected from 8,100 to 7,290.

THE TERTIARY LEVEL, built the way EGOR built the secondary from the primary:
  primary    P(n) = root of n, inputs n = 7 + 10k                       -> root 7 on n = 7 + 90t           (period 90)
  secondary  S(n) = root of t = (n - 7) / 90                            -> root 7 on n = 637 + 810u        (period 810)
  tertiary   T(n) = root of u = (n - 637) / 810                         -> repeats every 9 values of u     (period 7,290)
  The tertiary run starts at the triple-seven register 637 = 777 in base 9 (t = 7, the first secondary 7).

  u   n       P  S  T   base 9    n - 637 in base 9
  0   637     7  7  0   777       0
  1   1447    7  7  1   1877      1100
  2   2257    7  7  2   3077      2200
  3   3067    7  7  3   4177      3300
  4   3877    7  7  4   5277      4400
  5   4687    7  7  5   6377      5500
  6   5497    7  7  6   7477      6600
  7   6307    7  7  7   8577      7700
  8   7117    7  7  8   10677     8800
  9   7927    7  7  9   11777     11000     <- 777 again in the last three base-9 digits; 7927 - 637 = 7,290 = 11000 in base 9
  10  8737    7  7  1   12877     12100
  11  9547    7  7  2   14077     13200

RESULTS:
  * T(n) = the 81s digit of n - 637 in base 9 (0 where T is 9: u = 9 -> 11000), exactly as S(n) = the 9s digit of n - 7 -- each level reads the
    next base-9 digit of the distance from its seed (n - 637 = u x 1100 in base 9, since 810 = 1100 in base 9).
  * the 81s digit of n itself is (u + 7) by 9: 7 8 0 1 2 3 4 5 6 7 ... -- the seed's own 7 shifts it.
  * on the whole step-10 stream n = 7 + 10k, the last three base-9 digits of n run through all 729 states once every 729 steps (10 is invertible
    by 729), so the three-level register repeats exactly every 7,290 = lcm(10, 729) = 10 x 9^3 = 11000 in base 9. Levels 1 and 2 are
    lcm(10, 9) = 90 and lcm(10, 81) = 810. The 777 state comes at k = 63, n = 637, and again every 7,290: 637, 7927, 15217, ...
  * cross-harvest with 37 and 73: lcm(7290, 37, 73) = 7290 x 2701 = 19,690,290 = 810 x 24,309 = 2 x 3^6 x 5 x 37 x 73.
  * through the repo's EGOR engine (egor_engine.py: operators in n - 1, normal n, out n + 1; accept x > 0): the nine register values of one
    tertiary cycle (u = 1..9) planted and run -- 9 processed, 27 comparisons, population 27 (each value and its two neighbours), 27 edges,
    0 boundary. The three surfaces of every register value have roots 6, 7, 8: in -> 6, normal -> 7, out -> 8.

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


TABLE = [(0, 637, 0, 777, 0), (1, 1447, 1, 1877, 1100), (2, 2257, 2, 3077, 2200), (3, 3067, 3, 4177, 3300), (4, 3877, 4, 5277, 4400),
         (5, 4687, 5, 6377, 5500), (6, 5497, 6, 7477, 6600), (7, 6307, 7, 8577, 7700), (8, 7117, 8, 10677, 8800), (9, 7927, 9, 11777, 11000),
         (10, 8737, 1, 12877, 12100), (11, 9547, 2, 14077, 13200)]
assert 7 + 90 * 7 == 637 == int("777", 9) and 810 == int("1100", 9) and 7290 == int("11000", 9)
for u, n, T, base9, dist in TABLE:
    assert n == 637 + 810 * u and dr(n) == 7 and dr((n - 7) // 90) == 7 and dr(u) == T
    assert b9(n) == base9 and b9(n - 637) == dist
    d81 = ((n - 637) // 81) % 9
    assert d81 == u % 9 and (d81 == T or (T == 9 and d81 == 0) or (u == 0 and T == 0))
    assert (n // 81) % 9 == (u + 7) % 9
    assert b9(n) % 1000 == 777 if u % 9 == 0 else b9(n) % 1000 != 777

# period of T on its run: 9 values of u = 7,290 in n, and not less
assert all(dr((n - 637) // 810) == dr((n + 7290 - 637) // 810) for n in range(637 + 810, 200000, 810))
assert all(not all(dr((n - 637) // 810) == dr((n + 810 * p - 637) // 810) for n in range(637 + 810, 60000, 810)) for p in range(1, 9))

# the whole step-10 stream: last three base-9 digits, period exactly 7,290
states = [(7 + 10 * k) % 729 for k in range(729)]
assert len(set(states)) == 729 and (7 + 10 * 729) % 729 == states[0]
assert [lcm(10, 9 ** r) for r in (1, 2, 3)] == [90, 810, 7290] == [10 * 9 ** r for r in (1, 2, 3)]
assert [k for k in range(729) if states[k] == 637] == [63] and 7 + 10 * 63 == 637
assert [637 + 7290 * j for j in range(3)] == [637, 7927, 15217] and all(b9(637 + 7290 * j) % 1000 == 777 for j in range(50))

# cross-harvest with 37 and 73
assert lcm(7290, 37, 73) == 7290 * 2701 == 19690290 == 810 * 24309
assert factorint(19690290) == {2: 1, 3: 6, 5: 1, 37: 1, 73: 1}

# through the repo's EGOR engine
REGISTER = [637 + 810 * u for u in range(1, 10)]
e = Engine(":memory:")
for v in REGISTER:
    e.plant(v)
assert e.run(9) == 9
c = e.counts()
assert (c["processed"], c["comparisons"], c["population"], c["edges"], c["boundary"]) == (9, 27, 27, 27, 0), c
surfaces = {(dr(v - 1), dr(v), dr(v + 1)) for v in REGISTER}
assert surfaces == {(6, 7, 8)}
e.close()

print("tertiary T(n) = root of (n - 637) / 810 on n = 637 + 810u: 0 1 2 3 4 5 6 7 8 9 1 2 (u = 0..11); period 7,290 = 11000 in base 9")
print("T = 81s digit of n - 777_9 (0 for 9), as S = 9s digit of n - 7; whole stream: 729 states once per 7,290; 777 at 637, 7927, 15217")
print("lcm(7290, 37, 73) = 19,690,290 = 810 x 24,309; EGOR engine: 9 processed, 27 comparisons, population 27, edges 27, roots 6 7 8")
print("all assertions passed")
