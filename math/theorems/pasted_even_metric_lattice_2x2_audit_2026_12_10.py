# CLASS: AUDIT
"""
Audit of the pasted "Structural Audit & Mathematical Synthesis: The Decadic Even Metric Lattice & The 2 x 2 Matrix / Graph Coupling" (owner's message, 2026-12-10; kept as given in
records/pasted_even_metric_lattice_2x2_as_given_2026_12_10.md). HARVEST 045, which the paste cites, is not in the repository; its group G_48 is rebuilt here from the three generators the paste gives.

RIGHT (re-run):
  * distances to the nearer end of [0, 10]: 2, 4, 4, 2 for 2, 4, 6, 8; sigma(x) = 10 - x pairs 2 <-> 8 and 4 <-> 6; {2, 4, 6, 8} = {+-2, +-4} mod 10.
  * M = [[2, 4], [6, 8]]: trace 10 (1 mod 9), anti-trace 4 + 6 = 10, det = -8 = 2 mod 10 = 1 mod 9 = 29 mod 37, so M is invertible mod 9.
  * characteristic polynomial x^2 - 10x - 8, and mod 9 it is x^2 - x + 1 = Phi_6(x); by Cayley-Hamilton M^2 = M - I and M^3 = -I (mod 9), so M has order exactly 6 in GL_2(Z/9Z).
  * the odd / even table: distances 1, 3, 5, 3, 1 and 2, 4, 4, 2; 5 is the only self-dual digit; every dual pair sums to 10; both step by 2.
  * the generators S, J, B of HARVEST 045 generate a group of order 48 mod 9 (rebuilt here); M mod 9 = [[2, 4], [-3, -1]]; M_sym = [[2, 5], [5, 8]] and M_skew = [[0, 8], [1, 0]] = J^-1 (mod 9), with 1/2 = 5.
FAULTS THAT CHANGE A NUMBER OR A STATEMENT:
  1. "P(x) = x^2 - 8 = x^2 - 2 (mod 10)": -8 = 2 (mod 10), so it is x^2 + 2 (x^2 - 2 is x^2 + 8).
  2. "odds occupying the unit-coprime positions": the units mod 10 are 1, 3, 7, 9; the odd digit 5 is a zero divisor (5 x 2 = 0), like the evens.
  3. "M decomposes directly across the J, S, B basis": three matrices cannot span the 2 x 2 matrices mod 9, and M is not in their span (the diagonal of a S + b J + c B is (c, -c), M's is (2, 8)).
     With I added, I, S, J, B are a basis of the 2 x 2 matrices mod 9 (their determinant is 49 = 4 mod 9, a unit) and M = 5 I + 8 S + 8 J + 6 B (mod 9), uniquely (8 J = J^-1). The paste shows only the
     split M = M_sym + M_skew.
  4. "the symplectic rotation J governing the quarter-turn phase in the G_48 orbit": M is not an element of G_48 (the 48 elements were listed; M is not among them). The order does not exclude it: 6 divides 48 and G_48 has two elements of order 6, but both have trace 7 mod 9 and M has trace 10 = 1 mod 9.
  5. "lambda^6 = 1 (mod 9)" read as a statement about roots: x^2 - x + 1 has no root mod 9 (only 2 mod 3, which does not lift). What is true is M^6 = I (mod 9), from Cayley-Hamilton.
"""
import math

import sympy

m = 9


def mul(A, B, mod=m):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % mod for j in range(2)) for i in range(2))


def red(A, mod=m):
    return tuple(tuple(v % mod for v in r) for r in A)


I = ((1, 0), (0, 1))
S, J, B = ((0, 1), (1, 0)), ((0, 1), (8, 0)), ((1, 4), (4, 8))
M = ((2, 4), (6, 8))

# ---- section 1
assert [min(x, 10 - x) for x in (2, 4, 6, 8)] == [2, 4, 4, 2] and [10 - x for x in (2, 4)] == [8, 6]
assert {(0 + s * k) % 10 for k in (2, 4) for s in (1, -1)} == {2, 4, 6, 8}

# ---- section 2
tr, anti, det = 2 + 8, 4 + 6, 2 * 8 - 4 * 6
assert (tr, tr % 9, anti, det) == (10, 1, 10, -8) and (det % 10, det % 9, det % 37) == (2, 1, 29)
x = sympy.symbols("x")
P = sympy.Matrix(M).charpoly(x).as_expr()
assert sympy.expand(P - (x ** 2 - 10 * x - 8)) == 0
coeffs = sympy.Poly(P, x).all_coeffs()
assert [c % 10 for c in coeffs] == [1, 0, 2] and [c % 10 for c in (1, 0, -2)] == [1, 0, 8]          # fault 1: x^2 + 2 mod 10; x^2 - 2 would be x^2 + 8
assert [c % 9 for c in coeffs] == [1, 8, 1] == [c % 9 for c in sympy.Poly(sympy.cyclotomic_poly(6, x), x).all_coeffs()]          # Phi_6 = x^2 - x + 1
M9 = red(M)
M2, M3 = mul(M9, M9), mul(mul(M9, M9), M9)
assert M2 == red(((M9[0][0] - 1, M9[0][1]), (M9[1][0], M9[1][1] - 1))) and M3 == ((8, 0), (0, 8))                      # M^2 = M - I, M^3 = -I
order, X = 1, M9
while X != I:
    X = mul(X, M9)
    order += 1
assert order == 6
assert [r for r in range(9) if (r * r - r + 1) % 9 == 0] == [] and [r for r in range(3) if (r * r - r + 1) % 3 == 0] == [2]   # fault 5: no root mod 9

# ---- section 3
odd, even = [1, 3, 5, 7, 9], [2, 4, 6, 8]
assert [min(v, 10 - v) for v in odd] == [1, 3, 5, 3, 1] and [v for v in odd if v == 10 - v] == [5]
assert all(v + (10 - v) == 10 for v in odd + even) and abs(3 - 1) == 2 == abs(4 - 2)
units = [v for v in range(10) if math.gcd(v, 10) == 1]
assert units == [1, 3, 7, 9] and 5 not in units and (5 * 2) % 10 == 0                                                       # fault 2
assert all(math.gcd(v, 10) > 1 for v in even)

# ---- section 4
G = {I}
frontier = [I]
while frontier:
    nxt = []
    for g in frontier:
        for h in (S, J, B):
            y = mul(g, h)
            if y not in G:
                G.add(y)
                nxt.append(y)
    frontier = nxt
assert len(G) == 48 and M9 not in G                                                                                        # fault 4
assert M9 == ((2, 4), (6, 8)) and red(((2, 4), (-3, -1))) == M9
half = pow(2, -1, 9)
assert half == 5
Msym = red(tuple(tuple(half * (M[i][j] + M[j][i]) for j in range(2)) for i in range(2)))
Mskew = red(tuple(tuple(half * (M[i][j] - M[j][i]) for j in range(2)) for i in range(2)))
Jinv = next(g for g in G if mul(g, J) == I)
assert Msym == ((2, 5), (5, 8)) and red(tuple(tuple(5 * v for v in r) for r in ((4, 1), (1, 7)))) == Msym
assert Mskew == ((0, 8), (1, 0)) == Jinv and red(tuple(tuple(8 * v for v in r) for r in J)) == Jinv
assert red(tuple(tuple(Msym[i][j] + Mskew[i][j] for j in range(2)) for i in range(2))) == M9
orders = {}
for g in (S, J, B):
    k, X = 1, g
    while X != I:
        X = mul(X, g)
        k += 1
    orders[g] = k
assert (orders[S], orders[J], orders[B]) == (2, 4, 4)
def order_of(g):
    k, X = 1, g
    while X != I:
        X = mul(X, g)
        k += 1
    return k
six = [g for g in G if order_of(g) == 6]
assert len(six) == 2 and {(g[0][0] + g[1][1]) % 9 for g in six} == {7} and (M9[0][0] + M9[1][1]) % 9 == 1               # fault 4: why M is not one of them
# fault 3: M is not in the span of S, J, B; with I the four are a basis and the coordinates are unique
assert not any(red(tuple(tuple(a * S[i][j] + b * J[i][j] + c * B[i][j] for j in range(2)) for i in range(2))) == M9 for a in range(9) for b in range(9) for c in range(9))
V = sympy.Matrix([[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 8, 0], [1, 4, 4, 8]]).T
assert V.det() == 49 and 49 % 9 == 4 and math.gcd(49, 9) == 1
coef = list(V.inv_mod(9) * sympy.Matrix([2, 4, 6, 8]) % 9)
assert coef == [5, 8, 8, 6]
combo = red(tuple(tuple(5 * I[i][j] + 8 * S[i][j] + 8 * J[i][j] + 6 * B[i][j] for j in range(2)) for i in range(2)))
assert combo == M9
print("M mod 9 has order 6, is not in G_48 (order 48); M = 5I + 8S + 8J + 6B (mod 9); P mod 10 = x^2 + 2; 5 is not a unit mod 10")
print("all assertions passed")
