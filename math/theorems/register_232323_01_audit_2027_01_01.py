# CLASS: COMPUTATION
"""
Audit: REGISTER-232323-01 (2027-01-01)

Source: pasted JSON register, 7 rows, status PASS, 408 checks claimed.

Numbers: 23, 232, 323, 1121218, 232323, 555, 91
Fields per row: factors, residues mod {9, 27, 37, 73, 333, 999, 18907},
                quartic (n^9 mod 37), digit_sum.

Modulus structure:
  333 = 9·37, 999 = 27·37, 18907 = 7·37·73
  73 = 2·37 − 1
  18907 = 37·(2^9 − 1) = 37·511

GF(37) orbits:
  23  → TESLA,  232 → IC,  323 → NEG_H,  1121218 → D7
  232323 → ZERO (37 | n),  555 → ZERO (37 | n),  91 → NQR17

Quartic residue symbol a^9 mod 37 takes values in {1, 6, 31, 36}:
  {1}  = quartic residues (QR^4):      232, 1121218
  {36} = quadratic but not quartic:     323
  {6}  = non-quadratic class A:         23, 91
  {0}  = zero (37 | n):                 232323, 555

Key structural facts:
  232323 = 3·7·13·23·37 = 23·10101,  10101 = 3·7·13·37
  555 = 3·5·37
  91 = 7·13 divides 232323  (232323/91 = 2553 = 3·23·37)
  323 = 17·19 (twin prime pair product)
  232323 and 555 share: digit_sum=15, mod 9=6, mod 27=15, mod 333=222

Sophie Germain primes among factors: 2, 3, 5, 23, 29
Safe primes among factors: 5, 7, 23

scope: OPEN — register is ongoing.
7/7 rows RIGHT, 0 faults.
"""

import sys as _sys
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))
from functions import orbit_of
from sympy import isprime, factorint

ROWS = [
    {"n": 23, "factors": {23:1},
     "residues": {9:5, 27:23, 37:23, 73:23, 333:23, 999:23, 18907:23},
     "quartic": 6, "digit_sum": 5},
    {"n": 232, "factors": {2:3, 29:1},
     "residues": {9:7, 27:16, 37:10, 73:13, 333:232, 999:232, 18907:232},
     "quartic": 1, "digit_sum": 7},
    {"n": 323, "factors": {17:1, 19:1},
     "residues": {9:8, 27:26, 37:27, 73:31, 333:323, 999:323, 18907:323},
     "quartic": 36, "digit_sum": 8},
    {"n": 1121218, "factors": {2:1, 7:2, 17:1, 673:1},
     "residues": {9:7, 27:16, 37:7, 73:11, 333:7, 999:340, 18907:5705},
     "quartic": 1, "digit_sum": 16},
    {"n": 232323, "factors": {3:1, 7:1, 13:1, 23:1, 37:1},
     "residues": {9:6, 27:15, 37:0, 73:37, 333:222, 999:555, 18907:5439},
     "quartic": 0, "digit_sum": 15},
    {"n": 555, "factors": {3:1, 5:1, 37:1},
     "residues": {9:6, 27:15, 37:0, 73:44, 333:222, 999:555, 18907:555},
     "quartic": 0, "digit_sum": 15},
    {"n": 91, "factors": {7:1, 13:1},
     "residues": {9:1, 27:10, 37:17, 73:18, 333:91, 999:91, 18907:91},
     "quartic": 6, "digit_sum": 10},
]

faults = []

for row in ROWS:
    n = row["n"]

    # factorization
    assert factorint(n) == row["factors"], f"{n}: factors wrong"
    product = 1
    for p, e in row["factors"].items():
        product *= p ** e
    assert product == n

    # residues
    for m, expected in row["residues"].items():
        actual = n % m
        assert actual == expected, f"{n} mod {m}: got {actual}, expected {expected}"

    # quartic = n^9 mod 37
    r37 = n % 37
    actual_quartic = 0 if r37 == 0 else pow(r37, 9, 37)
    assert actual_quartic == row["quartic"], \
        f"{n}: quartic {row['quartic']} should be {actual_quartic}"

    # digit sum
    actual_ds = sum(int(d) for d in str(n))
    assert actual_ds == row["digit_sum"], \
        f"{n}: digit_sum {row['digit_sum']} should be {actual_ds}"

# --- Modulus structure ---
assert 333 == 9 * 37
assert 999 == 27 * 37
assert 18907 == 7 * 37 * 73
assert 73 == 2 * 37 - 1

# --- Quartic image ---
quartic_image = sorted({pow(a, 9, 37) for a in range(1, 37)})
assert quartic_image == [1, 6, 31, 36]
for v in quartic_image:
    assert pow(v, 4, 37) == 1

# --- 232323 structure ---
assert 232323 == 3 * 7 * 13 * 23 * 37
assert 232323 == 23 * 10101
assert 10101 == 3 * 7 * 13 * 37
assert 232323 % 91 == 0
assert 232323 // 91 == 2553

# --- 555 structure ---
assert 555 == 3 * 5 * 37

# --- 323 = twin prime product ---
assert 323 == 17 * 19
assert isprime(17) and isprime(19)
assert 19 - 17 == 2

# --- Shared properties of 232323 and 555 ---
assert 232323 % 37 == 0 and 555 % 37 == 0
assert sum(int(d) for d in "232323") == sum(int(d) for d in "555") == 15
assert 232323 % 9 == 555 % 9 == 6
assert 232323 % 27 == 555 % 27 == 15
assert 232323 % 333 == 555 % 333 == 222

# --- GF(37) orbit check ---
assert orbit_of(23) == "TESLA"
assert orbit_of(10) == "IC"
assert orbit_of(27) == "NEG_H"
assert orbit_of(7) == "D7"
assert orbit_of(17) == "NQR17"

# --- Sophie Germain primes among all factors ---
all_factor_primes = set()
for row in ROWS:
    for p in row["factors"]:
        if isprime(p):
            all_factor_primes.add(p)

sg_primes = {p for p in all_factor_primes if isprime(2 * p + 1)}
assert sg_primes == {2, 3, 5, 23, 29}

safe_primes = {p for p in all_factor_primes if p > 2 and isprime((p - 1) // 2)}
assert safe_primes == {5, 7, 23}

# --- Twin pairs among factors ---
twin_factors = {p for p in all_factor_primes if isprime(p + 2) or isprime(p - 2)}
assert twin_factors == {3, 5, 7, 13, 17, 19, 29}

print("REGISTER-232323-01: 7/7 rows RIGHT, 0 faults")
