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
# Section 10: Two-digit mirror chain — corrected (10+k, 10k+1)
# ══════════════════════════════════════════════════════════════════════

# Digit-reversal pairs: 12↔21, 13↔31, ..., 19↔91
# Each sum = 11(k+1), walking GF(37) by steps of 11

expected_chain = {
    2: (12, 21, 33, 33, 6),
    3: (13, 31, 44, 7, 8),
    4: (14, 41, 55, 18, 1),
    5: (15, 51, 66, 29, 3),
    6: (16, 61, 77, 3, 5),
    7: (17, 71, 88, 14, 7),
    8: (18, 81, 99, 25, 9),
    9: (19, 91, 110, 36, 2),
}

for k in range(2, 10):
    a, b = 10 + k, 10 * k + 1
    s = a + b
    exp_a, exp_b, exp_s, exp_r37, exp_dr = expected_chain[k]
    assert a == exp_a
    assert b == exp_b
    assert s == exp_s
    assert s == 11 * (k + 1)
    assert s % 37 == exp_r37
    assert dr(s) == exp_dr
    assert dr(a) == dr(b)
    assert str(a) == str(b)[::-1]

chain_residues = [33, 7, 18, 29, 3, 14, 25, 36]
assert [s % 37 for s in [33, 44, 55, 66, 77, 88, 99, 110]] == chain_residues

# 11 generates order-6 subgroup in GF(37)*
assert pow(11, 6, 37) == 1
for e in [1, 2, 3]:
    assert pow(11, e, 37) != 1

# Chain hits 6 of 12 orbits
chain_orbits = set()
for r in chain_residues:
    chain_orbits.add(orbit_name(r))
assert len(chain_orbits) == 6

# Digital roots cover 8 of 9 nonzero values (missing 4)
chain_drs = {dr(11 * (k + 1)) for k in range(2, 10)}
assert chain_drs == {1, 2, 3, 5, 6, 7, 8, 9}
assert 4 not in chain_drs

# Tail pairs land on same residues
assert (34 + 43) % 37 == (16 + 61) % 37 == 3
assert (17 + 71) % 37 == 88 % 37 == 14
assert (37 + 73) % 37 == 110 % 37 == 36

for a, b in [(34, 43), (17, 71), (37, 73)]:
    assert dr(a) == dr(b)


# ══════════════════════════════════════════════════════════════════════
# Section 11: Quran reference counts × 23 (pair number)
# ══════════════════════════════════════════════════════════════════════

# Reference counts for Isa (Jesus) in the Quran:
#   25 = personal name (Isa)
#   23 = title Ibn Maryam (Son of Mary)
#   11 = title Al-Masih (The Messiah)
#  187 = all direct and indirect references

assert 23 * 25 == 575
assert 23 * 23 == 529
assert 23 * 11 == 253
assert 23 * 187 == 4301

assert 187 == 11 * 17
assert 4301 == 23 * 11 * 17

# Mod 37 residues
assert 575 % 37 == 20
assert 529 % 37 == 11
assert 253 % 37 == 31
assert 4301 % 37 == 9

# 4301 ≡ 9 mod 37 — sovereign anchor
assert 9 in {4, 9, 25, 30}

# 529 = 23² ≡ 11 mod 37 ∈ SA_ST_A = {11, 27, 36}
# Same orbit as 323 mod 37 (=27) and 17+19 (=36)
assert orbit_name(529) == 'SA_ST_A'
assert 323 % 37 == 27
assert orbit_name(323) == 'SA_ST_A'
assert 17 + 19 == 36
assert orbit_name(36) == 'SA_ST_A'

# 253 ≡ 31 — in the 137-map 3-cycle
assert orbit_name(253) == 'NQR17'
assert (26 * 14) % 37 == 31
assert (26 * 31) % 37 == 29
assert (26 * 29) % 37 == 14

# Digital roots
assert dr(575) == 8
assert dr(529) == 7
assert dr(253) == 1
assert dr(4301) == 8

# Counts mod 37
assert 25 % 37 == 25
assert orbit_name(25) == 'SEED'
assert 25 in {4, 9, 25, 30}  # also a sovereign anchor

assert 23 % 37 == 23
assert orbit_name(23) == 'CAS_EXT'

assert 11 % 37 == 11
assert orbit_name(11) == 'SA_ST_A'

assert 187 % 37 == 2
assert orbit_name(187) == 'DARK_A'

# Sum of three distinct counts = 59 prime
assert 25 + 23 + 11 == 59
assert isprime(59)

# 23 × 59 = 1357 — from palindromic frame of 14134725141
assert 23 * 59 == 1357
assert 1357 % 37 == 25
assert orbit_name(1357) == 'SEED'

# 59 mod 37 = 22
assert 59 % 37 == 22

# Sum of ALL four counts = 246 (seed number)
assert 25 + 23 + 11 + 187 == 246
assert 246 % 37 == 24
assert 246 == 2 * 3 * 41
assert orbit_name(246) == 'D7'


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

    print("\n── TWO-DIGIT MIRROR CHAIN ──")
    print(f"  Pairs: (10+k, 10k+1) for k=2..9")
    print(f"  Each sum = 11(k+1), step size 11 in GF(37)")
    print(f"  ord_37(11) = 6")
    for k in range(2, 10):
        s = 11 * (k + 1)
        print(f"  k={k}: ({10+k},{10*k+1}) sum={s:3d} "
              f"mod 37={s%37:2d} dr={dr(s)}")
    print(f"  Hits 6 of 12 orbits, 8 of 9 digital roots")

    print("\n── QURAN REFERENCE COUNTS × 23 ──")
    print(f"  25 (Isa)       × 23 = 575  mod 37=20 ∈ DARK_A")
    print(f"  23 (Ibn Maryam)× 23 = 529  mod 37=11 ∈ SA_ST_A")
    print(f"  11 (Al-Masih)  × 23 = 253  mod 37=31 ∈ NQR17")
    print(f" 187 (all refs)  × 23 = 4301 mod 37= 9 ∈ TESLA (anchor)")
    print(f"  25 + 23 + 11 = 59; 23 × 59 = 1357 (palindromic frame)")
    print(f"  25 + 23 + 11 + 187 = 246 (seed number)")

    print()
    print("All assertions passed.")
