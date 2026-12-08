# CLASS: AUDIT
"""
The owner's pasted "PROVEN (ARITHMETIC & DYNAMICS)" list (2026-12-08, from the owner's own tool), on Z/999 with
T = multiplication by 111, R = rotation of the three digits of a block (abc -> bca), A = I + T + T^2 (a multiplier), the group
<R, A>, and the depth d_T(x) = least k with T^k(x) = 0.  The owner's lines this file checks:
  "Nilpotence: T^3 = 111^3 == 0 mod 999; T^2 == 333 mod 999."
  "Exact Accumulation-Inversion: A = 445 mod 999, A^-1 = I - T = 889 mod 999, with 445 * 889 == 1 mod 999."
  "State-space contraction depth census: 1 + 110 + 222 + 666 = 999."
  "Rotation quotient: 9 fixed + 330 size-3 orbits = 339 orbits."
  "CRT decomposition under <R, A>: 7 orbits mod 27 x 13 orbits mod 37 = 91 joint orbits."
  "Joint orbit partition: 3(1) + 38(3) + 26(9) + 24(27) = 999."
  "Joint depth distribution: Depth 0: 1, Depth 1: 38, Depth 2: 26, Depth 3: 26 (total 91)."
  "Regeneration order: ord_999(445) = 9; period_A(x) = 3^{d_T(x)-1} for all x != 0."
  "Prime engine contraction periods: 36 -> 6 -> 2 -> 1."
  "Zero-detection criteria: T(P_m) = 0 <=> m == 4 mod 6; T^2(P_m) = 0 <=> m == 0 mod 2."

RIGHT, every line, by brute force over all 999 residues (not from the closed forms):
  111^2 = 12321 = 12 x 999 + 333, 333 x 111 = 36963 = 37 x 999, so 111^3 = 1,367,631 = 37^2 x 999 = 1369 x 999: T^3 = 0, T^2 = 333; A = 1 + 111 + 333 = 445; (1 + T + T^2)(1 - T) = 1 - T^3 = 1
  so A^-1 = 1 - 111 = 889 and 445 x 889 = 395,605 = 396 x 999 + 1.
  Depths (with 0 / without 0): 1 / 0 at depth 0, 110 at depth 1, 222 at depth 2, 666 at depth 3: 999 with 0, 998 without.
  R is x -> 10x mod 999 (10 x abc = bca + 999a): 9 fixed points (the multiples of 111) and 330 3-cycles: 339 orbits with 0, 338 without.
  <R, A> orbits on Z/999: 91 (90 without the orbit {0}); sizes 3 x 1, 38 x 3, 26 x 9, 24 x 27; by depth 1, 38, 26, 26.
  ord_999(445) = 9; the period of x under A is 3^(d - 1) for every x != 0 (d = 1, 2, 3 gives 1, 3, 9).
  Periods 36, 6, 2, 1 are ord_999(2), ord_9(2), ord_3(2), ord_1(2): T^k(c 2^m + d) depends on the exponent m only through 2^m
  mod 999 / 9 / 3 / 1.
  Zero detection: T(x) = 0 iff 9 | x and T^2(x) = 0 iff 3 | x. For P_m = 2^m + 2 (a reading: P_m is not defined in the paste) 9 | P_m iff
  m = 4 mod 6 and 3 | P_m iff m is even: both lines right for m = 0..599.

WHY (one fact, new to the file): 999 = 27 x 37 and 111 = 3 x 37, so under CRT T = (x3, 0): it is multiplication by 3 on Z/27 and zero on
  Z/37; T^3 = 0 is 3^3 = 27 = 0. A = (13, 1) (1 + 3 + 9 = 13 mod 27; A = 1 mod 37), R = (10, 10), and A^3 = (10, 1) so the group <R, A>
  is the full product <13> x <10> (order 9 x 3 = 27): orbits are products, 7 x 13 = 91, and the 37-part is only ever rotated.

BUILT ON THE REPO:
  * T(n) = 111 n is the owner's repdigit nnn, "nnn = 111n = 37 x 3n" (theorem_435_equilibrium_projection_grid.py): T(1..9) = 111, 222, ..., 999
    and T(9) = 999 = 0, so the digit 9 is the first element T kills; T^2(n) = 333 n kills 3, 6, 9.
  * R = x10 and "blocks n = n (mod 999)" (panning_engine.py, 1000 = 1 mod 999): the sum of the 3-digit blocks of n and the rotation of a
    block are the same arithmetic; ABCABC = 1001 ABC = 2 ABC (mod 37) (abcabc_mod37_orbit.py) is R-invariance mod 37 seen from the other side.
  * The nilpotent ideal (3) of Z/9 and 6^2 = 0 (automorphic_orbit_ntt_audit.py, dr6_tensor_audit.py) is the image of T in Z/9: T mod 9 is
    multiplication by 3 on Z/9, T^2 = 0 there. ord_9(2) = 6 and ord_37(2) = 36 are the owner's order table (pasted_order_of_2_table_...);
    ord_999(2) = lcm(18, 36) = 36.
  * 999 = 27 x 37 = 3^3 x 37 is the factor of 10^3 - 1 the audit-chain skill uses for ord_p(10) = 3.

NOT RE-RUN (the paste labels these "REPORTED (NOT INDEPENDENTLY VERIFIED)"; each needs the archive): the SHA-256 hashes of the 3.22 MB payload,
  4,580 parent proof nodes, 11 dataset files, 1,075 harvested candidates, 269 support primes, 1,428 rules; and which P_m the two zero-detection
  lines are about.

FALSIFICATION: any assertion failing.
"""
import importlib.util
import pathlib
from math import gcd

from sympy import n_order

N = 999
T = lambda x: 111 * x % N
R = lambda x: 10 * x % N
A = lambda x: 445 * x % N
rot = lambda x: int(f"{x:03d}"[1:] + f"{x:03d}"[0])              # abc -> bca on the three-digit block

# ---- nilpotence, accumulation, inversion
assert pow(111, 2, N) == 333 and pow(111, 3, N) == 0 and 111 ** 2 == 12 * 999 + 333 and 333 * 111 == 37 * 999 and 111 ** 3 == 1367631 == 37 ** 2 * 999
assert all(T(T(x)) == 333 * x % N and T(T(T(x))) == 0 for x in range(N))
assert 1 + 111 + 333 == 445 and all(A(x) == (x + T(x) + T(T(x))) % N for x in range(N))
assert (1 - 111) % N == 889 and 445 * 889 == 395605 == 396 * 999 + 1 and 445 * 889 % N == 1
assert all(A(889 * x % N) == x and 889 * A(x) % N == x for x in range(N))

# ---- depth census (with and without 0)
depth = {}
for x in range(N):
    k, y = 0, x
    while y:
        y, k = T(y), k + 1
    depth[x] = k
census = [sum(1 for x in range(N) if depth[x] == d) for d in range(4)]
assert census == [1, 110, 222, 666] and sum(census) == 999 and sum(census) - 1 == 998
assert {x for x in range(N) if depth[x] <= 1} == {x for x in range(N) if x % 9 == 0}
assert {x for x in range(N) if depth[x] <= 2} == {x for x in range(N) if x % 3 == 0}
assert 111 == 3 * 37 and 999 == 27 * 37 and [T(n) for n in range(1, 10)] == [111 * n % N for n in range(1, 10)] and T(9) == 0

# ---- rotation quotient
assert all(rot(x) == R(x) for x in range(N)) and all(R(R(R(x))) == x for x in range(N))
fixed = [x for x in range(N) if R(x) == x]
assert fixed == [111 * k for k in range(9)] and (N - len(fixed)) % 3 == 0
assert (N - len(fixed)) // 3 == 330 and len(fixed) + 330 == 339 and (len(fixed) - 1) + 330 == 338


def orbits(maps):
    seen, out = set(), []
    for s in range(N):
        if s in seen:
            continue
        orb, todo = {s}, [s]
        while todo:
            x = todo.pop()
            for f in maps:
                y = f(x)
                if y not in orb:
                    orb.add(y)
                    todo.append(y)
        seen |= orb
        out.append(sorted(orb))
    return out


# ---- joint orbits under <R, A>
joint = orbits([R, A])
sizes = sorted(len(o) for o in joint)
assert len(joint) == 91 and sum(sizes) == 999
assert {s: sizes.count(s) for s in set(sizes)} == {1: 3, 3: 38, 9: 26, 27: 24}
assert 3 * 1 + 38 * 3 + 26 * 9 + 24 * 27 == 999 and 3 + 38 + 26 + 24 == 91
assert all(len({depth[x] for x in o}) == 1 for o in joint)                                  # depth is constant on an orbit
by_depth = [sum(1 for o in joint if depth[o[0]] == d) for d in range(4)]
assert by_depth == [1, 38, 26, 26] and sum(by_depth) == 91 and sum(by_depth[1:]) == 90      # 91 with {0}, 90 without

# ---- CRT: Z/999 = Z/27 x Z/37, T = (x3, 0), A = (13, 1), R = (10, 10), and the group is the product
assert 445 % 27 == 13 and 445 % 37 == 1 and 111 % 27 == 3 and 111 % 37 == 0 and 10 % 27 == 10
assert pow(13, 3, 27) == 10 and pow(10, 3, 27) == 1 and pow(10, 3, 37) == 1
e27 = 37 * pow(37, -1, 27)
assert e27 == 703 and e27 % 27 == 1 and e27 % 37 == 0 and 3 * e27 % N == 111                 # T = 3 e_27
def orbit_count(mod, mults):
    seen, c = set(), 0
    for s in range(mod):
        if s in seen:
            continue
        c += 1
        todo, orb = [s], {s}
        while todo:
            x = todo.pop()
            for m in mults:
                y = m * x % mod
                if y not in orb:
                    orb.add(y)
                    todo.append(y)
        seen |= orb
    return c
assert orbit_count(27, [10, 13]) == 7 and orbit_count(37, [10, 1]) == 13 and 7 * 13 == 91
assert pow(13, 3, 27) == 10 and (pow(13, 3, 27), 1) == (10, 1)                              # A^3 = (10, 1); R / A^3 = (1, 10): the product group

# ---- regeneration order and period of A
assert gcd(445, N) == 1 and n_order(445, N) == 9 and pow(445, 9, N) == 1 and all(pow(445, k, N) != 1 for k in range(1, 9))
for x in range(1, N):
    k, y = 1, A(x)
    while y != x:
        y, k = A(y), k + 1
    assert k == 3 ** (depth[x] - 1), (x, k, depth[x])
assert [3 ** (d - 1) for d in (1, 2, 3)] == [1, 3, 9]

# ---- periods 36 -> 6 -> 2 -> 1 and the zero-detection lines
assert [n_order(2, m) for m in (999, 9, 3)] == [36, 6, 2] and n_order(2, 27) == 18 and n_order(2, 37) == 36
assert (n_order(2, 27) * n_order(2, 37)) // gcd(n_order(2, 27), n_order(2, 37)) == 36
def min_period(f, span=400):
    return next(p for p in range(1, span) if all(f(m) == f(m + p) for m in range(span)))
for k, per in enumerate((36, 6, 2, 1)):                                                    # T^k(c 2^m + d), as a function of m
    assert min_period(lambda m, k=k: (111 ** k * (pow(2, m, N) + 2)) % N) == per
P = lambda m: 2 ** m + 2                                                                   # a reading, not given in the paste
assert all((T(P(m) % N) == 0) == (m % 6 == 4) for m in range(600)) and all((T(T(P(m) % N)) == 0) == (m % 2 == 0) for m in range(600))
assert all((P(m) % 9 == 0) == (m % 6 == 4) and (P(m) % 3 == 0) == (m % 2 == 0) for m in range(600))

# ---- built on the repo
spec = importlib.util.spec_from_file_location("pe", pathlib.Path(__file__).resolve().parents[2] / "panning_engine.py")
PE = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PE)
assert all(PE.blocks(n) % 999 == n % 999 for n in list(range(0, 5000)) + [14134725141, 10 ** 30 + 7])      # 1000 = 1 mod 999
assert all(1001 * abc % 37 == 2 * abc % 37 for abc in range(1000)) and all(rot(x) % 37 == 10 * x % 37 for x in range(N))
assert all(T(x) % 9 == (3 * x) % 9 for x in range(N)) and all(T(T(x)) % 9 == 0 for x in range(N))   # T mod 9 = x3 on Z/9, T^2 = 0

if __name__ == "__main__":
    print("PROVEN list right on all 999 residues: T^3 = 0, A = 445, A^-1 = 889, depths 1/110/222/666, 339 R-orbits, 91 joint orbits "
          "(3/38/26/24 by size, 1/38/26/26 by depth), ord(445) = 9, periods 36/6/2/1; T = (x3, 0) on Z/27 x Z/37")
