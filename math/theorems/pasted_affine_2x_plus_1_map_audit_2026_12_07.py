# CLASS: AUDIT
"""
The owner's pasted analysis of the map f_n(x) = 2x + 1 (mod n) (2026-12-07, from another tool; the owner's lines):
  "f_n^m(x) = 2^m(x+1) - 1 (mod n) and tau o f_n o tau^-1 (y) = 2y (mod n) with tau(x) = x + 1 hold for all n >= 1, m >= 0."
  "For odd n, f_n^-1(y) = 2^-1 (y-1) (mod n), #Fix(f_n^m) = gcd(2^m - 1, n), per(x) = ord_{n/gcd(x+1,n)}(2), ord(f_n) = ord_n(2)."
  "f_9 = (1 3 7 6 4 9)(2 5)(8) of order 6 and all listed prime orders ord_p(2) for p in {3, 5, 7, 11, 13, 17, 19}."
  "Python script ... returning [[0, 1, 3, 7, 6, 4], [2, 5], [8]]."
  "Image of the successor cycle S(x) = x + 1: applying f_9 once across (1, ..., 9) produces the single 9-cycle
   (3 5 7 9 2 4 6 8 1), the conjugate shift f_9 o S o f_9^-1 (y) = y + 2 (mod 9). Iteration of f_9 itself splits Z/9Z into
   (1 3 7 6 4 9)(2 5)(8), ord(f_9) = 6."

RIGHT, every line (re-run below, by direct enumeration, not from the closed forms):
  closed form and conjugacy: every n = 1..120, m = 0..40, every x; conjugacy for every n = 1..200.
  odd n: the inverse formula, #Fix(f^m) = gcd(2^m - 1, n) (also right for even n, since 2^m - 1 is odd), the period formula
    for every x, ord(f_n) = ord_n(2), for every odd n <= 199.
  mod 9: in labels 1..9 the cycles are (1 3 7 6 4 9)(2 5)(8); in labels 0..8 (9 written as 0) the script's list is exactly
    [[0, 1, 3, 7, 6, 4], [2, 5], [8]]; order lcm(6, 2, 1) = 6 = ord_9(2). Both labelings are checked (with 0 and without 0).
  prime table: ord_p(2) = 2, 4, 3, 10, 12, 8, 18 for p = 3, 5, 7, 11, 13, 17, 19; f_p is the fixed point x = p - 1 plus
    (p - 1)/ord cycles of length ord.
  bridge: f_9 o S o f_9^-1 (y) = y + 2 for all y; f_9 applied to 1..9 gives 3 5 7 9 2 4 6 8 1, which is one 9-cycle of y -> y + 2.
  The "successor-pair operator" of the previous table: its formula is not shown in the paste; read as x + (x + 1) it is
    2x + 1 = f_n(x), and the bridge above is then exact.

BUILT ON THE REPO:
  * The owner's order table (pasted_order_of_2_table_built_2026_12_04.py): ord_n(2) = 6, 36, 9, 54, 36, 36, 108 for
    n = 9, 37, 73, 81, 333, 2701, 2997. Here ord(f_n) is those same numbers, and each f_n cycle length divides them:
    f_n is the doubling map of that table moved one step (y = x + 1), so the table IS the cycle structure of f_n.
  * The owner's doubling chain 1 -> 2 -> 4 -> 8 -> 7 -> 5 mod 9 (ledger t387 on, handoff 5.4): the 6-cycle of f_9 is that
    chain shifted by one, (1 3 7 6 4 9) + 1 = (2 4 8 7 5 1) -- the chain rotated to start at 2; the 2-cycle (2 5) + 1 =
    (3 6) and the fixed point 8 + 1 = 9 = 0 are the 3-6 pair and the 9 of the trinity {3, 6, 9}.
  * ord_73(2) = 9 and 2^9 - 1 = 511 = 7 x 73 (ledger t465): Fix(f_73^9) = gcd(511, 73) = 73, every point; f_73 has the fixed
    point 72 and eight 9-cycles (the eight 9-cycles of handoff 8.6).
  * The Sophie Germain map 2x + 1 of the finite-dynamics skill: f_37 is one fixed point (36) and one 36-cycle, because 2 is a
    primitive root mod 37; f_333 and f_2701 follow from the CRT product of f_9 / f_37 / f_73.
  * The 137-map x -> 26x mod 37 (order 3) is a different map; f_37 has order 36.

FALSIFICATION: any assertion failing.
"""
from math import gcd, lcm

from sympy import n_order


def f(n, x):
    return (2 * x + 1) % n


def cycles_of(n, labels, rep=lambda v: v):
    """Cycle decomposition of f_n on the label set; `rep` writes a residue as its label (9 for 0 in the labels 1..9).
    For even n the map is not a permutation: preperiodic points are skipped."""
    seen, out = set(), []
    for start in labels:
        if start in seen:
            continue
        cyc, x = [start], rep(f(n, start))
        while x != start and x not in seen and x not in cyc:
            cyc.append(x)
            x = rep(f(n, x))
        if x == start:
            out.append(cyc)
        seen.update(cyc)
    return out


# ---- closed form and conjugacy, by direct iteration
for n in range(1, 121):
    for x in range(n):
        y = x
        for m in range(41):
            assert y == (2 ** m * (x + 1) - 1) % n
            y = f(n, y)
for n in range(1, 201):
    assert all((f(n, (y - 1) % n) + 1) % n == 2 * y % n for y in range(n))                # tau f tau^-1 (y) = 2y

# ---- odd n: inverse, fixed points, periods, order
odd = list(range(1, 200, 2))
for n in odd:
    inv2 = pow(2, -1, n) if n > 1 else 0
    assert all(f(n, inv2 * (y - 1) % n) == y % n for y in range(n)) and all(inv2 * (f(n, x) - 1) % n == x % n for x in range(n))
    order = n_order(2, n) if n > 2 else 1
    assert all(pow(2, m, n) != 1 for m in range(1, order)) and pow(2, order, n) == 1 % n
    lens = []
    for x in range(n):
        k, y = 1, f(n, x)
        while y != x:
            y, k = f(n, y), k + 1
        g = n // gcd(x + 1, n)
        assert k == (n_order(2, g) if g > 2 else 1)                                       # per(x) = ord_{n/gcd(x+1,n)}(2)
        lens.append(k)
    assert lcm(*lens) == order                                                            # ord(f_n) = ord_n(2)
for n in range(1, 121):                                                                   # Fix(f^m), also for even n
    for m in range(0, 31):
        fixed = 0
        for x in range(n):
            y = x
            for _ in range(m):
                y = f(n, y)
            fixed += y == x
        assert fixed == gcd(2 ** m - 1, n) if m else fixed == n
assert [len({f(n, x) for x in range(n)}) for n in (2, 4, 6, 8, 10)] == [1, 2, 3, 4, 5]   # even n: not injective, image n/2

# ---- modulo 9, both labelings
c1 = cycles_of(9, range(1, 10), rep=lambda v: v or 9)
assert c1 == [[1, 3, 7, 6, 4, 9], [2, 5], [8]] and lcm(*map(len, c1)) == 6 == n_order(2, 9)
c0 = cycles_of(9, range(9))
assert c0 == [[0, 1, 3, 7, 6, 4], [2, 5], [8]]                                            # the script's output
assert [[(x - 1) % 9 + 1 for x in cyc] for cyc in c0] == [[9, 1, 3, 7, 6, 4], [2, 5], [8]]   # same cycles, 0 written as 9

# ---- prime table
orders = {3: 2, 5: 4, 7: 3, 11: 10, 13: 12, 17: 8, 19: 18}
for p, o in orders.items():
    assert n_order(2, p) == o
    cs = cycles_of(p, range(p))
    assert sorted(map(len, cs)) == [1] + [o] * ((p - 1) // o) and [p - 1] in cs and lcm(*map(len, cs)) == o

# ---- bridge to the successor
S = lambda x: (x + 1) % 9
finv = lambda y: 5 * (y - 1) % 9                                                           # 2^-1 = 5 mod 9
assert all(f(9, finv(y)) == y % 9 for y in range(9))
assert all(f(9, S(finv(y))) == (y + 2) % 9 for y in range(9))                              # f S f^-1 (y) = y + 2
img = [f(9, x) % 9 for x in range(1, 10)]
assert [v if v else 9 for v in img] == [3, 5, 7, 9, 2, 4, 6, 8, 1]
assert [img[(i + 1) % 9] for i in range(9)] == [(v + 2) % 9 for v in img]                  # one 9-cycle of y -> y + 2
assert len({(3 + 2 * k) % 9 for k in range(9)}) == 9

# ---- built on the repo
repo_table = {9: 6, 37: 36, 73: 9, 81: 54, 333: 36, 2701: 36, 2997: 108}                  # owner's order-of-2 table
for n, o in repo_table.items():
    lens = {len(c) for c in cycles_of(n, range(n))}
    assert n_order(2, n) == o and lcm(*lens) == o and all(o % L == 0 for L in lens)        # ord(f_n) = the table; lengths divide it
assert [(x + 1) % 9 for x in (1, 3, 7, 6, 4, 9)] == [2, 4, 8, 7, 5, 1]                     # the 6-cycle + 1 = the owner's doubling chain
assert [pow(2, k, 9) for k in range(6)] == [1, 2, 4, 8, 7, 5] and [(x + 1) % 9 for x in (2, 5)] == [3, 6] and (8 + 1) % 9 == 0
assert 2 ** 9 - 1 == 511 == 7 * 73 and gcd(511, 73) == 73
c73 = cycles_of(73, range(73))
assert sorted(map(len, c73)) == [1] + [9] * 8 and [72] in c73
c37 = cycles_of(37, range(37))
assert sorted(map(len, c37)) == [1, 36] and [36] in c37                                    # Sophie Germain map 2x + 1 on GF(37)
assert lcm(*{len(c) for c in cycles_of(333, range(333))}) == 36 == lcm(6, 36)              # CRT: 333 = 9 x 37
assert {L: sum(1 for c in cycles_of(2701, range(2701)) if len(c) == L) for L in [1, 9, 36]} == {1: 1, 9: 8, 36: 73} and sum(L * k for L, k in {1: 1, 9: 8, 36: 73}.items()) == 2701
assert lcm(*{len(c) for c in cycles_of(2701, range(2701))}) == 36 == lcm(36, 9)            # CRT: 2701 = 37 x 73
assert 26 ** 3 % 37 == 1 and n_order(26, 37) == 3 and n_order(2, 37) == 36                 # the 137-map is another map (order 3)

if __name__ == "__main__":
    print("f_n(x) = 2x + 1: every line right; f_9 = (1 3 7 6 4 9)(2 5)(8) order 6; ord(f_n) = the owner's ord_n(2) table; "
          "f_9 S f_9^-1 = y + 2")
