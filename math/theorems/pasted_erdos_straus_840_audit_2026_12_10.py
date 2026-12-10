# CLASS: AUDIT
"""
Audit of a pasted JSON (owner's message, 2026-12-10; kept as given in records/pasted_erdos_straus_840_as_given_2026_12_10.json). It came with an upload of run.py
that is byte for byte p36/run.py (SHA-256 9996970d..., records/p_files/p36/run.py), which does not write this JSON; the program that does is not in the upload or the
repository, and the JSON's text does not match any results.json hash in the owner's list under the usual serialisations.

WHAT IT IS: the Erdos-Straus equation 4/p = 1/x + 1/y + 1/z for the primes p <= 10^6 in the six classes 1, 121, 169, 289, 361, 529 mod 840 -- the classes that
  Mordell's identities leave open (outside them a polynomial identity gives a solution); they are exactly the squares of the units mod 840. Outside the repo: verified
  to 10^14 (Swett, 1999), 10^17 (Salez, arXiv 1406.6307, 2014), 10^18 claimed (arXiv 2509.00128, 2025 preprint). No earlier file in the repository.

THE RULE, read off the witnesses and then confirmed on every field: x = ceil(p/4) + k; y = p m, z = p n with (4x - p)/x = 1/m + 1/n; k is the least offset for which
  such m, n exist, and m is the least one ((c m - x)(c n - x) = x^2, c = 4x - p, so m = (d + x)/c for the least divisor d of x^2 with d = -x mod c).
  With this rule the whole JSON is rebuilt and matches the paste character for character.

RIGHT (rebuilt): 78,498 primes; 2,370 in the six classes (395, 409, 388, 384, 394, 400); all 2,370 solved within offset 15, no misses; the histogram
  861, 520, 584, 131, 113, 96, 8, 33, 4, 9, 1, 3, 2, 2, 2, 1; the six first witnesses (1009, 1129, 1201, 1801, 2521, 3049) and the first deepest, p = 87,481 at offset 15;
  every one of the 2,370 decompositions is exact (fractions).
WHAT THE OFFSETS MEASURE: the family y, z both multiples of p, not the equation. With any split of 4/p - 1/x allowed, the deepest offset is 14 (first at p = 118,801),
  the histogram is 861, 520, 594, 129, 132, 81, 13, 28, 1, 3, 2, 2, 1, 1, 2, and 87,481 needs only offset 7:
  4/87481 = 1/21878 + 1/61739716 + 1/5401052095396.
ALSO: the six classes hold fewer primes than the average class (Chebyshev's bias against squares): 2,370 against 6 x 78,494 / 192 = 2,452.9; five of the six are below
  408.8 (121 has 409).

FALSIFICATION: any assertion failing.
"""
import hashlib
import json
import math
import pathlib
from collections import Counter
from fractions import Fraction

import numpy as np
import sympy

ROOT = pathlib.Path(__file__).resolve().parents[2]
TEXT = (ROOT / "records" / "pasted_erdos_straus_840_as_given_2026_12_10.json").read_text()
GIVEN = json.loads(TEXT)

# the upload beside it is p36/run.py again, and the JSON is not a listed results.json
assert hashlib.sha256((ROOT / "records" / "p_files" / "p36" / "run.py").read_bytes()).hexdigest().startswith("9996970de15b")
LISTED = {l.split()[0] for l in (ROOT / "records" / "sha256sums_p36_p42_as_given_2026_12_10.txt").read_text().splitlines() if l.strip()}
forms = [TEXT, TEXT.rstrip("\n")] + [json.dumps(GIVEN, indent=i, sort_keys=s) + nl for i in (1, 2, 4, None) for s in (False, True) for nl in ("", "\n")]
assert not any(hashlib.sha256(f.encode()).hexdigest() in LISTED for f in forms)

X = 10 ** 6
sieve = np.ones(X + 1, dtype=bool)
sieve[:2] = False
for i in range(2, 1001):
    if sieve[i]:
        sieve[i * i::i] = False
PRIMES = [int(p) for p in np.nonzero(sieve)[0]]
UNITS = [r for r in range(840) if math.gcd(r, 840) == 1]
SQUARES = sorted({r * r % 840 for r in UNITS})
assert len(PRIMES) == 78498 and len(UNITS) == 192 and SQUARES == [1, 121, 169, 289, 361, 529]
TARGETS = [p for p in PRIMES if p % 840 in SQUARES]
assert len(TARGETS) == 2370


def divisors(n):
    ds = [1]
    for q, e in sympy.factorint(n).items():
        ds = [d * q ** i for d in ds for i in range(e + 1)]
    return sorted(ds)


def unit_pairs(c, x):                          # c/x = 1/m + 1/n, m <= n, gcd(c, x) = 1
    return [((d + x) // c, (x * x // d + x) // c) for d in divisors(x * x) if d <= x and (d + x) % c == 0 and (x * x // d + x) % c == 0]


def any_split(a, b):                           # a/b = 1/y + 1/z, any y <= z
    return [((d + b) // a, (b * b // d + b) // a) for d in divisors(b * b) if d <= b and (d + b) % a == 0 and (b * b // d + b) % a == 0]


rec, hist, hist_any, k_any = {}, Counter(), Counter(), {}
for p in TARGETS:
    k = 0
    while True:
        x = -(-p // 4) + k
        pairs = unit_pairs(4 * x - p, x)
        if pairs:
            break
        k += 1
    m, n = pairs[0]
    rec[p] = [p, x, p * m, p * n, k]
    hist[k] += 1
    assert Fraction(4, p) == Fraction(1, x) + Fraction(1, p * m) + Fraction(1, p * n)
    j = 0
    while True:
        xx = -(-p // 4) + j
        r = Fraction(4, p) - Fraction(1, xx)
        if any_split(r.numerator, r.denominator):
            break
        j += 1
    k_any[p] = j
    hist_any[j] += 1
    assert j <= k

firsts = {}
for p in TARGETS:
    firsts.setdefault(p % 840, p)
deepest = max(hist)
rebuilt = {
    "bound": X, "offset_cap": 128, "prime_count": len(PRIMES), "target_count": len(TARGETS),
    "by_residue": {str(r): sum(1 for p in TARGETS if p % 840 == r) for r in SQUARES},
    "solved": len(rec), "misses": [],
    "offset_histogram": {str(k): v for k, v in sorted(hist.items())},
    "first_witness_per_class": {str(r): rec[p] for r, p in firsts.items()},
    "first_deepest_witness": rec[min(p for p in TARGETS if rec[p][4] == deepest)],
}
assert json.dumps(rebuilt, indent=2) == TEXT.rstrip("\n")                       # character for character
assert deepest == 15 and rebuilt["first_deepest_witness"] == [87481, 21886, 30880793, 1914609166, 15]

# any split: the offsets of the equation itself
assert dict(sorted(hist_any.items())) == {0: 861, 1: 520, 2: 594, 3: 129, 4: 132, 5: 81, 6: 13, 7: 28, 8: 1, 9: 3, 10: 2, 11: 2, 12: 1, 13: 1, 14: 2}
assert max(hist_any) == 14 and min(p for p in TARGETS if k_any[p] == 14) == 118801 and k_any[87481] == 7
assert Fraction(4, 87481) == Fraction(1, 21878) + Fraction(1, 61739716) + Fraction(1, 5401052095396)
assert -(-87481 // 4) + 7 == 21878

# Chebyshev's bias against the square classes
coprime = sum(1 for p in PRIMES if math.gcd(p, 840) == 1)
assert coprime == 78494 and round(6 * coprime / 192, 1) == 2452.9 and 2370 < 6 * coprime / 192
assert [v for v in rebuilt["by_residue"].values() if v >= coprime / 192] == [409]
print("Erdos-Straus over the six Mordell classes mod 840, p <= 10^6: every field rebuilt, text matches character for character; offsets are for y, z multiples of p")
print("(any split: deepest offset 14 at 118801; 87481 needs 7, not 15)")
print("all assertions passed")
