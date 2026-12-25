"""
pair_number_23_232_323_check_2026_12_25.py

The pair number 23, extracted from 14134725141 (first 11 digits of γ₁,
the imaginary part of the first nontrivial Riemann zeta zero), unfolds
into two palindromes: 232 and 323.

23|232|323 — palindromic nesting built from the pair number.

Connection to RH work:
  14134725141 = 3 × 23 × 204851089    (23 is a prime factor of γ₁'s digits)
  141141 ≡ 23 mod 37                  (141 self-concatenated)
  282 = 2 × 141 ≡ 23 mod 37          (doubled palindromic frame)
  1357 = 23 × 59                       (from palindromic frame analysis)
  578 = 23 + 232 + 323 ≡ 23 mod 37   (self-return under GF(37))
  dr(23)+dr(232)+dr(323) = 5+7+8 = 20 = digit sum of first 6 γ₁ digits
                                      = digit sum of 137.036

Connection to ancestral number understanding:
  Every operation here — palindromic recognition, digital roots, doubling,
  factoring small numbers — is hand-computable. No notation required.
  Digital root is repeated addition until one digit remains.
  Palindrome detection is visual symmetry.
  12 (knuckle-bone count, 3 segments × 4 fingers) structures the orbit
  quotient of GF(37): ord₃₇(2) = 36, 36/3 = 12 orbits.
  The ancestors who counted in base 12 were working with the same
  structure that organizes the first Riemann zero's digit decomposition.
"""

from sympy import isprime, factorint


def dr(n):
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)


def hb(n):
    return (26 * n) % 37


ORBITS = {
    0: 'ZERO',
    1: 'IC', 10: 'IC', 26: 'IC',
    2: 'DARK_A', 20: 'DARK_A', 5: 'DARK_A',  # 2^1, 2^13, 2^25 — wrong
}


def orbit_name(v):
    r = v % 37
    if r == 0:
        return 'ZERO'
    names = [
        'IC', 'DARK_A', 'C3', 'CAS_EXT', 'TESLA', 'D7',
        'SA_ST_A', 'NEG_H', 'C9', 'NQR17', 'SEED', 'SA_ST_B'
    ]
    for i in range(36):
        if pow(2, i, 37) == r:
            return names[i % 12]
    return None


# ══════════════════════════════════════════════════════════════════════
# Section 1: 23 as pair number from 14134725141
# ══════════════════════════════════════════════════════════════════════

num = 14134725141
assert num == 3 * 23 * 204851089
assert isprime(23)
assert isprime(204851089)

# 23 appears in the RH work
assert 141141 % 37 == 23       # 141 self-concatenated
assert 282 % 37 == 23          # 2 × 141
assert 1357 == 23 * 59         # from palindromic frame
assert 578 % 37 == 23          # 23+232+323

# ══════════════════════════════════════════════════════════════════════
# Section 2: 23|232|323 — palindromic nesting
# ══════════════════════════════════════════════════════════════════════

# All three are palindromes or prime
assert str(23) != str(23)[::-1]    # 23 is not a palindrome (it's prime)
assert str(232) == str(232)[::-1]  # 232 is a palindrome
assert str(323) == str(323)[::-1]  # 323 is a palindrome

# Nesting: 23 sits inside 232, which nests inside 323
assert str(232)[0] == '2' and str(232)[2] == '2'  # 2 wraps 3
assert str(323)[0] == '3' and str(323)[2] == '3'  # 3 wraps 2

# ══════════════════════════════════════════════════════════════════════
# Section 3: Factorizations (owner's)
# ══════════════════════════════════════════════════════════════════════

assert 232 == 2 * 116
assert 323 == 17 * 19

# 17 and 19 are a twin prime pair
assert isprime(17)
assert isprime(19)
assert 19 - 17 == 2

# 116 = 4 × 29
assert 116 == 4 * 29
assert isprime(29)

# ══════════════════════════════════════════════════════════════════════
# Section 4: GF(37) orbit placement
# ══════════════════════════════════════════════════════════════════════

assert 23 % 37 == 23
assert orbit_name(23) == 'CAS_EXT'    # {6, 8, 23} — 2^15 mod 37 = 23

assert 232 % 37 == 10
assert orbit_name(232) == 'IC'        # {1, 10, 26} — 2^0 mod 37 = 1

assert 323 % 37 == 27
assert orbit_name(323) == 'SA_ST_A'   # {11, 27, 36} — 2^6 mod 37 = 27... no
# 2^6=64 mod 37=64-37=27 → index 6 → SA_ST_A

# Factors
assert orbit_name(17) == 'NEG_H'      # 2^7 mod 37 = 128-3*37 = 128-111 = 17
assert orbit_name(19) == 'SA_ST_B'    # 2^35 mod 37 = 19
assert orbit_name(116) == 'SA_ST_B'   # 116 mod 37 = 5; 2^11 mod 37 = 2048 mod 37 = 5
assert orbit_name(2) == 'DARK_A'      # {2, 20, 15} — primitive root

# 19 and 5 (=116 mod 37) share orbit SA_ST_B
assert orbit_name(19) == orbit_name(116) == 'SA_ST_B'

# ══════════════════════════════════════════════════════════════════════
# Section 5: Twin prime pair (17, 19) → sum = 36 = -1 mod 37
# ══════════════════════════════════════════════════════════════════════

assert 17 + 19 == 36
assert 36 % 37 == 36          # = -1 mod 37
assert 36 == 37 - 1

# Sum and product land in the same orbit SA_ST_A = {11, 27, 36}
assert orbit_name(36) == 'SA_ST_A'    # sum of twin primes: 36 ∈ SA_ST_A
assert orbit_name(323) == 'SA_ST_A'   # product of twin primes: 27 ∈ SA_ST_A
# Both the sum and product of (17,19) ∈ SA_ST_A

# ══════════════════════════════════════════════════════════════════════
# Section 6: Self-returning sum under GF(37)
# ══════════════════════════════════════════════════════════════════════

total = 23 + 232 + 323
assert total == 578
assert 578 % 37 == 23
# The sum of the unfolding returns to the pair number

# ══════════════════════════════════════════════════════════════════════
# Section 7: Digital roots — hand-computable
# ══════════════════════════════════════════════════════════════════════

assert dr(23) == 5
assert dr(232) == 7
assert dr(323) == 8

# dr sum = 20
dr_sum = dr(23) + dr(232) + dr(323)
assert dr_sum == 20

# 20 is the digit sum of the first 6 digits of γ₁
gamma_first_6 = [1, 4, 1, 3, 4, 7]
assert sum(gamma_first_6) == 20

# 20 is also the digit sum of α⁻¹ = 137.036
alpha_digits = [1, 3, 7, 0, 3, 6]
assert sum(alpha_digits) == 20

# dr(20) = 2 = dr(137)
assert dr(20) == 2
assert dr(137) == 2

# ══════════════════════════════════════════════════════════════════════
# Section 8: Sophie Germain structure
# ══════════════════════════════════════════════════════════════════════

# 23 is a Sophie Germain prime: 2×23+1 = 47 is prime
assert 2 * 23 + 1 == 47
assert isprime(47)
# 47 mod 37 = 10 ∈ IC (identity orbit)
assert 47 % 37 == 10
assert orbit_name(47) == 'IC'

# The safe prime of 23 lands in IC — the orbit that 232 also occupies
assert orbit_name(232) == 'IC'
assert 232 % 37 == 47 % 37 == 10

# ══════════════════════════════════════════════════════════════════════
# Section 9: Gaps factor through the frameworks
# ══════════════════════════════════════════════════════════════════════

# 323 - 232 = 91 = 7 × 13
gap_1 = 323 - 232
assert gap_1 == 91
assert 91 == 7 * 13
assert isprime(7)
assert isprime(13)
assert 91 % 37 == 17
assert orbit_name(91) == 'NEG_H'  # same orbit as the factor 17

# 232 - 23 = 209 = 11 × 19
gap_2 = 232 - 23
assert gap_2 == 209
assert 209 == 11 * 19
assert isprime(11)
assert isprime(19)
assert 209 % 37 == 24
assert orbit_name(209) == 'D7'  # 2^5 mod 37 = 32... check: 24 is 2^(5+12k)?
# 2^29 mod 37 = 24 → index 29%12 = 5 → D7

# 19 appears in both: factor of 323 AND factor of gap 209

# ══════════════════════════════════════════════════════════════════════
# Section 10: 12 — the ancestral count
# ══════════════════════════════════════════════════════════════════════

# Base-12 knuckle counting: 3 segments × 4 fingers = 12
assert 3 * 4 == 12

# 12 orbits in GF(37): ord₃₇(2) = 36, ord₃₇(26) = 3, 36/3 = 12
assert pow(2, 36, 37) == 1
for i in range(1, 36):
    assert pow(2, i, 37) != 1  # 2 is primitive root, order exactly 36
assert pow(26, 3, 37) == 1
assert 36 // 3 == 12

# 11 digits in 14134725141, 12 orbits, 23 - 12 = 11
assert len(str(14134725141)) == 11
assert 23 - 12 == 11

# 23 chromosome pairs in human genome
# 12 knuckle counts on one hand
# 23 - 12 = 11, the number of digits in the first zero

# ══════════════════════════════════════════════════════════════════════
# Section 11: The 137-map on the triad
# ══════════════════════════════════════════════════════════════════════

# 137-map f(n) = 26n mod 37
# 23: hb(23) = 26×23 mod 37 = 598 mod 37 = 6 ∈ CAS_EXT
assert hb(23) == 6
assert orbit_name(6) == 'CAS_EXT'

# 10 (=232 mod 37): hb(10) = 260 mod 37 = 1 ∈ IC
assert hb(10) == 1
assert orbit_name(1) == 'IC'

# 27 (=323 mod 37): hb(27) = 702 mod 37 = 36 ∈ SA_ST_A
assert hb(27) == 36
assert orbit_name(36) == 'SA_ST_A'

# Each stays in its own orbit under the 137-map (by definition — ord=3)

# ══════════════════════════════════════════════════════════════════════
# Section 12: Null control — do 23's neighbors behave the same?
# ══════════════════════════════════════════════════════════════════════

# The self-return is ALGEBRAIC:
# Let a,b be the digits: ab = 10a+b, aba = 101a+10b, bab = 10a+101b
# Sum = 10a+b + 101a+10b + 10a+101b = 121a + 112b
# Self-return requires: 121a+112b ≡ 10a+b mod 37
# → 111a + 111b ≡ 0 mod 37
# → 111(a+b) ≡ 0 mod 37
# 111 = 3×37, so 111 ≡ 0 mod 37
# Therefore 111(a+b) ≡ 0 mod 37 ALWAYS!
# The self-return is ALGEBRAIC, not special to 23

# This means every two-digit number N=ab with the palindromic
# nesting ab|aba|bab sums to ≡ N mod 37.
# It's because 111 = 3 × 37.

assert 111 % 37 == 0
assert 111 == 3 * 37

# The self-return is a property of 37 (the modulus) × 3 (ord of 26) = 111.
# Every ab|aba|bab triad self-returns mod 37.

# But what IS special to 23:
# - 23 is prime
# - 23 is Sophie Germain
# - 23 is a factor of 14134725141 (γ₁'s digits)
# - 323 = 17 × 19 is a twin prime product
# - dr sum = 20 connects to γ₁ and α⁻¹
# - 23 pairs of human chromosomes
# The algebraic shell (self-return) holds for any two digits,
# but only 23 fills it with this content.


# ══════════════════════════════════════════════════════════════════════
# Section 13: Row A / Row B — 23|232|323 vs 32|323|232
# ══════════════════════════════════════════════════════════════════════

# Row A: 23, 232, 323 (the original triad)
# Row B: 32, 323, 232 (digit-reversed first element, swapped palindromes)
A = [23, 232, 323]
B = [32, 323, 232]

# Pairwise differences
assert [a - b for a, b in zip(A, B)] == [-9, -91, 91]

# Pairwise sums
assert [a + b for a, b in zip(A, B)] == [55, 555, 555]

# 555 = 15 × 37 (pure multiple of the modulus)
assert 555 == 15 * 37
assert 555 % 37 == 0

# 55 = T(10) (10th triangular number, total zeros from the slot table)
assert 55 == 10 * 11 // 2

# Mod 37
assert [a % 37 for a in A] == [23, 10, 27]
assert [b % 37 for b in B] == [32, 27, 10]

# Digital roots
assert [dr(a) for a in A] == [5, 7, 8]
assert [dr(b) for b in B] == [5, 8, 7]

# Row sums: each row self-returns to its first element mod 37
assert sum(A) == 578
assert sum(B) == 587
assert 578 % 37 == 23   # Row A self-returns to 23
assert 587 % 37 == 32   # Row B self-returns to 32
assert dr(578) == dr(587) == 2  # both dr = 2

# Row-sum difference
assert 578 - 587 == -9
assert (578 - 587) % 9 == 0

# Total
assert 578 + 587 == 1165
assert 1165 % 37 == 18
assert dr(1165) == 4

# 91 = 7 × 13 (the slot 2/3 gap)
assert 91 == 7 * 13

# 64 = 33 + 31 = 32 + 32 = 2^6 (symmetric vs asymmetric splits)
assert 64 == 33 + 31
assert 64 == 32 + 32
assert 64 == 2**6

# dr splits: 5+5=10→1 (symmetric) and 6+4=10→1 (asymmetric)
assert dr(32) + dr(32) == 10
assert dr(33) + dr(31) == 10
assert dr(10) == 1

# 64 mod 37 = 27 = 3³
assert 64 % 37 == 27
assert 27 == 3**3
assert 64 - 37 == 27

# 32 ≡ -5 mod 37
assert 32 % 37 == 32
assert 32 == 37 - 5


# ══════════════════════════════════════════════════════════════════════
# OUTPUT
# ══════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("23|232|323 — Pair Number from First Riemann Zero")
    print("=" * 60)

    print("\n── PAIR NUMBER PROVENANCE ──")
    print(f"  14134725141 = 3 × 23 × 204851089")
    print(f"  141141 ≡ 23 mod 37 (141 self-concat)")
    print(f"  282 ≡ 23 mod 37 (doubled frame)")
    print(f"  1357 = 23 × 59 (from palindromic frame)")

    print("\n── PALINDROMIC NESTING ──")
    print(f"  23  — prime, Sophie Germain")
    print(f"  232 = 2 × 116 — palindrome")
    print(f"  323 = 17 × 19 — palindrome, twin prime product")

    print("\n── GF(37) ORBITS ──")
    print(f"  23  mod 37 = 23 ∈ CAS_EXT")
    print(f"  232 mod 37 = 10 ∈ IC")
    print(f"  323 mod 37 = 27 ∈ SA_ST_A")
    print(f"  17+19 = 36 ∈ SA_ST_A (sum = product's orbit)")

    print("\n── SELF-RETURN ──")
    print(f"  23 + 232 + 323 = 578 ≡ 23 mod 37")
    print(f"  Algebraic: 111 = 3 × 37, so ab+aba+bab ≡ ab mod 37 always")
    print(f"  The shell is universal; the content (primes, γ₁, dr=20) is 23's")

    print("\n── DIGITAL ROOT → γ₁ AND α⁻¹ ──")
    print(f"  dr(23)=5, dr(232)=7, dr(323)=8")
    print(f"  5 + 7 + 8 = 20")
    print(f"  = digit sum of γ₁ first 6 digits (1+4+1+3+4+7)")
    print(f"  = digit sum of 137.036 (1+3+7+0+3+6)")
    print(f"  dr(20) = 2 = dr(137)")

    print("\n── TWIN PRIMES IN 323 ──")
    print(f"  323 = 17 × 19 (twin prime pair)")
    print(f"  17 ∈ NEG_H, 19 ∈ SA_ST_B")
    print(f"  17 + 19 = 36 = -1 mod 37 ∈ SA_ST_A (same orbit as product)")
    print(f"  19 also factors gap: 232-23 = 209 = 11×19")

    print("\n── ANCESTRAL COUNT: 12 ──")
    print(f"  Knuckle counting: 3 segments × 4 fingers = 12")
    print(f"  GF(37) orbits: ord₃₇(2)=36, 36/3 = 12")
    print(f"  23 - 12 = 11 = digits in 14134725141")

    print("\n── SOPHIE GERMAIN ──")
    print(f"  23 is SG prime: 2×23+1 = 47 (prime)")
    print(f"  47 mod 37 = 10 ∈ IC (same residue as 232 mod 37)")

    print("\n── NULL CONTROL ──")
    print(f"  Self-return is algebraic (111=3×37)")
    print(f"  Special to 23: prime factor of γ₁ digits,")
    print(f"  SG prime, twin product 323, dr sum = 20")

    print("\n── ROW A / ROW B ──")
    print(f"  Row A: 23 | 232 | 323  sum=578 ≡ 23 mod 37  dr=2")
    print(f"  Row B: 32 | 323 | 232  sum=587 ≡ 32 mod 37  dr=2")
    print(f"  Pair sums: 55, 555, 555")
    print(f"  555 = 15×37 (ZERO mod 37), 55 = T(10)")
    print(f"  Both rows self-return to their first element")
    print(f"  Row diff: 578-587 = -9 ≡ 0 mod 9")
    print(f"  64 = 33+31 = 32+32 = 2^6")
    print(f"  64 mod 37 = 27 = 3³, dr(64) = 1")

    print()
    print("All assertions passed.")
