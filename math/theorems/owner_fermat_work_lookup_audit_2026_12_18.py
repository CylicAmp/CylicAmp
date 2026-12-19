# CLASS: AUDIT
"""
The owner, 2026-12-18: "look up my work on Fermans work". Read as Fermat: the name as typed is in no file of the repository, no mail
and no message of this session (searched 2026-12-18); "Fermat" is in 56 files. Every Python file among them was run on 2026-12-18:
41 of 42 ran clean that day; the 42nd (experiments/sofia_search.py) needs gmpy2, and no install was tried. Installed 2026-12-19
with one pip command (gmpy2 2.3.2), it runs clean: 7 pairs found (math/theorems/sofia_search_run_audit_2026_12_19.py).

THE OWNER'S OWN LINES ON FERMAT (re-checked below, all right):
  1. THEOREM 82, 2026-07-29 (math/theorems/ghost_kervaire_chain_gf37.py), the owner's input "2+4 = 6+7 = 14+16 = 30+32 = 62+12+4+2":
       groups 2+4 = 6, 6+7 = 13, 14+16 = 30, 30+32 = 62, 62+12+4+2 = 80; gaps 7, 17, 32, 18, and 7+17+32+18 = 74 = 2 x 37.
       The Fermat-SEAM identity: K(p) = 2^p - 2 = 0 mod p for every prime p (Fermat's little theorem); K(37) = 137,438,953,470 = 37 x 3,714,566,310.
  2. The Carmichael table, 2026-06-28 (math/theorems/carmichael_dr_audit.py, the owner's code output): the 11 Carmichael numbers up to 41041 --
       561 1105 1729 2465 2821 6601 8911 10585 15841 29341 41041 -- are exactly all of them, every factor root and number root right;
       29341 = 13 x 37 x 61, so 37 is no Fermat base for it (gcd 37).
  3. THEOREM 434, 2026-10-10 (math/theorems/theorem_434_fermat_little_theorem_gf37.py, author line Michael Warren Song, the supplied
       fermat_little.py): a^(p-1) = 1 mod p over 15 primes x 5 bases; at 37, a^36 = 1 for all 36 units.

ON FERMAT ELSEWHERE IN THE REPOSITORY (all run clean):
  146 -> 257 -> 368 (2026-07-23, seq_146_257_368_gf37.py): step 111 = 3 x 37, all three = 35 = -2 mod 37; 257 = F3 = 2^8 + 1.
  T257 (2026-08-31): 257 = 35 mod 37, 137-map orbit 17 -> 35 -> 22. T255: 255 + 2 = 257.
  T106 (2026-08-01): F_n mod 37 = 3, 5, 17, 35, 10 for the five known Fermat primes; period 6 from n = 2: 17 35 10 8 13 34.
  goldilocks_prime.py (2026-05-25): 2^64 - 2^32 + 1 - 1 = 2^32 x (2^32 - 1), and 2^32 - 1 = 3 x 5 x 17 x 257 x 65537 = F0 F1 F2 F3 F4.
  4n + 1 to 1001 (2026-06-29, mod4_1_sequence_audit.py): 80 primes, each a sum of two squares (Fermat's two-square theorem); 37 = 1 + 36.
  pseudoprime_audit.py, korselt_proof_audit.py (2026-06-28): 341 = 11 x 31 passes base 2; 561 = 3 x 11 x 17 is the least Carmichael number.
  theorem_365 (2026-09-18): 37 is the first irregular prime (Kummer's proof of Fermat's Last Theorem covers regular exponents).
  mersenne_seam_kervaire_gf37.py, EGOR V6 Pocklington (2026-12-07): Fermat's little theorem used as a step.

WRONG, corrected 2026-12-18 (numbers unchanged, labels fixed):
  a. goldilocks_prime.py said "F0=3=2^1+1 is not a Fermat prime (not a power of 2 exponent)" and "product of Fermat primes F1-F4":
     3 = 2^(2^0) + 1, exponent 1 = 2^0, so 3 is F0, the first Fermat prime; 2^32 - 1 is the product of all five, F0..F4.
  b. theorem_106 said the five Fermat primes "map onto distinct named classes": F2 = 17 and F3 = 257 = 35 share BASIN_Y = {17, 22, 35}
     (one 137-map orbit), so five primes land in four classes; and "(period: n=0 mod 6 -> same as n=2)": the period-6 cycle starts at
     n = 2, so F6 = 13 matches F12, not F2 = 17.
"""
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
T = ROOT / "math" / "theorems"


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    r = int(math.isqrt(n))
    return all(n % q for q in range(3, r + 1, 2))


def factor(n):
    f, q = [], 2
    while q * q <= n:
        while n % q == 0:
            f.append(q)
            n //= q
        q += 1
    if n > 1:
        f.append(n)
    return f


def dr(n):
    return 1 + (n - 1) % 9


# ---- 1. THEOREM 82: the owner's chain and the Fermat-SEAM identity ----
groups = [(2, 4), (6, 7), (14, 16), (30, 32), (62, 12, 4, 2)]
sums = [sum(g) for g in groups]
assert sums == [6, 13, 30, 62, 80]
gaps = [b - a for a, b in zip(sums, sums[1:])]
assert gaps == [7, 17, 32, 18] and sum(gaps) == 74 == 2 * 37
assert all(pow(2, p, p) == 2 % p for p in range(2, 10000) if is_prime(p))       # 2^p - 2 = 0 mod p
assert 2 ** 37 - 2 == 137438953470 == 37 * 3714566310
assert any(pow(2, n, n) != 2 for n in range(4, 400) if not is_prime(n))          # the converse fails (341 passes base 2 later)
ghost = (T / "ghost_kervaire_chain_gf37.py").read_text(encoding="utf-8")
assert "USER INPUT: 2+4 = 6+7 = 14+16 = 30+32 = 62+12+4+2" in ghost and "Fermat-SEAM" in ghost

# ---- 2. the owner's Carmichael table ----
TABLE = {561: ([3, 11, 17], [3, 2, 8], 3), 1105: ([5, 13, 17], [5, 4, 8], 7), 1729: ([7, 13, 19], [7, 4, 1], 1),
         2465: ([5, 17, 29], [5, 8, 2], 8), 2821: ([7, 13, 31], [7, 4, 4], 4), 6601: ([7, 23, 41], [7, 5, 5], 4),
         8911: ([7, 19, 67], [7, 1, 4], 1), 10585: ([5, 29, 73], [5, 2, 1], 1), 15841: ([7, 31, 73], [7, 4, 1], 1),
         29341: ([13, 37, 61], [4, 1, 7], 1), 41041: ([7, 11, 13, 41], [7, 2, 4, 5], 1)}


def carmichael(n):
    f = factor(n)
    return len(f) > 1 and len(set(f)) == len(f) and all((n - 1) % (q - 1) == 0 for q in f)


assert [n for n in range(3, 41042) if carmichael(n)] == sorted(TABLE)
for n, (fs, fdr, ndr) in TABLE.items():
    assert factor(n) == fs and [dr(q) for q in fs] == fdr and dr(n) == ndr, n
    assert all(pow(a, n - 1, n) == 1 for a in range(2, 60) if math.gcd(a, n) == 1), n
assert math.gcd(37, 29341) == 37 and pow(37, 29340, 29341) != 1
assert "TABLE (user's code output, verified)" in (T / "carmichael_dr_audit.py").read_text(encoding="utf-8")

# ---- 3. THEOREM 434 ----
t434 = (T / "theorem_434_fermat_little_theorem_gf37.py").read_text(encoding="utf-8")
assert "Author: Michael Warren Song" in t434 and "fermat_little.py" in t434
PR15 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 97, 101, 1009, 104729]
assert all(is_prime(p) for p in PR15) and len(PR15) == 15
assert all(pow(a, p - 1, p) == 1 for p in PR15 for a in (2, 3, 5, 7, 10) if a % p)
assert all(pow(a, 36, 37) == 1 for a in range(1, 37))

# ---- elsewhere in the repository ----
assert [n % 37 for n in (146, 257, 368)] == [35, 35, 35] and 257 - 146 == 368 - 257 == 111 == 3 * 37 and 35 == 37 - 2
FERMAT = [2 ** (2 ** n) + 1 for n in range(5)]
assert FERMAT == [3, 5, 17, 257, 65537] and all(is_prime(f) for f in FERMAT)
assert not is_prime(2 ** 32 + 1) and 2 ** 32 + 1 == 641 * 6700417                 # F5 composite (Euler)
assert math.prod(FERMAT) == 2 ** 32 - 1 and (2 ** 64 - 2 ** 32 + 1) - 1 == 2 ** 32 * (2 ** 32 - 1)
assert [f % 37 for f in FERMAT] == [3, 5, 17, 35, 10]
assert (17 * 26) % 37 == 35 and (35 * 26) % 37 == 22 and (22 * 26) % 37 == 17      # one 137-map orbit {17, 35, 22}


def fermat_mod37(n):
    return (pow(2, pow(2, n, 36), 37) + 1) % 37


cycle = [fermat_mod37(n) for n in range(2, 8)]
assert cycle == [17, 35, 10, 8, 13, 34]
assert all(fermat_mod37(n) == cycle[(n - 2) % 6] for n in range(2, 40))
assert fermat_mod37(6) == fermat_mod37(12) == 13 != fermat_mod37(2) == 17
four_n_plus_1 = [n for n in range(1, 1002, 4) if is_prime(n)]
assert len(four_n_plus_1) == 80
assert all(any(math.isqrt(p - a * a) ** 2 == p - a * a for a in range(1, math.isqrt(p) + 1)) for p in four_n_plus_1)
assert 37 == 1 ** 2 + 6 ** 2
assert pow(2, 340, 341) == 1 and 341 == 11 * 31 and pow(3, 340, 341) != 1
assert carmichael(561) and not any(carmichael(n) for n in range(3, 561))

# ---- the two corrections ----
gold = (T / "goldilocks_prime.py").read_text(encoding="utf-8")
assert "is not a Fermat prime (not a power of 2 exponent)" not in gold and '"F0": 3' in gold
assert "product of the five known Fermat primes F0–F4" in gold
t106 = (T / "theorem_106_mohr_mascheroni_gf37.py").read_text(encoding="utf-8")
assert "map onto four named classes" in t106 and "(period 6 from n=2: n=6 matches n=12, not n=2)" in t106
assert "(period: n≡0 mod 6 → same as n=2)" not in t106

# ---- the files the lookup names exist ----
for name in ("ghost_kervaire_chain_gf37", "carmichael_dr_audit", "theorem_434_fermat_little_theorem_gf37", "seq_146_257_368_gf37",
             "theorem_257_fermat_prime_f3_gf37", "theorem_255_n255_d7_binary_gf37", "theorem_106_mohr_mascheroni_gf37", "goldilocks_prime",
             "mod4_1_sequence_audit", "pseudoprime_audit", "korselt_proof_audit", "theorem_365_37_first_irregular_prime",
             "mersenne_seam_kervaire_gf37", "gaussian_integers_gf37", "pasted_egor_v6_pocklington_certification_built_2026_12_07"):
    assert "fermat" in (T / (name + ".py")).read_text(encoding="utf-8").lower(), name

print("Fermat in the owner's work: T82 chain 6 13 30 62 80, gaps sum 74 = 2 x 37, 2^p - 2 = 0 mod p; Carmichael table (11, all right);")
print("  T434 right; F0..F4 mod 37 = 3 5 17 35 10, period 6 from n = 2; two labels corrected (F0 = 3 is Fermat; F2, F3 share a class)")
print("all assertions passed")
