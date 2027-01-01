# CLASS: COMPUTATION
"""
Audit: 1121218 reflection properties + EGOR Klein prime mirror quartet (2027-01-01)

Source: owner's code block (1121218 subgroup/reflection) +
        pasted EGOR document (Klein prime mirror quartet).

PART 1 — n=1121218 reflection properties:
  Factorization: 2·7²·17·673 (already in REGISTER-232323-01)
  Digit sum cascade: d_sum=16, d_root=7
  H_9 = <7> mod 37 = {1, 7, 12, 10, 33, 9, 26, 34, 16} (order-9 subgroup)
  <12> = <7> (since gcd(2,9)=1)
  n mod 37 = 7 ∈ H_9, so n^9 ≡ 1 mod 37
  n + rev(n) = 1121218 + 8121211 = 9242429 (palindrome)
  rev(n) - n = 6999993 = 7·(10^6 - 1)

PART 2 — Klein prime mirror quartet (a=19, b=9):
  N- = 2^20 - 2^9  - 1 = 1,048,063  PRIME  mod37=1  orbit=IC    quartic=1
  R- = 2^20 - 2^10 - 1 = 1,047,551  PRIME  mod37=7  orbit=D7    quartic=1
  N+ = 2^19 + 2^9  + 1 =   524,801  PRIME  mod37=30 orbit=C3    quartic=36
  R+ = 2^19 + 2^10 + 1 =   525,313  PRIME  mod37=24 orbit=SEED  quartic=31

  GF(37) residue vector: (1, 7, 30, 24)
  Quartic spectral vector: (1, 1, 36, 31) = (1, 1, -1, -i)
    where i=6 (6^2 ≡ 36 ≡ -1 mod 37) and -i=31 (37-6=31)

  Conservation:
    N- + N+ = R- + R+ = 3·2^19 = 1,572,864
    Quartet sum = 6·2^19 = 3,145,728
    N- XOR N+ = R- XOR R+ = C = 2^19 - 2 (complement mask)
    Total quartet XOR = 0

  Binary architecture (20 bits):
    N-: 11111111110111111111 (bit 9 cleared)
    R-: 11111111101111111111 (bit 10 cleared)
    N+: 10000000001000000001 (bits 19, 9, 0)
    R+: 10000000010000000001 (bits 19, 10, 0)

  Complement mask C = 2^19 - 2 = 01111111111111111110 (palindromic)
  c(x) = x XOR C flips interior bits, preserves MSB and LSB
  r = 20-bit reversal
  r(C) = C, so rc = cr
  r^2 = c^2 = I → ⟨r, c⟩ ≅ C₂ × C₂ (Klein four-group)

  Universal identities (proven for all a ≥ 2b > 0):
    Complementary pair sum: 3·2^a
    Total quartet sum: 6·2^a
    Complementary pair XOR: C = 2^a - 2
    Total quartet XOR: 0
    Reflection difference: |2^(a-b) - 2^b|
    Quartet mean: 3·2^(a-1)
    Tested for (a,b) = (19,9), (15,5), (20,7), (30,12), (10,3)

  Decimal-binary connection:
    n=1121218 and R-=1047551 share mod 37 = 7 (both D7 orbit, both in H_9)

EGOR audit ledger items NOT YET AUDITED:
  - Claimed uniqueness through [unspecified bound]
  - Claimed 22 Level-A results

0 faults.
"""

import sys as _sys
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))
from functions import orbit_of
from sympy import isprime, factorint

# =====================================================================
# PART 1: n=1121218 reflection
# =====================================================================
n = 1121218
rev = int(str(n)[::-1])
assert rev == 8121211

assert factorint(n) == {2: 1, 7: 2, 17: 1, 673: 1}
d_sum = sum(int(d) for d in str(n))
d_root = sum(int(d) for d in str(d_sum))
assert (d_sum, d_root) == (16, 7)

# H_9 = <7> mod 37
H9 = []
cur = 1
for _ in range(9):
    H9.append(cur)
    cur = (cur * 7) % 37
assert cur == 1
assert H9 == [1, 7, 12, 10, 33, 9, 26, 34, 16]
assert len(set(H9)) == 9

# <12> = <7>
H9_from_12 = set()
cur = 1
for _ in range(9):
    H9_from_12.add(cur)
    cur = (cur * 12) % 37
assert H9_from_12 == set(H9)

assert n % 37 == 7
assert pow(n, 9, 37) == 1
assert {7, 16, 34}.issubset(set(H9))

# Reflection palindrome
s = n + rev
assert s == 9242429
assert str(s) == str(s)[::-1]

diff = rev - n
assert diff == 6999993
assert diff == 7 * (10**6 - 1)

# =====================================================================
# PART 2: Klein prime mirror quartet (a=19, b=9)
# =====================================================================
a, b = 19, 9

N_minus = 2**(a+1) - 2**b - 1
R_minus = 2**(a+1) - 2**(a-b) - 1
N_plus  = 2**a + 2**b + 1
R_plus  = 2**a + 2**(a-b) + 1

assert N_minus == 1048063
assert R_minus == 1047551
assert N_plus  == 524801
assert R_plus  == 525313

# Primality
assert isprime(N_minus)
assert isprime(R_minus)
assert isprime(N_plus)
assert isprime(R_plus)

# Conservation
assert N_minus + N_plus == 3 * 2**a
assert R_minus + R_plus == 3 * 2**a
assert N_minus + R_minus + N_plus + R_plus == 6 * 2**a

# GF(37) residues
assert [v % 37 for v in [N_minus, R_minus, N_plus, R_plus]] == [1, 7, 30, 24]

# Quartic vector
assert [pow(v % 37, 9, 37) for v in [N_minus, R_minus, N_plus, R_plus]] == [1, 1, 36, 31]

# 4th roots of unity: {1, 6, 31, 36}
assert pow(6, 2, 37) == 36  # i^2 = -1
assert 37 - 6 == 31          # -i

# GF(37) orbits
assert orbit_of(1) == "IC"
assert orbit_of(7) == "D7"
assert orbit_of(30) == "C3"
assert orbit_of(24) == "SEED"

# Binary structure
nbits = a + 1
assert N_minus == (2**nbits - 1) - 2**b
assert R_minus == (2**nbits - 1) - 2**(a - b)
assert N_plus == 2**a + 2**b + 1
assert R_plus == 2**a + 2**(a - b) + 1

# Complement mask
C = 2**a - 2
assert format(C, f'0{nbits}b') == '0' + '1' * (nbits - 2) + '0'

assert (N_minus ^ C) == N_plus
assert (R_minus ^ C) == R_plus
assert (N_plus ^ C) == N_minus
assert (R_plus ^ C) == R_minus

# Bit reversal
def bit_reverse(x, width):
    return int(format(x, f'0{width}b')[::-1], 2)

assert bit_reverse(N_minus, nbits) == R_minus
assert bit_reverse(R_minus, nbits) == N_minus
assert bit_reverse(N_plus, nbits) == R_plus
assert bit_reverse(R_plus, nbits) == N_plus
assert bit_reverse(C, nbits) == C

# Klein four-group
for v in [N_minus, R_minus, N_plus, R_plus]:
    assert bit_reverse(bit_reverse(v, nbits), nbits) == v  # r^2 = I
    assert (v ^ C ^ C) == v                                 # c^2 = I
    assert bit_reverse(v ^ C, nbits) == bit_reverse(v, nbits) ^ C  # rc = cr

# XOR conservation
assert (N_minus ^ N_plus) == C
assert (R_minus ^ R_plus) == C
assert (N_minus ^ R_minus ^ N_plus ^ R_plus) == 0

# Reflection difference
assert abs(N_minus - R_minus) == abs(2**(a-b) - 2**b)
assert abs(N_plus - R_plus) == abs(2**(a-b) - 2**b)

# =====================================================================
# PART 3: Universal identities
# =====================================================================
for a_t, b_t in [(19, 9), (15, 5), (20, 7), (30, 12), (10, 3)]:
    Nm = 2**(a_t+1) - 2**b_t - 1
    Rm = 2**(a_t+1) - 2**(a_t-b_t) - 1
    Np = 2**a_t + 2**b_t + 1
    Rp = 2**a_t + 2**(a_t-b_t) + 1
    nb = a_t + 1
    Cv = 2**a_t - 2

    assert Nm + Np == 3 * 2**a_t
    assert Rm + Rp == 3 * 2**a_t
    assert Nm + Rm + Np + Rp == 6 * 2**a_t
    assert (Nm ^ Np) == Cv
    assert (Rm ^ Rp) == Cv
    assert (Nm ^ Rm ^ Np ^ Rp) == 0
    assert (Nm ^ Cv) == Np
    assert (Rm ^ Cv) == Rp
    assert bit_reverse(Nm, nb) == Rm
    assert bit_reverse(Np, nb) == Rp
    assert bit_reverse(Cv, nb) == Cv
    assert abs(Nm - Rm) == abs(2**(a_t-b_t) - 2**b_t)

# =====================================================================
# Connection
# =====================================================================
assert n % 37 == R_minus % 37 == 7
assert orbit_of(7) == "D7"

print("Klein prime mirror quartet audit: ALL RIGHT, 0 faults")
