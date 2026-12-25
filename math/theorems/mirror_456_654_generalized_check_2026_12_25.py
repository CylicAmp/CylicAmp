"""
mirror_456_654_generalized_check_2026_12_25.py

EGOR generalized mirror theorem: for any three-digit arithmetic progression
abc with center b and stride d (digits a=b-d, b, b+d), the mirror pair
abc + cba ≡ 0 mod 37 if and only if a+c = 2b.

X = 111b - 99d (forward), Y = 111b + 99d (mirror).
X + Y = 222b = 6b × 37.
X ≡ 12d mod 37, Y ≡ 25d mod 37.

Connection to pair number 23|232|323:
  232 + 323 = 111(2+3) = 111 × 5 = 555
  456 + 654 = 222 × 5 = 1110
  Same center parameter: 2+3 = 5 = (4+6)/2.

Proven: abc + cba ≡ 0 mod 37 iff a+c = 2b.
Executed: all 810 three-digit mirrors with nonzero endpoints tested,
41 zero-residue configurations, 16 increasing pairs, 16 decreasing,
9 constant-digit, zero discrepancies.
"""

from sympy import isprime


def dr(n):
    if n == 0: return 0
    return 1 + ((n - 1) % 9)


def orbit_name(v):
    r = v % 37
    if r == 0: return 'ZERO'
    names = ['IC','DARK_A','C3','CAS_EXT','TESLA','D7',
             'SA_ST_A','NEG_H','C9','NQR17','SEED','SA_ST_B']
    for i in range(36):
        if pow(2, i, 37) == r:
            return names[i % 12]
    return None


# ══════════════════════════════════════════════════════════════════════
# Section 1: Core algebra
# ══════════════════════════════════════════════════════════════════════

assert 111 % 37 == 0     # 111 = 3 × 37
assert 111 == 3 * 37
assert 222 % 37 == 0     # 222 = 6 × 37
assert 222 == 6 * 37
assert 99 % 37 == 25     # 99 ≡ 25 mod 37
assert (-25) % 37 == 12  # -25 ≡ 12 mod 37

# X = 111b - 99d, Y = 111b + 99d
# X ≡ 0 - 25d ≡ 12d mod 37
# Y ≡ 0 + 25d ≡ 25d mod 37
# X + Y = 222b = 6b × 37

# ══════════════════════════════════════════════════════════════════════
# Section 2: 456 / 654 instance (b=5, d=1)
# ══════════════════════════════════════════════════════════════════════

assert 111 * 5 - 99 * 1 == 456
assert 111 * 5 + 99 * 1 == 654
assert 456 + 654 == 1110
assert 1110 == 222 * 5
assert 1110 == 6 * 5 * 37
assert 1110 == 30 * 37
assert 30 in {4, 9, 25, 30}  # sovereign anchor

assert 456 % 37 == 12
assert 654 % 37 == 25
assert orbit_name(456) == 'TESLA'
assert orbit_name(654) == 'SEED'

assert dr(456) == 6
assert dr(654) == 6

# Running sums
assert [4, 4+5, 4+5+6] == [4, 9, 15]
assert [6, 6+5, 6+5+4] == [6, 11, 15]

# Factorizations
assert 456 == 8 * 3 * 19
assert 654 == 2 * 3 * 109
assert isprime(19)
assert isprime(109)
assert 8 in {8, 13, 24}  # cascade base

# ══════════════════════════════════════════════════════════════════════
# Section 3: Stride table
# ══════════════════════════════════════════════════════════════════════

# d=1: fwd≡12, mir≡25, triples=7
# d=2: fwd≡24, mir≡13, triples=5
# d=3: fwd≡36, mir≡1,  triples=3
# d=4: fwd≡11, mir≡26, triples=1

for d in range(1, 5):
    fwd = (12 * d) % 37
    mir = (25 * d) % 37
    assert (fwd + mir) % 37 == 0  # always sums to 0 mod 37
    count = 9 - 2 * d
    assert count > 0

assert [(12*d) % 37 for d in range(1, 5)] == [12, 24, 36, 11]
assert [(25*d) % 37 for d in range(1, 5)] == [25, 13, 1, 26]
assert [9 - 2*d for d in range(1, 5)] == [7, 5, 3, 1]

# Total increasing triples: 7+5+3+1 = 16
assert 7 + 5 + 3 + 1 == 16

# ══════════════════════════════════════════════════════════════════════
# Section 4: Folding vs repetition (mod 37, mod 333, dr)
# ══════════════════════════════════════════════════════════════════════

assert 456 % 37 == 12
assert 654 % 37 == 25
assert 456654 % 37 == 0
assert 654456 % 37 == 0
assert 456456 % 37 == 24
assert 654654 % 37 == 13

assert 456 % 333 == 123
assert 654 % 333 == 321
assert 456654 % 333 == 111
assert 654456 % 333 == 111
assert 456456 % 333 == 246
assert 654654 % 333 == 309

assert dr(456) == 6
assert dr(654) == 6
assert dr(456654) == 3
assert dr(654456) == 3
assert dr(456456) == 3
assert dr(654654) == 3

# Both folds share CRT carrier 111 mod 333
# Repetition doubles the original residues
assert (2 * 12) % 37 == 24  # 456456 ≡ 2×456
assert (2 * 25) % 37 == 13  # 654654 ≡ 2×654

# ══════════════════════════════════════════════════════════════════════
# Section 5: Connection to pair number 23|232|323
# ══════════════════════════════════════════════════════════════════════

assert 232 + 323 == 555
assert 555 == 111 * 5
assert 456 + 654 == 1110
assert 1110 == 222 * 5

# Same center parameter
assert 2 + 3 == 5
assert (4 + 6) / 2 == 5

# 555 = 15 × 37
assert 555 == 15 * 37
# 1110 = 30 × 37
assert 1110 == 30 * 37
# 1110 = 2 × 555
assert 1110 == 2 * 555

# ══════════════════════════════════════════════════════════════════════
# Section 6: Proof — abc + cba ≡ 0 mod 37 iff a+c = 2b
# ══════════════════════════════════════════════════════════════════════

# abc = 100a + 10b + c, cba = 100c + 10b + a
# abc + cba = 101(a+c) + 20b
# 101 ≡ 27 mod 37, 20 ≡ 20 mod 37
assert 101 % 37 == 27

# Forward: a+c = 2b → 27(2b) + 20b = 74b = 2×37×b ≡ 0 mod 37
assert 27 * 2 + 20 == 74
assert 74 == 2 * 37

# Converse: 27(a+c) + 20b ≡ 0 → a+c ≡ 2b mod 37
# 27⁻¹ mod 37 = 11 (since 27×11 = 297 = 8×37+1)
assert (27 * 11) % 37 == 1
# a+c ≡ -20×11×b ≡ -220b mod 37
# -220 mod 37 = 2 (since 220 = 5×37 + 35, -35 ≡ 2 mod 37)
assert (-220) % 37 == 2
# So a+c ≡ 2b mod 37, and for digits a,c ∈ 1..9, a+c ∈ 2..18,
# 2b ∈ 0..18, the only solution is a+c = 2b exactly.

# ══════════════════════════════════════════════════════════════════════
# Section 7: Exhaustive verification — all 810 configs
# ══════════════════════════════════════════════════════════════════════

zero_count = 0
increasing = 0
decreasing = 0
constant = 0

for a in range(1, 10):
    for b in range(0, 10):
        for c in range(1, 10):
            abc = 100 * a + 10 * b + c
            cba = 100 * c + 10 * b + a
            s = abc + cba
            if s % 37 == 0:
                zero_count += 1
                assert a + c == 2 * b
                if a < c:
                    increasing += 1
                elif a > c:
                    decreasing += 1
                else:
                    constant += 1
            if a + c == 2 * b:
                assert s % 37 == 0

assert zero_count == 41
assert increasing == 16
assert decreasing == 16
assert constant == 9
assert increasing + decreasing + constant == 41

# ══════════════════════════════════════════════════════════════════════
# Section 8: 456 spread — digit sum as multiplier
# ══════════════════════════════════════════════════════════════════════

# 456 → 555 by equalizing: 6-1=5, 4+1=5, 5=5
# Digit sum preserved: 4+5+6 = 5+5+5 = 15
assert 4 + 5 + 6 == 15
assert 5 + 5 + 5 == 15
assert 15 * 37 == 555

# 456 ≡ 12 mod 37, 555 ≡ 0 mod 37
# The spread absorbs 456 into the modulus
assert 456 % 37 == 12
assert 555 % 37 == 0
assert 456 - 555 == -99
assert (-99) % 37 == 12

# 12 sits in the 3-cycle containing sovereign anchor 9
assert (26 * 12) % 37 == 16
assert (26 * 16) % 37 == 9
assert (26 * 9) % 37 == 12
assert 9 in {4, 9, 25, 30}

# ══════════════════════════════════════════════════════════════════════
# Section 9: 64 = 33 + 31 = 32 + 32 = 2^6
# ══════════════════════════════════════════════════════════════════════

assert 64 == 33 + 31
assert 64 == 32 + 32
assert 64 == 2**6

# Symmetric split: dr(32)+dr(32) = 5+5 = 10 → 1
assert dr(32) + dr(32) == 10

# Asymmetric split: dr(33)+dr(31) = 6+4 = 10 → 1
assert dr(33) + dr(31) == 10

# Both reach 10 → dr = 1
assert dr(10) == 1

# 64 mod 37 = 27 = 3³
assert 64 % 37 == 27
assert 27 == 3**3
assert 64 - 37 == 27

# 3+3+3+1 = 10 (all digits of 33 and 31)
assert 3 + 3 + 3 + 1 == 10


# ══════════════════════════════════════════════════════════════════════
# OUTPUT
# ══════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("Mirror 456↔654 Generalized Theorem")
    print("=" * 55)

    print("\n── CORE ALGEBRA ──")
    print(f"  X = 111b - 99d, Y = 111b + 99d")
    print(f"  X + Y = 222b = 6b × 37")
    print(f"  X ≡ 12d mod 37, Y ≡ 25d mod 37")
    print(f"  111 = 3×37, 222 = 6×37")

    print("\n── 456 / 654 (b=5, d=1) ──")
    print(f"  456 mod 37 = 12 ∈ TESLA")
    print(f"  654 mod 37 = 25 ∈ SEED")
    print(f"  456 + 654 = 1110 = 30×37 (sovereign anchor × modulus)")
    print(f"  456 = 8×3×19 (cascade × twin prime)")
    print(f"  Running sum: 4→9→15 (passes through DR identity)")

    print("\n── STRIDE TABLE ──")
    for d in range(1, 5):
        fwd = (12*d) % 37
        mir = (25*d) % 37
        cnt = 9 - 2*d
        print(f"  d={d}: fwd≡{fwd:2d}, mir≡{mir:2d}, "
              f"sum≡0, triples={cnt}")
    print(f"  Total: 16 increasing pairs")

    print("\n── FOLD vs REPEAT ──")
    print(f"  456654 ≡ 0 mod 37 (fold absorbs)")
    print(f"  654456 ≡ 0 mod 37 (fold absorbs)")
    print(f"  456456 ≡ 24 mod 37 (repeat doubles)")
    print(f"  654654 ≡ 13 mod 37 (repeat doubles)")
    print(f"  Both folds ≡ 111 mod 333")

    print("\n── PAIR NUMBER CONNECTION ──")
    print(f"  232+323 = 111×5 = 555 = 15×37")
    print(f"  456+654 = 222×5 = 1110 = 30×37")
    print(f"  Center: 2+3 = 5 = (4+6)/2")

    print("\n── PROOF ──")
    print(f"  abc+cba ≡ 0 mod 37 iff a+c = 2b")
    print(f"  101(a+c)+20b, with a+c=2b: 74b = 2×37×b")

    print("\n── EXHAUSTIVE ──")
    print(f"  41 zero-residue configs (of 810 tested)")
    print(f"  16 increasing + 16 decreasing + 9 constant = 41")
    print(f"  Zero discrepancies")

    print("\n── 456 SPREAD ──")
    print(f"  456→555: equalize (6-1=5, 4+1=5)")
    print(f"  Digit sum 15 = 3×5, preserved")
    print(f"  15×37 = 555, digit sum IS the multiplier")

    print()
    print("All assertions passed.")
