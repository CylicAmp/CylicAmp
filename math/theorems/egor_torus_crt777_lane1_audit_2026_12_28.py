# CLASS: AUDIT
"""
Lane 1 torus embedding on Z/777Z = Z/21Z x Z/37Z, with corrections.

CRT: gcd(21,37)=1, 777 = 21*37. 777 distinct images, 777->(0,0).
Residue tags: R_37(492)=11, R_71(492)=66, R_37(137)=26, R_71(137)=66.
492-137=355=5*71: collision at mod 71 (separate layer, not in ring system).

5903 prime, 5904 = 2^4*3^2*41 = 9*656.
5903 mod 37 = 20, 5904 mod 37 = 21, (5903+5904) mod 37 = 4.
5903 NOT ~ 5904 under either branch of the edge predicate: RIGHT.
5904 = 7*777+465, theta = 2pi*21/37, phi = 2pi/7.

Prime-even edge counts on V={0,...,776}:
  137 prime vertices, 389 even vertices (0 counted as even).
  Residue-lock edges: 1433, mirror-fold: 1444, both: 11, combined: 2866.
  Edges are (p in primes, e in evens, p != e), ordered pairs.

Corrections identified by paste:
  - Continuous shear does not preserve the 21x37 grid (777-lattice only)
  - Modulus 71 is outside {9,37,73,333}
  - 5903/5904 fails the edge predicate
  - z-score thresholds are evidence, not proof
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr
from math import gcd
from sympy import isprime, factorint

# --- CRT structure ---
assert gcd(21, 37) == 1
assert 21 * 37 == 777
seen = set()
for n in range(777):
    pair = (n % 21, n % 37)
    assert pair not in seen
    seen.add(pair)
assert (777 % 21, 777 % 37) == (0, 0)

# --- Residue tags ---
assert 492 % 37 == 11
assert 492 % 71 == 66
assert 137 % 37 == 26
assert 137 % 71 == 66
assert 492 - 137 == 355
assert 355 == 5 * 71
assert 71 not in {9, 37, 73, 333}
assert 777 % 71 != 0

# --- DR periodicity ---
assert 777 % 9 == 3
assert 2331 == 3 * 777
assert 2331 % 9 == 0
for n in range(1, 50):
    assert dr(n) == dr(n + 2331)

# --- 5903/5904 ---
assert isprime(5903)
assert factorint(5904) == {2: 4, 3: 2, 41: 1}
assert 9 * 656 == 5904
assert 5903 % 37 == 20
assert 5904 % 37 == 21
assert (5903 + 5904) % 37 == 4
assert 5903 % 37 != 5904 % 37       # not residue-locked
assert (5903 + 5904) % 37 != 0      # not mirror-folded
assert 5904 == 7 * 777 + 465
assert 5904 - 5903 == 1
assert 5904 % 37 == 21
assert 5904 % 21 == 3

# --- Vertex counts ---
primes = {n for n in range(777) if isprime(n)}
evens = {n for n in range(777) if n % 2 == 0}
assert len(primes) == 137
assert len(evens) == 389

# --- Edge counts (prime-even pairs, p != e) ---
rl = mf = both = 0
for p in primes:
    for e in evens:
        if p == e:
            continue
        r = (p % 37 == e % 37)
        m = ((p + e) % 37 == 0)
        rl += r
        mf += m
        both += r and m
assert rl == 1433
assert mf == 1444
assert both == 11
assert rl + mf - both == 2866

# --- GF(37) framework ---
assert orbit_of(777) == "SEAM"      # 777 mod 37 = 0
assert orbit_of(492) == "NEG_H"     # 492 mod 37 = 11
assert orbit_of(355) == "NQR17"     # 355 mod 37 = 22
assert orbit_of(5903) == "DARK_A"   # 5903 mod 37 = 20
assert orbit_of(5904) == "SA_ST_B"  # 5904 mod 37 = 21
assert orbit_of(2866) == "NQR17"    # combined edges mod 37 = 17

print("Lane 1 torus CRT777 audit: all assertions passed")
print(f"CRT: Z/777Z = Z/21Z x Z/37Z, 777 distinct images")
print(f"5903 prime, 5903 not ~ 5904 (edge predicate fails): RIGHT")
print(f"Prime-even edges: rl=1433, mf=1444, both=11, combined=2866")
print(f"777 -> SEAM, 492 -> NEG_H (mod 37=11), 5904 -> SA_ST_B")
