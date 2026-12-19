# CLASS: AUDIT
"""
A CSV pasted 2026-12-18 with no words: 100 rows, a and b = 0 .. 9, 12 columns. Kept as given in
records/pasted_gaussian_split_table_as_given_2026_12_19.csv.

THE RULES THE COLUMNS FOLLOW (found by fitting, then checked on every row -- 100 of 100 right, 0 wrong):
    norm                       = a^2 + b^2
    gaussian_prime             a + bi is a Gaussian prime:
                                 a and b both non-zero and a^2 + b^2 a prime, or
                                 one of them 0 and the other a prime that is 3 mod 4
    gaussian_retained          = (a, b) when gaussian_prime, else (0, 0);   gaussian_transfer = (a, b) - retained
    component_prime_retained   real part: a when a is a prime, else 0;   imaginary part: b when b is a prime, else 0
    component_prime_transfer   = (a, b) - component_prime_retained
The whole table is regenerated from these rules below and matches the pasted text character for character.
The words "retained" and "transfer" are in no other table of the repository (searched 2026-12-19); the paste gives no
statement of what they are for -- the rules above are what its numbers do.

WHAT THE TABLE SHOWS, each checked below:
  1. Gaussian primes in the box: 29 counted as the rows give them; 27 up to units, since 3 and 3i are one prime times a
     unit, and so are 7 and 7i. Off the axes 25: 1+i (norm 2) and 12 norms twice each, a+bi and b+ai; on the axes 4.
  2. Norms of the Gaussian primes: 2 5 9 13 17 29 37 41 49 53 61 73 89 97 113 (9 = 3^2 and 49 = 7^2 from the axes).
  3. Fermat's two-square theorem: every prime that is 1 mod 4 below 100 is a norm here -- 5 13 17 29 37 41 53 61 73 89 97,
     11 of 11 -- because p < 100 makes both squares at most 81. Above 100 only 113 = 7^2 + 8^2 fits in the box; 101 = 10^2 + 1^2
     and 109 = 10^2 + 3^2 need a 10. The box edge leaves them out, not the theorem.
  4. No norm is 3 mod 4 (a square is 0 or 1 mod 4), so 3, 7, 11, 19, ... are never norms; 3 and 7 appear only as axis primes.
  5. 2 and 5 on the axes are not Gaussian primes -- 2 = -i(1+i)^2, 5 = (2+i)(2-i) -- and the table marks them False: right.
  6. Both parts prime ({2,3,5,7} x {2,3,5,7}): 16 rows, and 6 of them are Gaussian primes -- 2+3i 3+2i 2+5i 5+2i 2+7i 7+2i,
     norms 13 29 53. Forced: two odd parts give an even norm above 2, so one part must be 2; 2^2 + 3^2 = 13, 2^2 + 5^2 = 29,
     2^2 + 7^2 = 53 are prime and 2^2 + 2^2 = 8 is not. So the two splits keep the same number in 6 rows of 16.
     The two "retained" pairs are equal in 39 of 100 rows: 10 that keep a non-zero number -- the 6 above and the axis primes
     3, 3i, 7, 7i, where 0 + 3i keeps (0, 3) both ways -- and 29 where both keep (0, 0).
  7. Column totals: every part column adds to 450 = 10 x (0 + 1 + ... + 9): Gaussian 119 kept + 331 passed on, component 170
     kept + 280 passed on; real and imaginary totals are equal because the table is the same with a and b swapped. Norms add to
     5700 = 2 x 10 x 285 (285 = 0^2 + ... + 9^2). All counts are given with and without the zero row: 100 rows with 0 + 0i,
     99 without; the zero row has norm 0, is not a Gaussian prime and changes no total.

CONNECTED TO WHAT THE REPOSITORY ALREADY HAS:
  - math/theorems/gaussian_integers_gf37.py, Theorem G1: 37 = (6+i)(6-i). Here rows 1+6i and 6+1i, norm 37, both True: right.
    Its Theorem G5, N(11+4i) = 137, is outside this box (11 > 9).
  - math/theorems/owner_fermat_work_lookup_audit_2026_12_18.py: the two-square theorem in the owner's 06-29 run
    (mod4_1_sequence_audit.py, 80 primes 4n+1 up to 1001, each a sum of two squares); item 3 is the same theorem in the box.
Framework run on the numbers: records/gf37_audit_gaussian_split_table_2026_12_19.txt.

FALSIFICATION: any assertion failing.
"""
import csv
import io
import pathlib

from sympy import isprime

ROOT = pathlib.Path(__file__).resolve().parents[2]
TEXT = (ROOT / "records" / "pasted_gaussian_split_table_as_given_2026_12_19.csv").read_text(encoding="utf-8")
ROWS = list(csv.DictReader(io.StringIO(TEXT)))
HEADER = ("real,imaginary,norm,gaussian_prime,gaussian_retained_real,gaussian_retained_imaginary,gaussian_transfer_real,"
          "gaussian_transfer_imaginary,component_prime_retained_real,component_prime_retained_imaginary,"
          "component_prime_transfer_real,component_prime_transfer_imaginary")


def gaussian_prime(a, b):
    if a != 0 and b != 0:
        return isprime(a * a + b * b)
    x = abs(a) + abs(b)
    return isprime(x) and x % 4 == 3


def row(a, b):
    g = gaussian_prime(a, b)
    ka, kb = (a if isprime(a) else 0), (b if isprime(b) else 0)
    vals = [a, b, a * a + b * b, g, a if g else 0, b if g else 0, 0 if g else a, 0 if g else b, ka, kb, a - ka, b - kb]
    return ",".join(str(v) for v in vals)


# the whole table, regenerated from the rules, equals the paste character for character
assert TEXT == "\n".join([HEADER] + [row(a, b) for a in range(10) for b in range(10)]) + "\n"
assert len(ROWS) == 100 and len({(r["real"], r["imaginary"]) for r in ROWS}) == 100

V = [{k: (v == "True" if k == "gaussian_prime" else int(v)) for k, v in r.items()} for r in ROWS]
GP = [(r["real"], r["imaginary"]) for r in V if r["gaussian_prime"]]

# 1. 29 as listed, 27 up to units, 25 off the axes
assert len(GP) == 29
assert len({min((a, b), (b, a)) if 0 in (a, b) else (a, b) for a, b in GP}) == 27
assert sum(1 for a, b in GP if a and b) == 25 and sum(1 for a, b in GP if not (a and b)) == 4

# 2. the norms
NORMS = sorted({a * a + b * b for a, b in GP})
assert NORMS == [2, 5, 9, 13, 17, 29, 37, 41, 49, 53, 61, 73, 89, 97, 113]

# 3. two-square theorem: every prime 1 mod 4 below 100 is a norm, each from two rows
P1 = [p for p in range(2, 100) if isprime(p) and p % 4 == 1]
assert P1 == [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97]
for p in P1:
    assert sorted((a, b) for a, b in GP if a * a + b * b == p) == sorted({(a, b) for a in range(10) for b in range(10)
                                                                         if a * a + b * b == p}) and \
        len([1 for a, b in GP if a * a + b * b == p]) == 2, p
assert 113 == 7 ** 2 + 8 ** 2 and 101 == 10 ** 2 + 1 and 109 == 10 ** 2 + 3 ** 2
assert all(r["norm"] != 101 and r["norm"] != 109 for r in V)

# 4. no norm is 3 mod 4
assert all(r["norm"] % 4 != 3 for r in V)

# 5. 2 and 5 on the axes are not Gaussian primes; 3 and 7 are
for a, b, want in [(2, 0, False), (0, 2, False), (5, 0, False), (0, 5, False), (3, 0, True), (0, 3, True), (7, 0, True), (0, 7, True)]:
    assert next(r["gaussian_prime"] for r in V if (r["real"], r["imaginary"]) == (a, b)) is want, (a, b)
assert complex(0, -1) * complex(1, 1) ** 2 == 2 and complex(2, 1) * complex(2, -1) == 5

# 6. both parts prime: 16 rows, 6 Gaussian primes, each with a part equal to 2
BOTH = [(r["real"], r["imaginary"]) for r in V if isprime(r["real"]) and isprime(r["imaginary"])]
assert len(BOTH) == 16
BOTH_GP = [x for x in BOTH if x in GP]
assert sorted(BOTH_GP) == [(2, 3), (2, 5), (2, 7), (3, 2), (5, 2), (7, 2)]
assert all(2 in x for x in BOTH_GP) and sorted({a * a + b * b for a, b in BOTH_GP}) == [13, 29, 53]
assert all((a * a + b * b) % 2 == 0 for a, b in BOTH if a % 2 and b % 2)
SAME = [r for r in V if (r["gaussian_retained_real"], r["gaussian_retained_imaginary"])
        == (r["component_prime_retained_real"], r["component_prime_retained_imaginary"])]
SAME_NZ = sorted((r["real"], r["imaginary"]) for r in SAME if r["gaussian_retained_real"] or r["gaussian_retained_imaginary"])
assert len(SAME) == 39 and SAME_NZ == sorted(BOTH_GP + [(0, 3), (3, 0), (0, 7), (7, 0)])


# 7. totals, with and without the zero row
def tot(k, rows=V):
    return sum(r[k] for r in rows)


for part in ("real", "imaginary"):
    assert tot(part) == 450
    assert tot("gaussian_retained_" + part) == 119 and tot("gaussian_transfer_" + part) == 331
    assert tot("component_prime_retained_" + part) == 170 and tot("component_prime_transfer_" + part) == 280
assert tot("norm") == 5700 == 2 * 10 * sum(i * i for i in range(10))
NONZERO = [r for r in V if (r["real"], r["imaginary"]) != (0, 0)]
assert len(NONZERO) == 99 and tot("norm", NONZERO) == 5700 and sum(r["gaussian_prime"] for r in NONZERO) == 29

# connection: 37 = (6+i)(6-i), Theorem G1 of gaussian_integers_gf37.py
assert {(1, 6), (6, 1)} <= set(GP) and complex(6, 1) * complex(6, -1) == 37
G1 = (ROOT / "math" / "theorems" / "gaussian_integers_gf37.py").read_text(encoding="utf-8")
assert "37 = (6+i)(6-i)" in G1 and "N(11+4i) = 11² + 4² = 121 + 16 = 137" in G1

print("all assertions passed")
