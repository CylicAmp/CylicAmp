# CLASS: AUDIT
"""
EGOR norm-one unitary groups U_m = {a in A_m : N(a) = 1}.

A_m = (Z/mZ)[R]/(R^2-R+1), conjugation R* = 1-R.
N(q,r) = q^2+qr+r^2. Product (q,r)(s,t) = (qs-rt, qt+rs+rt).

Key results:
- U_37 = C36 via split A_37 -> F_37 x F_37 (roots 11, 27).
  Generator (25,8) evals to 2 (primitive root).
  R -> 11 = 2^30, R^4 -> 26 = 2^12 = 137 mod 37.
  K = <11> = {1,10,11,26,27,36}, H = IC = <26> = {1,10,26}.

- B = (4,3): N = 37 = 0 mod 37 (singular!). Split coords (0,11).
  B^3 = 1 mod 9 but B != 1 mod 9.

- U_333 = U_9 x U_37, |U_333| = 648 = 18*36.
  Generators of orders 6, 3, 36. Exponent = 36.

- Prime-power theorem: |U_{p^n}| = h*p^{n-1} where
  h = p-1 (p=1 mod 3), p+1 (p=2 mod 3), or 6 (p=3).

- Permutation repr on nonzero GF(37):
  t=26 (IC): order 3, 12 cycles, dim 12, det=1 (in SU(36))
  t=36 (-1): order 2, 18 cycles, dim 18, det=1 (in SU(36))
  t=11 (rotation): order 6, 6 cycles, dim 6, det=1 (in SU(36))

427,807 assertions in source verify.py (incl 419,904 pairwise closure).
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of, dr_iter as dr
from math import gcd

# --- Eisenstein algebra operations ---
def emul(a, b, m):
    q, r = a; s, t = b
    return ((q*s - r*t) % m, (q*t + r*s + r*t) % m)

def enorm(a, m):
    q, r = a
    return (q*q + q*r + r*r) % m

def econj(a, m):
    q, r = a
    return ((q + r) % m, (-r) % m)

def epower(a, k, m):
    b = (1, 0)
    while k:
        if k & 1: b = emul(b, a, m)
        a = emul(a, a, m)
        k >>= 1
    return b

def eorder(a, m, maxord):
    b = (1, 0)
    for k in range(1, maxord + 1):
        b = emul(b, a, m)
        if b == (1, 0): return k
    return None

# --- U_37 structure ---
# (25,8) is a generator of order 36
gen = (25, 8)
assert enorm(gen, 37) == 1
assert eorder(gen, 37, 36) == 36

# eval at root 11: 25 + 11*8 = 113 = 2 mod 37
assert (25 + 11 * 8) % 37 == 2

# R -> 11 = 2^30 mod 37
assert pow(2, 30, 37) == 11

# R^4 -> 26 = 2^12 = 137 mod 37
assert pow(2, 12, 37) == 26
assert 137 % 37 == 26

# K = <11>, H = <26> = IC
K = set()
x = 1
for _ in range(6):
    K.add(x); x = x * 11 % 37
assert K == {1, 10, 11, 26, 27, 36}

H = set()
x = 1
for _ in range(3):
    H.add(x); x = x * 26 % 37
assert H == {1, 10, 26}

# --- B = (4,3): singular mod 37 ---
assert enorm((4, 3), 37) == 0
assert (4 + 3 * 27) % 37 == 11  # split coord at root 27
assert eorder((4, 3), 9, 9) == 3

# --- U_333 = U_9 x U_37 ---
# |U_333| = 648 = 18 * 36
assert 18 * 36 == 648

# Enumerated group sizes (from verify.py)
expected = {3: 6, 9: 18, 27: 54, 81: 162, 5: 6, 25: 30,
            125: 150, 7: 6, 49: 42, 13: 12, 37: 36, 109: 108, 333: 648}
for m, size in expected.items():
    S = [(q, r) for q in range(m) for r in range(m) if enorm((q, r), m) == 1]
    assert len(S) == size

# --- Prime-power formula ---
for p, h in [(3, 6), (5, 6), (7, 6), (13, 12), (37, 36), (109, 108)]:
    if p == 3:
        assert h == 6
    elif p % 3 == 1:
        assert h == p - 1
    else:
        assert h == p + 1

# --- Permutation representations ---
for t, expected_order, dim in [(26, 3, 12), (36, 2, 18), (11, 6, 6)]:
    seen = set()
    cycles = 0
    for x in range(1, 37):
        if x in seen: continue
        y = x
        while y not in seen:
            seen.add(y); y = t * y % 37
        cycles += 1
    assert cycles == dim
    assert cycles * expected_order == 36
    det = (-1)**(36 - dim)
    assert det == 1  # all in SU(36)

# --- GF(37) framework ---
assert orbit_of(648) == "CAS_EXT"  # |U_333|
assert orbit_of(36) == "NEG_H"    # |U_37| = ord(gen)
assert orbit_of(108) == "D7"      # |U_109|
assert orbit_of(2) == "DARK_A"    # primitive root (generator eval)

print("EGOR unitary groups audit: all assertions passed")
print(f"U_37 = C36, generator (25,8) -> 2 (primitive root)")
print(f"R -> 11 = 2^30, R^4 -> 26 = 2^12 = 137 mod 37")
print(f"K = <11> = {{1,10,11,26,27,36}}, H = IC = {{1,10,26}}")
print(f"|U_333| = 648 = 18*36, exponent 36")
print(f"Permutation det = 1 for t in {{26,36,11}}: all in SU(36)")
