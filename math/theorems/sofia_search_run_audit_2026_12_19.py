# CLASS: AUDIT
"""
experiments/sofia_search.py, run 2026-12-19 after `pip install gmpy2` (gmpy2 2.3.2, one command, a few seconds; gmpy2 has been listed
in requirements-optional.txt for this script since 2026-12-09). On 2026-12-18 the Fermat lookup ran 41 of the 42 Fermat files and
reported this one as needing gmpy2 without trying the install; it is now run. Output kept as given in
records/sofia_search_run_2026_12_19.txt.

WHAT THE SCRIPT SEARCHES: Sophie Germain pairs p = k x 2^n - 1, q = 2p + 1, with p = 26 mod 37 -- the class of the record prime
2618163402417 x 2^1290000 - 1 (Theorem 69, math/theorems/sofia_germain_prime_gf37.py: k = 11 mod 37, n mod 36 = 12, 2^12 = 26,
p = 11 x 26 - 1 = 285 = 26 mod 37). For each n it steps k through the one class mod 37 that gives p = 26, k from 3 to 5,000,000.

THE RUN (each line checked below):
    n = 500    2^500 = 7 mod 37,   k = 25 mod 37:   6 pairs   k = 167709 1220100 3212772 3445095 3599385 4766550
    n = 1000   2^1000 = 12 mod 37, k = 30 mod 37:   1 pair    k = 2506077
    n = 2000   2^2000 = 33 mod 37, k = 21 mod 37:   0
    n = 5000   2^5000 = 7 mod 37,  k = 25 mod 37:   0
    total 7; every p = 26 mod 37 and every q = 2 x 26 + 1 = 53 = 16 mod 37; digits 156 157 158 158 158 158 308.
  Independent check: each p and q re-tested here with sympy's isprime (strong BPSW, a different test from the script's 15-round
  Miller-Rabin): all 14 prime.

THE SAME SEARCH OVER EVERY k (baseline, run here 2026-12-19 with the script's own sieve and Miller-Rabin, every residue of k,
k from 3 to 5,000,000; kept in records/sofia_search_baseline_every_k_2026_12_19.json; each pair re-tested below with sympy):
    n = 500: 90 pairs,   n = 1000: 34,   n = 2000: 6   -- 130 in all.
  The pairs in the 26 class among them are exactly the 7 above, the same k's -- the two runs agree.
  p can sit in 35 classes mod 37: not 0 (p is a prime above 37) and not 18 (then q = 37 = 0). The mean per class is
  90/35 = 2.57, 34/35 = 0.97, 6/35 = 0.17; the 26 class has 6, 1, 0 -- 7 of 130 against a mean of 130/35 = 3.71. At n = 500 it ties
  with class 34 for the most (6). The class step tests 1 k in 37 and finds the pairs of that class; it does not make pairs more
  frequent. n = 5000 was searched in the 26 class only (34 s); over every k it would take about 37 x 34 s = 21 minutes, not run.

THE RECORD LINE the script prints, "2618163402417 x 2^1290000 - 1 (~388k digits)": right -- rank 1 of the Prime Pages Sophie Germain
list, 388342 digits, Feb 2016 (https://t5k.org/top20/page.php?id=2, read 2026-12-19); the digit count is re-computed below.
Framework run on the 7 k values: records/gf37_audit_sofia_k_values_2026_12_19.txt.

FALSIFICATION: any assertion failing.
"""
import json
import math
import pathlib
import re

from sympy import isprime

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = (ROOT / "records" / "sofia_search_run_2026_12_19.txt").read_text(encoding="utf-8")
BASE = {int(n): ks for n, ks in json.loads((ROOT / "records" / "sofia_search_baseline_every_k_2026_12_19.json").read_text()).items()}
SCRIPT = (ROOT / "experiments" / "sofia_search.py").read_text(encoding="utf-8")

FOUND = {500: [167709, 1220100, 3212772, 3445095, 3599385, 4766550], 1000: [2506077], 2000: [], 5000: []}
DIGITS = {167709: 156, 1220100: 157, 3212772: 158, 3445095: 158, 3599385: 158, 4766550: 158, 2506077: 308}

# the output as given: each n line, each count, each pair
for n, two, kk in [(500, 7, 25), (1000, 12, 30), (2000, 33, 21), (5000, 7, 25)]:
    assert pow(2, n, 37) == two and (kk * two - 1) % 37 == 26 and kk == (27 * pow(two, 35, 37)) % 37
    assert "n=%d  2^n≡%d mod37  need k≡%d mod37" % (n, two, kk) in OUT
    assert all(k % 37 == kk for k in FOUND[n])
found_lines = re.findall(r"\*\*\* FOUND: k=(\d+), n=(\d+), digits=(\d+)", OUT)
assert [(int(k), int(n), int(d)) for k, n, d in found_lines] == [(k, n, DIGITS[k]) for n in (500, 1000) for k in FOUND[n]]
assert "SUMMARY: 7 Sofia primes found" in OUT and OUT.count(" 0 found  (") == 2

# independent primality, residues, digit counts
for n, ks in FOUND.items():
    for k in ks:
        p = k * 2 ** n - 1
        q = 2 * p + 1
        assert isprime(p) and isprime(q), (k, n)
        assert p % 37 == 26 and q % 37 == 16 and len(str(p)) == DIGITS[k]

# the script's own residue table (docstring)
assert pow(2, 12, 37) == 26 and (11 * 26) % 37 == 27      # n = 12 mod 36: k = 11
assert pow(2, 0, 37) == 1 and (27 * 1) % 37 == 27          # n = 0 mod 36: k = 27
assert pow(2, 6, 37) == 27 and (1 * 27) % 37 == 27         # n = 6 mod 36: k = 1
assert "with n ≡ 12 mod 36 (so 2^n ≡ 26 = SCALAR_137): k ≡ 11 mod 37" in SCRIPT

# baseline over every k: 90, 34, 6; every pair prime; the 26 class is exactly the 7 found
assert {n: len(ks) for n, ks in BASE.items()} == {500: 90, 1000: 34, 2000: 6}
for n, ks in BASE.items():
    assert ks == sorted(ks) and min(ks) >= 3 and max(ks) <= 5_000_000
    for k in ks:
        p = k * 2 ** n - 1
        assert isprime(p) and isprime(2 * p + 1), (k, n)
    assert [k for k in ks if (k * pow(2, n, 37) - 1) % 37 == 26] == FOUND[n]
    assert all((k * pow(2, n, 37) - 1) % 37 not in (0, 18) for k in ks)
classes = {}
for n, ks in BASE.items():
    for k in ks:
        r = (k * pow(2, n, 37) - 1) % 37
        classes[(n, r)] = classes.get((n, r), 0) + 1
assert classes[(500, 26)] == 6 == max(v for (n, r), v in classes.items() if n == 500) == classes[(500, 34)]
assert sum(len(ks) for ks in BASE.values()) == 130 and round(130 / 35, 2) == 3.71

# Theorem 69's record prime: p = 26 mod 37, 388342 digits
K, N = 2618163402417, 1290000
assert K % 37 == 11 and N % 36 == 12 and (K * pow(2, N, 37) - 1) % 37 == 26
assert math.floor(math.log10(K) + N * math.log10(2)) + 1 == 388342
assert "p ≡ SCALAR_137 = 26 mod 37" in (ROOT / "math" / "theorems" / "sofia_germain_prime_gf37.py").read_text(encoding="utf-8")

print("all assertions passed")
