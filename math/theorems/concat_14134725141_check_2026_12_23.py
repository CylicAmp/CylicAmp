"""
Audit: owner's paste — 14134725141 sorted-digit pairing and D-monoid chains.

14134725141
11112344457

2
52
461
6959
8769

11
11
23
44
57

4+4=8+2=1
1+1=2+8=1
"""

def dr(n):
    """Digital root: dr(0)=0, dr(n)=1+((n-1)%9) for n>0."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

# ── 1. Sorted digits ──────────────────────────────────────────────
num = 14134725141
ds = [int(d) for d in str(num)]
sorted_ds = sorted(ds)
assert len(ds) == 11
assert sorted_ds == [1, 1, 1, 1, 2, 3, 4, 4, 4, 5, 7]
assert ''.join(str(d) for d in sorted_ds) == '11112344457'
assert sum(ds) == 33
assert dr(num) == 6

# ── 2. Concatenation structure ────────────────────────────────────
assert 141347 * 100000 + 25141 == num
assert sum([1, 4, 1, 3, 4, 7]) == 20   # dsum of 141347
assert sum([2, 5, 1, 4, 1]) == 13       # dsum of 25141
assert 20 + 13 == 33                     # = dsum of full number

# ── 3. Five pairs from sorted digits ─────────────────────────────
# Sorted: [1,1,1,1,2,3,4,4,4,5,7]
# Pair from left in twos, skip the middle 4:
# (1,1),(1,1),(2,3),(4,4),(5,7) — one 4 unpaired
pairs = [(1, 1), (1, 1), (2, 3), (4, 4), (5, 7)]
pair_numbers = [a * 10 + b for a, b in pairs]
assert pair_numbers == [11, 11, 23, 44, 57]

flat = [d for p in pairs for d in p]
remaining = list(sorted_ds)
for d in flat:
    remaining.remove(d)
assert remaining == [4]  # one 4 unpaired

pair_sums = [a + b for a, b in pairs]
pair_dr_sums = [dr(s) for s in pair_sums]
assert pair_sums == [2, 2, 5, 8, 12]
assert pair_dr_sums == [2, 2, 5, 8, 3]
assert sum(pair_sums) + 4 == 33  # pair sums + unpaired = total dsum
assert sum(pair_dr_sums) == 20   # = dsum of 141347

# ── 4. D-monoid chains ───────────────────────────────────────────
# 4+4=8+2=1: pair 44 (sum 8) then + pair 11 (sum 2) → 10→1
assert 4 + 4 == 8
assert 8 + 2 == 10
assert dr(10) == 1

# 1+1=2+8=1: pair 11 (sum 2) then + pair 44 (sum 8) → 10→1
assert 1 + 1 == 2
assert 2 + 8 == 10
assert dr(10) == 1

# Commutativity: dr(8+2) = dr(2+8) = 1

# ── 5. Triangle ──────────────────────────────────────────────────
triangle = [2, 52, 461, 6959, 8769]
tri_mod37 = [n % 37 for n in triangle]
assert tri_mod37 == [2, 15, 17, 3, 0]

# Sum of mod-37 values = 37 ≡ 0 mod 37
assert sum(tri_mod37) == 37
assert sum(tri_mod37) % 37 == 0

# 2 × 26 = 52: first to second by MULT
assert 2 * 26 == 52

# 2 + 15 = 17: third mod-37 = sum of first two mod-37
assert tri_mod37[0] + tri_mod37[1] == tri_mod37[2]

# 8769 = 237 × 37
assert 8769 == 237 * 37
assert 8769 == 3 * 37 * 79

# 461 is prime
def is_prime(n):
    if n < 2:
        return False
    for p in range(2, int(n**0.5) + 1):
        if n % p == 0:
            return False
    return True

assert is_prime(461)
assert is_prime(6959)
assert not is_prime(8769)
assert is_prime(2)

# DR-sum Pascal triangle from sorted digits: apex = 2
current = list(sorted_ds)
while len(current) > 1:
    current = [dr(current[i] + current[i + 1]) for i in range(len(current) - 1)]
assert current == [2]  # apex matches triangle row 0

# ── 6. GF(37) orbit classification ───────────────────────────────
def dlog37(v):
    """Discrete log base 2 mod 37. Returns None for 0."""
    if v % 37 == 0:
        return None
    for i in range(36):
        if pow(2, i, 37) == v % 37:
            return i
    return None

ORBIT_NAMES = {
    0: 'IC', 1: 'SA', 2: 'C3', 3: 'MULT', 4: 'C9', 5: 'CAS_EXT',
    6: 'NEG_IC', 7: 'NEG_SA', 8: 'NEG_C3', 9: 'F', 10: 'NEG_C9', 11: 'SO'
}

def orbit(v):
    dl = dlog37(v)
    if dl is None:
        return 'ZERO'
    return ORBIT_NAMES[dl % 12]

gf37 = {
    14134725141: (num % 37, orbit(num % 37)),
    141347: (141347 % 37, orbit(141347 % 37)),
    25141: (25141 % 37, orbit(25141 % 37)),
}
assert gf37[14134725141] == (15, 'SA')
assert gf37[141347] == (7, 'NEG_C3')
assert gf37[25141] == (18, 'CAS_EXT')

# Pair numbers mod 37
pair_gf37 = {n: (n % 37, orbit(n % 37)) for n in pair_numbers}
assert pair_gf37[11] == (11, 'NEG_IC')
assert pair_gf37[23] == (23, 'MULT')
assert pair_gf37[44] == (7, 'NEG_C3')
assert pair_gf37[57] == (20, 'SA')

# Triangle GF(37) orbits
tri_orbits = [(n, n % 37, orbit(n % 37)) for n in triangle]
assert tri_orbits[0] == (2, 2, 'SA')
assert tri_orbits[1] == (52, 15, 'SA')
assert tri_orbits[2] == (461, 17, 'NEG_SA')
assert tri_orbits[3] == (6959, 3, 'C3')
assert tri_orbits[4] == (8769, 0, 'ZERO')

# Factorization
assert num == 3 * 23 * 204851089

# ── 7. Null control ──────────────────────────────────────────────
wrong_num = 14134725142  # last digit changed
wrong_ds = sorted([int(d) for d in str(wrong_num)])
assert wrong_ds != sorted_ds  # different sorted digits
assert sum([int(d) for d in str(wrong_num)]) != 33  # different digit sum

print("ALL CHECKS PASSED")
