"""
zero_slot_christmas_37_check_2026_12_25.py

Owner's zero-slot table: slot n has n zeros, cumulative = T(n) = n(n+1)/2.
45 zeros appear after slot 4 (slots 5-10). Total across slots 1-10 = 55.

Slot 3 annotated =33 (MICHAEL), slot 4 annotated +31 (137-map 3-cycle).

Session handoff arithmetic, all verified:
  12 + 25 = 37             (December 25 = the modulus)
  p_12 = 37                (12th prime IS the modulus)
  12 base 10 = 10 base 12  (knuckle-counting base)
  62 + 92 = 154            (March 3 + April 2 ordinals)
  p_154 = 887              (prime, digit sum 8+8+7 = 23)
  92 + 93 + 94 = 279       (three April ordinals, = 9 × 31)
  23 + 45 = 68             (pair number + Easter, = 4 × 17)
"""

from sympy import isprime, prime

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
# Section 1: Zero-slot table — triangular numbers
# ══════════════════════════════════════════════════════════════════════

for n in range(1, 11):
    assert n * (n + 1) // 2 == sum(range(1, n + 1))

# After slot 4: slots 5-10
assert sum(range(5, 11)) == 45

# Total: slots 1-10
assert 10 * 11 // 2 == 55

# Slot 4 +31 annotation
assert 4 + 31 == 35

# ══════════════════════════════════════════════════════════════════════
# Section 2: 12 + 25 = 37 — the date is the modulus
# ══════════════════════════════════════════════════════════════════════

assert 12 + 25 == 37
assert prime(12) == 37
assert 3 + 7 == 10
assert dr(37) == 1

# 12 orbits in GF(37)
assert pow(2, 36, 37) == 1
for i in range(1, 36):
    assert pow(2, i, 37) != 1
assert 36 // 3 == 12

# ══════════════════════════════════════════════════════════════════════
# Section 3: Ordinal anchors
# ══════════════════════════════════════════════════════════════════════

# Common (non-leap) year
assert 31 + 28 + 3 == 62     # March 3 = day 62
assert 31 + 28 + 31 + 2 == 92  # April 2 = day 92
assert 31 + 28 + 31 + 3 == 93  # April 3 = day 93

# Leap year
assert 31 + 29 + 31 + 2 == 93  # April 2 = day 93
assert 31 + 29 + 31 + 3 == 94  # April 3 = day 94

# ══════════════════════════════════════════════════════════════════════
# Section 4: 62 + 92 = 154, p_154 = 887
# ══════════════════════════════════════════════════════════════════════

assert 62 + 92 == 154
assert prime(154) == 887
assert isprime(887)

# 887 mod 37 = 36 = -1 mod 37
assert 887 % 37 == 36
assert 36 == 37 - 1
assert orbit_name(887) == 'SA_ST_A'

# 887 digit sum = 23 (the pair number)
assert 8 + 8 + 7 == 23
assert dr(887) == 5
assert dr(23) == 5

# ══════════════════════════════════════════════════════════════════════
# Section 5: 92 + 93 + 94 = 279 = 9 × 31
# ══════════════════════════════════════════════════════════════════════

assert 92 + 93 + 94 == 279
assert 279 == 9 * 31
assert dr(279) == 9
assert 279 % 37 == 20
assert orbit_name(279) == 'DARK_A'

# 31 is in the 137-map 3-cycle {14, 31, 29}
assert (26 * 14) % 37 == 31
assert (26 * 31) % 37 == 29
assert (26 * 29) % 37 == 14

# ══════════════════════════════════════════════════════════════════════
# Section 6: 23 + 45 = 68 = 4 × 17
# ══════════════════════════════════════════════════════════════════════

assert 23 + 45 == 68
assert 68 == 4 * 17
assert 68 % 37 == 31
assert orbit_name(68) == 'NQR17'

# 4 is a sovereign anchor, 17 is prime (twin with 19)
assert 4 in {4, 9, 25, 30}
assert isprime(17)
assert isprime(19)
assert 19 - 17 == 2

# ══════════════════════════════════════════════════════════════════════
# Section 7: Slot annotations — 33 and 31
# ══════════════════════════════════════════════════════════════════════

# 33 = MICHAEL name sum
assert dr(33) == 6
assert 33 % 37 == 33
assert orbit_name(33) == 'C9'

# 31 from 137-map 3-cycle
assert dr(31) == 4
assert 31 % 37 == 31
assert orbit_name(31) == 'NQR17'

# dr(33) + dr(31) = 6 + 4 = 10 → 1
assert dr(33) + dr(31) == 10
assert dr(10) == 1

# dr(43) = 7
assert dr(43) == 7
assert 43 % 37 == 6
assert orbit_name(43) == 'CAS_EXT'

# 33 + 30 = 63, 33 + 31 = 64
assert 33 + 30 == 63
assert 33 + 31 == 64

# 63 mod 37 = 26 = MULT (the 137-map multiplier)
assert 63 % 37 == 26
assert orbit_name(63) == 'IC'

# 64 mod 37 = 27
assert 64 % 37 == 27
assert orbit_name(64) == 'SA_ST_A'

# ══════════════════════════════════════════════════════════════════════
# Section 8: Triangular numbers mod 37
# ══════════════════════════════════════════════════════════════════════

T = [n * (n + 1) // 2 for n in range(1, 11)]
assert T == [1, 3, 6, 10, 15, 21, 28, 36, 45, 55]

T_mod37 = [t % 37 for t in T]
assert T_mod37 == [1, 3, 6, 10, 15, 21, 28, 36, 8, 18]

# T(8) = 36 = -1 mod 37 (one short of the field)
assert T[7] == 36
assert 36 == 37 - 1

# T(9) = 45 ≡ 8 mod 37 ∈ CAS_EXT (same orbit as 23)
assert T[8] == 45
assert 45 % 37 == 8
assert orbit_name(45) == orbit_name(23)  # both CAS_EXT

# T(10) = 55 ≡ 18 mod 37 ∈ D7
assert T[9] == 55
assert 55 % 37 == 18

# ══════════════════════════════════════════════════════════════════════
# Section 9: 154 and 279 through the frameworks
# ══════════════════════════════════════════════════════════════════════

# 154 = 2 × 7 × 11
assert 154 == 2 * 7 * 11
assert 154 % 37 == 6
assert orbit_name(154) == 'CAS_EXT'
assert dr(154) == 1

# 279 = 9 × 31 = 3² × 31
assert 279 == 3**2 * 31

# 154 mod 37 = 6, same orbit as 23 (CAS_EXT)
assert orbit_name(154) == orbit_name(23)


# ══════════════════════════════════════════════════════════════════════
# OUTPUT
# ══════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("Zero-Slot Table — Christmas 37")
    print("=" * 55)

    print("\n── ZERO-SLOT TABLE ──")
    for n in range(1, 11):
        t = n * (n + 1) // 2
        ann = ""
        if n == 3: ann = " =33"
        if n == 4: ann = " +31"
        print(f"  Slot {n:2d}: {n} zeros, T({n})={t:3d}"
              f"  mod 37={t%37:2d} ∈ {orbit_name(t) if t%37 else 'ZERO':10s}"
              f"  dr={dr(t)}{ann}")

    print(f"\n  Slots 5-10 = 45 zeros")
    print(f"  Total 1-10 = 55 zeros")

    print("\n── 12+25=37 ──")
    print(f"  December 25: 12+25=37 (the modulus)")
    print(f"  p_12 = 37 (12th prime = modulus)")
    print(f"  12 orbits in GF(37)")
    print(f"  12 base 10 = 10 base 12")

    print("\n── 887 = p_154 ──")
    print(f"  62+92 = 154 (March 3 + April 2)")
    print(f"  p_154 = 887 (prime)")
    print(f"  887 mod 37 = 36 = -1 mod 37")
    print(f"  8+8+7 = 23 (the pair number)")
    print(f"  dr(887) = 5 = dr(23)")

    print("\n── 279 = 9×31 ──")
    print(f"  92+93+94 = 279 (three April ordinals)")
    print(f"  = 9 × 31 (DR identity × 137-map cycle)")

    print("\n── 68 = 4×17 ──")
    print(f"  23+45 = 68 (pair number + Easter)")
    print(f"  = 4×17 (anchor × twin prime)")
    print(f"  68 mod 37 = 31 ∈ NQR17")

    print("\n── ANNOTATIONS: 33 AND 31 ──")
    print(f"  dr(33)+dr(31) = 6+4 = 10 → 1")
    print(f"  33+30 = 63 ≡ 26 mod 37 (MULT)")
    print(f"  T(9)=45 shares orbit CAS_EXT with 23")

    print()
    print("All assertions passed.")
