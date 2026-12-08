# CLASS: AUDIT
"""
The owner's pasted analysis "112 -- 212 -- 307 -- 312 -- 412" (2026-12-08, from the owner's own tool): the progression 157, 257, 307, 357, 457
shifted by -45 (307 kept), with the digital roots, residues mod 37, equilibria, factorizations, quarters, grids and the permutation set
{112, 121, 211}. The owner's lines this file checks:
  "157 -45 112 DR 4 mod 37 1 | 257 -45 212 DR 5 mod 37 27 | 307 0 307 DR 1 mod 37 11 | 357 -45 312 DR 6 mod 37 16 | 457 -45 412 DR 7 mod 37 5"
  "157 + 457 = 257 + 357 = 614; 112 + 412 = 212 + 312 = 524; 614 - 524 = 90. The new equilibrium is 262 = 307 - 45 = 2 x 131."
  "112, 212, 312, 412 divided by 4: 28, 53, 78, 103 (DR 1, 8, 6, 4); 28 -> 53 -> 78 -> 103, Delta = 25; 28 + 103 = 131 = 53 + 78, 131 = p_32."
  "Four-term sum 1228 / 1048, DR 4, mod 37 7 / 12; 1228 = 4 x 307, 1048 = 8 x 131."
  "Retaining 307: 195, 95, 0, 5, 105. The consecutive gaps are 100, 95, 5, 100 with 95 + 5 = 100."
  "Five-term comparison: 157, 257, 121, 357, 457 = 1349 = 19 x 71; 112, 212, 307, 312, 412 = 1355 = 5 x 271; difference +6; 186 - 4(45) = 6."
  "112 = 111 + 1, 112 = 1 (mod 37). 112, 121, 211: DR 4, 4, 4; mod 37: 1, 10, 26. {112, 121, 211} mod 37 = {1, 10, 26}: the order-three
   subgroup. 112 -> 121 -> 211 -> 112, then x10: 1 -> 10 -> 26 -> 1. PROVEN: Digit rotation corresponds exactly to multiplication by 10 modulo 37."

RIGHT, every number (recomputed below, nothing taken from the paste): all residues, digital roots, sums, factorizations, quarters, gaps and the
  three sums 614 / 524 / 90; 131 = p_32; 262 = 2 x 131 = 307 - 45; 1228 = 4 x 307 and 1048 = 8 x 131; the gaps 100, 95, 5, 100.
  Forced (true of any progression with these differences, not findings): the two folded sums equal because 28, 53, 78, 103 is an arithmetic
  progression (difference 100/4 = 25), so first + last = second + third = 131 = 524/4; the digital roots are kept because 45 = 9 x 5.
  Not forced: that 131 is prime, and p_32.

TWO READINGS THAT CHANGE A NUMBER:
  1. The "original" middle term. Sections 1 to 5 take the original to be 157, 257, 307, 357, 457 (307 shifted by 0); section 6 takes it to be
     157, 257, 121, 357, 457. The sums depend on which: with 121 the original sums to 1349 = 19 x 71 and the difference is +6 = 186 - 4 x 45;
     with 307 the original sums to 1535 = 5 x 307 and the difference is -180 = -4 x 45, the new sum 1355 = 5 x 271 and its mean 271 = 307 - 36.
     Both computations are right; they are about different originals. The five-term row of section 6 is the one with 121.
  2. "Digit rotation corresponds exactly to multiplication by 10 modulo 37." Right for three-digit blocks, and for every length divisible by 3:
     10 x abc = bca + 999a and 999 = 27 x 37. Wrong for every other length: all 900 three-digit numbers (1000 strings) and all 900,000
     six-digit numbers (10^6 strings) satisfy rot(x) = 10x mod 37, but NO four-digit number does (0 of 9000; 0 of 90 two-digit, 0 of 90,000
     five-digit): rot(x) - 10x = -(10^L - 1) a for the leading digit a, 37 is prime, a is 1..9, and 37 divides 10^L - 1 only when 3 | L
     (ord_37(10) = 3). The four-digit 1121 -> 1211 is 27, while 10 x 1121 is 36.
     (The paste's "1121" in the chain reads as the return to 112 followed by its residue 1.)

BUILT ON THE REPO:
  * {112, 121, 211} mod 37 = {1, 10, 26} = IC, the cube roots of 1 (README result 2; the 12 orbits of the 137-map, heartbeat_3cycle.py). The
    three arrangements of the digits 1, 1, 2 sum to 111 x (1 + 1 + 2) = 444 = 12 x 37, and 1 + 10 + 26 = 37: the cycle sums of
    basin_sum_wraparound_gf37.py (every cycle adds to 37 or 74).
  * 112 = 1 + 111 = 1 + T(1) with T = 111 (the Z/999 file of 2026-12-08, pasted_nilpotent_111_mod_999_audit_...): the rotation R = x10 is the
    same x10 mod 37, and mod 999 it is the rotation of the three digits; A(1) = 1 + 111 + 333 = 445 = 1 + 111 + 333.
  * 307 is an element of the owner's group H = <10, 64> = {1, 10, 64, 73, 100, 307} mod 333 (handoff section 8.2, the Michael-prime group); the
    end gaps of the shifted progression, 100, are also in H, and 307 = 11 mod 37, in NEG_H = {11, 27, 36}, as 212 = 27 is: H mod 37 is the
    order-6 group {+-1, +-10, +-26} = IC + NEG_H, and the residues 1, 27, 11 of 112, 212, 307 all lie in it.
  * Framework run on every number (.claude/skills/gf37-audit/audit.py, full output in records/gf37_audit_112_212_307_312_412_2026_12_08.txt):
    131 is a Sophie Germain prime (2 x 131 + 1 = 263), a sexy prime with 137 (131 + 6) and a cousin with 127; 53 = 212/4 is a Sophie Germain
    prime (107); 307 is a cousin (311) and sexy (313) prime, not twin; 157, 257, 457 are prime.

FALSIFICATION: any assertion failing.
"""
import pathlib
import sys
from math import prod

from sympy import factorint, isprime, prime, primepi

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / ".claude" / "skills"))
import gf37 as G                                                              # the repo's own orbit and digital-root definitions

dr = lambda n: 1 + (n - 1) % 9
M = lambda n: n % 37

# ---- 1. parallel progression
orig = [157, 257, 307, 357, 457]
new = [112, 212, 307, 312, 412]
assert [b - a for a, b in zip(orig, new)] == [-45, -45, 0, -45, -45]
assert [dr(x) for x in orig] == [dr(x) for x in new] == [4, 5, 1, 6, 7] and 45 == 9 * 5
assert [M(x) for x in new] == [1, 27, 11, 16, 5]
assert all(G.dr(x) == dr(x) for x in orig + new)

# ---- 2. equilibria
assert 157 + 457 == 257 + 357 == 614 and 112 + 412 == 212 + 312 == 524 and 614 - 524 == 90 == 2 * 45
assert 524 // 2 == 262 == 307 - 45 == 2 * 131 and isprime(131) and dr(307) == dr(262) == 1

# ---- 3. factorizations and quarters
assert factorint(112) == {2: 4, 7: 1} and factorint(212) == {2: 2, 53: 1} and factorint(312) == {2: 3, 3: 1, 13: 1} and factorint(412) == {2: 2, 103: 1}
q = [x // 4 for x in (112, 212, 312, 412)]
assert q == [28, 53, 78, 103] and all(x % 4 == 0 for x in (112, 212, 312, 412)) and [dr(x) for x in q] == [1, 8, 6, 4]
assert [b - a for a, b in zip(q, q[1:])] == [25, 25, 25] and 100 // 4 == 25
assert 28 + 103 == 53 + 78 == 131 == 524 // 4 and prime(32) == 131 and primepi(131) == 32
assert isprime(53) and isprime(103) and not isprime(28) and not isprime(78)

# ---- 4. two equilibrium grids
assert (614 * 2, 524 * 2) == (1228, 1048) and (dr(1228), dr(1048)) == (4, 4) and (M(1228), M(1048)) == (7, 12)
assert 1228 == 4 * 307 and 1048 == 8 * 131 and isprime(307) and (307 - 45) * 2 == 524

# ---- 5. retaining 307
assert [307 - 112, 307 - 212, 307 - 307, 312 - 307, 412 - 307] == [195, 95, 0, 5, 105]
assert [b - a for a, b in zip(new, new[1:])] == [100, 95, 5, 100] and 95 + 5 == 100

# ---- 6. five-term comparison, both readings of the original
row6_orig, mid_orig = [157, 257, 121, 357, 457], [157, 257, 307, 357, 457]
assert sum(row6_orig) == 1349 == 19 * 71 and sum(new) == 1355 == 5 * 271 and sum(new) - sum(row6_orig) == 6 == 186 - 4 * 45
assert 307 - 121 == 186 and factorint(1349) == {19: 1, 71: 1} and factorint(1355) == {5: 1, 271: 1} and isprime(271)
assert sum(mid_orig) == 1535 == 5 * 307 and sum(new) - sum(mid_orig) == -180 == -4 * 45 and 1355 // 5 == 271 == 307 - 36
assert sum(new) / 5 == 271 and sum(mid_orig) / 5 == 307 and 4 * 45 / 5 == 36

# ---- 7. modular harvest
assert 112 == 111 + 1 and 111 == 3 * 37 and M(112) == 1
perm = sorted({int("".join(p)) for p in __import__("itertools").permutations("112")})
assert perm == [112, 121, 211] and [dr(x) for x in perm] == [4, 4, 4] and [M(x) for x in perm] == [1, 10, 26]
assert {M(x) for x in perm} == {x for x in range(1, 37) if pow(x, 3, 37) == 1} == G.ORBITS["IC"]
assert sum(perm) == 444 == 111 * (1 + 1 + 2) == 12 * 37 and 1 + 10 + 26 == 37
rot = lambda x, L=3: int(f"{x:0{L}d}"[1:] + f"{x:0{L}d}"[0])
assert [rot(112), rot(121), rot(211)] == [121, 211, 112] and [M(1) * 10 % 37, 10 * 10 % 37, 26 * 10 % 37] == [10, 26, 1]
assert all(rot(x) % 37 == 10 * x % 37 for x in range(1000))                                   # every three-digit string
assert all(rot(x, 6) % 37 == 10 * x % 37 for x in range(10 ** 6))                              # every six-digit string
count = lambda L: sum(1 for x in range(10 ** (L - 1), 10 ** L) if rot(x, L) % 37 == 10 * x % 37)
assert [count(L) for L in (2, 3, 4, 5, 6)] == [0, 900, 0, 0, 900000]                           # exactly the lengths divisible by 3
assert all(((10 ** L - 1) % 37 == 0) == (L % 3 == 0) for L in range(1, 40)) and 10 ** 3 - 1 == 27 * 37
assert all(rot(x, L) - 10 * x == -(10 ** L - 1) * int(str(x)[0]) for L in (2, 4, 5) for x in range(10 ** (L - 1), min(10 ** L, 10 ** (L - 1) + 500)))
assert (rot(1121, 4), rot(1121, 4) % 37, 10 * 1121 % 37) == (1211, 27, 36)
for L in (1, 2, 4, 5, 7):
    assert any(rot(x, L) % 37 != 10 * x % 37 for x in range(10 ** (L - 1), min(10 ** L, 10 ** (L - 1) + 2000)))
assert 10 * 112 - 999 * 1 == 121 and 10 * 121 - 999 * 1 == 211 and 10 * 211 - 999 * 2 == 112

# ---- the framework, recomputed for every number in the paste (full run saved in records/)
nums = [112, 212, 307, 312, 412, 157, 257, 357, 457, 121, 211, 262, 131, 28, 53, 78, 103]
orb = {n: G.orbit(n) for n in nums[:13]}
assert orb == {112: "IC", 212: "NEG_H", 307: "NEG_H", 312: "SA_ST_A", 412: "CAS_EXT", 157: "SA_ST_A", 257: "NQR17", 357: "SEED",
               457: "CAS_EXT", 121: "IC", 211: "IC", 262: "C3", 131: "DARK_A"}
assert [G.is_prime(x) for x in (307, 157, 257, 457, 211, 131, 53, 103)] == [True] * 8
sg = [n for n in nums if isprime(n) and isprime(2 * n + 1)]
assert sg == [131, 53] and 2 * 131 + 1 == 263 and 2 * 53 + 1 == 107 and isprime(263) and isprime(107)
assert G.prime_profile(131)["sophie_germain"] and G.prime_profile(131)["sexy"] and G.prime_profile(131)["cousin"] and not G.prime_profile(131)["twin"]
assert isprime(137) and 131 + 6 == 137 and isprime(127) and 131 - 4 == 127 and not (isprime(129) or isprime(133))
assert (isprime(311), isprime(313), isprime(305), isprime(309)) == (True, True, False, False)         # 307: cousin, sexy, not twin
assert not isprime(2 * 307 + 1) and 2 * 307 + 1 == 615

# ---- the owner's group H = <10, 64> mod 333
H = {1}
for _ in range(10):
    H = {h * k % 333 for h in H for k in (1, 10, 64)}
assert H == {1, 10, 64, 73, 100, 307} and 307 in H and 100 in H and 307 % 333 == 307 and 212 - 112 == 412 - 312 == 100
H37 = {h % 37 for h in H}
assert H37 == {1, 10, 26, 36, 27, 11} == G.ORBITS["IC"] | G.ORBITS["NEG_H"] and {M(112), M(212), M(307)} <= H37 and 27 == 37 - 10 and 11 == 37 - 26
assert M(64) == 27 and M(73) == 36 and M(100) == 26 and M(307) == 11

# ---- built on the Z/999 file: 112 = 1 + T(1), rotation = x10, A(1) = 445
assert 1 + 111 * 1 == 112 and 1 + 111 + 333 == 445 and 10 * 1 % 999 == 10

if __name__ == "__main__":
    print("112-212-307-312-412: every number right; two readings change a number (original middle 121 gives +6, original middle 307 gives -180; "
          "rotation = x10 mod 37 only for lengths divisible by 3: 0 of 9000 four-digit numbers); {112,121,211} = {1,10,26}; 131 = p_32 is "
          "Sophie Germain (263) and 6 below 137; 307 is in H = <10, 64> mod 333")
