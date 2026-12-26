# CLASS: AUDIT
"""
Audit: wave structure 1-[1771]-[1771]-[1771]-[1771]
Pasted computation, re-run against the owner's definitions.

PASTED CLAIMS
==============
1. The palindrome block 1771 = 7 × 11 × 23               — RIGHT
2. dr(1771) = 7                                            — RIGHT
3. N = 11771177117711771 has 17 digits                     — RIGHT
4. 9 ones, 8 sevens                                        — RIGHT
5. Digit sum = 65                                          — RIGHT
6. DR(N) = 2                                               — RIGHT
7. N ≡ 5 (mod 37)                                          — RIGHT
8. "5 = 2⁻¹ (mod 37)"                                     — WRONG: 2⁻¹ = 19
9. ord₃₇(5) = 36, 5 is primitive root                     — RIGHT
10. N = 79845211 × 147424961, both prime                   — RIGHT

FAULT (changes a number):
  The paste claims 5 = 2⁻¹ (mod 37). 2⁻¹ mod 37 = 19 (since 19×2 = 38 ≡ 1).
  The paste contradicts itself in the same line: "19 × 2 = 38 ≡ 1".
  5 = 2²³ mod 37 (not 2⁻¹ = 2³⁵ mod 37 = 19). The conclusion that
  ord₃₇(5) = 36 is still right: gcd(23, 36) = 1.

GF(37) FRAMEWORK
=================
  1771 mod 37 = 32 ∈ SEED = {18, 24, 32}  — the palindrome block is in the seed orbit
  N mod 37 = 5 ∈ CAS_EXT = {5, 13, 19}    — the full wave lands in the Fibonacci/R30 orbit
  Factor 79845211 mod 37 = 25 ∈ SA_ST_B    — sovereign anchor/target B
  Factor 147424961 mod 37 = 15 ∈ DARK_A    — dark A orbit
  Check: 25 × 15 mod 37 = 375 mod 37 = 5  — right, factor residues multiply to N's residue

  Prime factors of 1771:
    7 mod 37 = 7 ∈ D7; twin pair (5, 7)
    11 mod 37 = 11 ∈ NEG_H; twin pair (11, 13)
    23 mod 37 = 23 ∈ TESLA; not in a twin pair (21=3×7, 25=5²)

  Digit count 17 mod 37 = 17 ∈ NQR17 = {17, 22, 35}; DR(17) = 8
  Digit sum 65 mod 37 = 28 ∈ SA_ST_B; DR(65) = 2 = DR(N)

CONNECTIONS TO REPO
====================
  - 1771 mod 37 = 32 ∈ SEED: same orbit as 246 (mod 37=24), F(10) (mod 37=18), Collatz fixed point 18
  - N mod 37 = 5 ∈ CAS_EXT: CAS_EXT = {5, 13, 19} are ALL Fibonacci values (F(5)=5, F(7)=13, α(37)=19)
    and active prime steps in Rule 30 center column (T377, T242)
  - 5 is a primitive root mod 37 (ord=36), just like 2: the full wave's residue generates F₃₇*
  - 7 × 11 × 23: three primes spanning D7 × NEG_H × TESLA = three distinct orbits
  - 17 digits: 17 ∈ NQR17, the quadratic non-residue orbit
  - The semiprime factorization splits SA_ST_B × DARK_A → CAS_EXT (orbit multiplication)
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from functions import dr_pos as dr, orbit_of
from math import isqrt


def is_prime(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i <= isqrt(n):
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def run():
    checks = []
    def c(name, cond):
        assert cond, f"FAILED: {name}"
        checks.append(name)

    N = 11771177117711771
    s = str(N)

    # === Section 1: Block 1771 ===
    c("1771 = 7 × 11 × 23", 7 * 11 * 23 == 1771)
    c("1771 is palindrome", str(1771) == str(1771)[::-1])
    c("dr(1771) = 7", dr(1771) == 7)
    c("7 is prime", is_prime(7))
    c("11 is prime", is_prime(11))
    c("23 is prime", is_prime(23))

    # === Section 2: Full 17-digit string ===
    c("N has 17 digits", len(s) == 17)
    c("17 is prime", is_prime(17))
    c("9 ones", s.count('1') == 9)
    c("8 sevens", s.count('7') == 8)
    c("only 1s and 7s", set(s) == {'1', '7'})
    c("digit sum = 65", 9 * 1 + 8 * 7 == 65)
    c("DR(N) = 2", dr(N) == 2)
    c("N mod 37 = 5", N % 37 == 5)

    # === Section 3: FAULT — 2⁻¹ mod 37 ===
    c("2⁻¹ mod 37 = 19 (NOT 5)", pow(2, -1, 37) == 19)
    c("19 × 2 ≡ 1 mod 37", 19 * 2 % 37 == 1)
    c("5 × 2 = 10 ≠ 1 mod 37", 5 * 2 % 37 == 10)
    c("5 = 2²³ mod 37", pow(2, 23, 37) == 5)

    # === Section 4: ord and primitive root ===
    c("ord₃₇(5) = 36", all(pow(5, d, 37) != 1 for d in range(1, 36)) and pow(5, 36, 37) == 1)
    c("5 is primitive root mod 37", pow(5, 36, 37) == 1 and
      all(pow(5, d, 37) != 1 for d in [1, 2, 3, 4, 6, 9, 12, 18]))
    c("gcd(23, 36) = 1", __import__('math').gcd(23, 36) == 1)

    # === Section 5: Semiprime factorization ===
    a, b = 79845211, 147424961
    c("N = 79845211 × 147424961", a * b == N)
    c("79845211 is prime", is_prime(a))
    c("147424961 is prime", is_prime(b))
    c("N is semiprime (exactly 2 prime factors)", is_prime(a) and is_prime(b) and a * b == N)

    # === Section 6: GF(37) framework ===
    c("1771 mod 37 = 32 ∈ SEED", 1771 % 37 == 32 and orbit_of(1771) == "SEED")
    c("N mod 37 = 5 ∈ CAS_EXT", N % 37 == 5 and orbit_of(N) == "CAS_EXT")
    c("factor residues multiply: 25×15 mod 37 = 5", a % 37 * (b % 37) % 37 == 5)
    c("79845211 mod 37 = 25 ∈ SA_ST_B", a % 37 == 25 and orbit_of(a) == "SA_ST_B")
    c("147424961 mod 37 = 15 ∈ DARK_A", b % 37 == 15 and orbit_of(b) == "DARK_A")

    # === Section 7: Twin prime structure of 1771's factors ===
    c("7 ∈ D7", orbit_of(7) == "D7")
    c("11 ∈ NEG_H", orbit_of(11) == "NEG_H")
    c("23 ∈ TESLA", orbit_of(23) == "TESLA")
    c("(5,7) is twin pair", is_prime(5) and is_prime(7) and 7 - 5 == 2)
    c("(11,13) is twin pair", is_prime(11) and is_prime(13) and 13 - 11 == 2)
    c("23 not in twin pair", not is_prime(21) and not is_prime(25))

    # === Section 8: Concatenation structure ===
    c("1-[1771]⁴ concatenation", "1" + "1771" * 4 == s)
    c("17 mod 37 = 17 ∈ NQR17", 17 % 37 == 17 and orbit_of(17) == "NQR17")
    c("65 mod 37 = 28 ∈ SA_ST_B", 65 % 37 == 28 and orbit_of(65) == "SA_ST_B")

    print(f"All {len(checks)} checks passed.")
    for name in checks:
        print(f"  ✓ {name}")


if __name__ == "__main__":
    run()
