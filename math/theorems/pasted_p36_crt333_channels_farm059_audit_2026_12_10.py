# CLASS: AUDIT
"""
Audit of the owner's upload of 2026-12-10: p36/run.py (kept byte for byte in records/p_files/p36/run.py) and the pasted "FARM 059 -- Independent verification
complete" (records/pasted_farm059_as_given_2026_12_10.md).

PART 1 -- p36/run.py (CRT-333 cells, the Michael filter {1, 10, 64}, the 24 Dirichlet channels at s = 2).
  * Its SHA-256 is line 11 of the owner's list (records/sha256sums_p36_p42_as_given_2026_12_10.txt): p36/run.py, 9996970d...
  * As given it stops at line 21: it reads p34/results.json, which is not in the list and was not uploaded (the 1,998-entry autocorrelation replay).
    With only that comparison removed, every other assertion of the script passes (output kept in records/p_files/p36_results_without_p34_2026_12_10.json).
  RIGHT, re-checked here by other methods:
  * coord(x) = ((b - a) mod 6, b mod 4), a = dlog_2(x mod 9), b = dlog_2(x mod 37) (discrete logs from sympy, not from a power table), is a homomorphism from the
    216 units mod 333 onto Z/6 x Z/4, every one of the 24 cells has 9 units, coord(2x) = coord(x) + (0, 1), coord(-x) = coord(x) + (3, 2);
    12 has order 9 mod 37 and <12> = the units with k = 0; 37 * (x mod 9) + 297 * (x mod 37) = x (mod 333), since 37 = 1 (mod 9), 297 = 0 (mod 9), 297 = 1 (mod 37).
  * the prime counts per cell to 10^6 (numpy sieve here, sympy in the script): 78,498 primes, 78,496 in cells (3 and 37 excluded); 78,734 prime powers, 78,719 in cells.
  * -zeta'(2)/zeta(2) = 0.56996099309453...; the principal channel = that - log 3 / 8 - log 37 / 1368 = 0.42999489713335 (the Euler factors of 3 and 37).
  * all 24 channels -L'(2, chi)/L(2, chi), recomputed with mpmath's dirichlet() (a different code path from the script's Hurwitz sum), agree with the script to 1e-9
    and with the prime-power sum to 10^6 within 1.0004e-6 = the tail sum_{n > 10^6} Lambda(n)/n^2 (finite total 0.5699599927 against 0.5699609931).
  * the script's tail bound (log X + 1)/X = 1.48e-5 is safe: the tail is at most 2 x 1.03883 / X = 2.08e-6 (Rosser-Schoenfeld psi(x) < 1.03883 x).
  * Michael cells: coord(1) = coord(10) = (0, 0), coord(64) = (0, 2); the Michael group <10, 64> = {1, 10, 64, 73, 100, 307} lands on the two cells (0, 0), (0, 2).
    (Prior art: michael_prime_crt.py, pasted_order_of_2_table_built_2026_12_04.py; the handoff of 2 Dec, section 8.2.)
  * the six rows j are cosets of the order-36 subgroup {b = a mod 6}; each row's difference count has 36 at d = 0 and totals 36^2 = 1296 (the values to compare with
    p34 are missing).

PART 2 -- FARM 059. The displacement-energy framework (its code, and the definitions of the gaps, the 37 seam, the rows, Q_1..Q_3 and the energy) is not in the upload or
  the repository (no file has 735,471, 42,066 or these terms; FARM 025-058 are not in the repository). Its verification table (SHA-256 of source and output, 2,197 row checks,
  735,471 / 42,066 configurations) is about files that are not here, so it is not checked.
  RIGHT (from the paste's own constraints): A + B + C = 16 and 2A + B = 12 give B = 12 - 2A, C = A + 4, so C - B = 3A - 8 = 1 (mod 3) for every A = 0..6;
    (3, 6, 7) is the solution with C - B = 1; given Q_1 + Q_2 + Q_3 = C - B, the sum is never 0, and the least energy is 1 whether the energy is sum Q_i^2 or sum |Q_i|,
    reached only by Q = one +1 and two 0s (a -1 would give a sum = 2 mod 3), which forces A = 3; 10 = the splits of 3 into three gaps (C(5, 2));
    840 = 10 x 28 x 3; 840 / 42,066 = 1.9969%; 2,197 = 13^3.
  NOT CHECKED: 28. Six middle gaps adding to B = 6 can be split 462 ways (C(11, 5)); 28 = C(8, 2) is the count for three parts, so it needs the rule that ties the six
    middle gaps, which the paste does not give. Q_1 + Q_2 + Q_3 = C - B itself needs the definition of the Q_i.

FALSIFICATION: any assertion failing.
"""
import hashlib
import json
import math
import pathlib
from collections import Counter

import mpmath as mp
import numpy as np
import sympy

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUN = ROOT / "records" / "p_files" / "p36" / "run.py"
OUT = json.loads((ROOT / "records" / "p_files" / "p36_results_without_p34_2026_12_10.json").read_text())
LIST = (ROOT / "records" / "sha256sums_p36_p42_as_given_2026_12_10.txt").read_text().splitlines()

# ---------------------------------------------------------------- part 1: the file
assert hashlib.sha256(RUN.read_bytes()).hexdigest() == "9996970de15b37d82ab6450af734f3ea6911c34e5afe65936079d12d57bacdcc"
assert LIST[10] == "9996970de15b37d82ab6450af734f3ea6911c34e5afe65936079d12d57bacdcc  p36/run.py"
src = RUN.read_text()
assert "p34/results.json" in src and not any("p34/" in line for line in LIST)

# ---------------------------------------------------------------- the CRT-333 cells
M, X = 333, 10 ** 6
U = [x for x in range(M) if math.gcd(x, M) == 1]
assert len(U) == 216 == sympy.totient(M)


def coord(x):
    a = sympy.discrete_log(9, x % 9, 2)
    b = sympy.discrete_log(37, x % 37, 2)
    return ((b - a) % 6, b % 4)


C = {x: coord(x) for x in U}
add = lambda u, v: ((u[0] + v[0]) % 6, (u[1] + v[1]) % 4)
assert all(C[x * y % M] == add(C[x], C[y]) for x in U for y in U)
assert Counter(C.values()) == Counter({(j, k): 9 for j in range(6) for k in range(4)})
assert all(C[2 * x % M] == add(C[x], (0, 1)) for x in U) and all(C[-x % M] == add(C[x], (3, 2)) for x in U)
assert sympy.n_order(12, 37) == 9 and all(((x % 37) in {pow(12, i, 37) for i in range(9)}) == (C[x][1] == 0) for x in U)
assert (37 % 9, 297 % 9, 37 % 37, 297 % 37) == (1, 0, 0, 1) and all((37 * (x % 9) + 297 * (x % 37)) % M == x for x in U)
# the script's own cell table equals this one
assert all(sorted(OUT["cells"][f"{j},{k}"]) == sorted(x for x in U if C[x] == (j, k)) for j in range(6) for k in range(4))

# ---------------------------------------------------------------- primes and prime powers by cell (numpy sieve)
sieve = np.ones(X + 1, dtype=bool)
sieve[:2] = False
for i in range(2, int(X ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = False
PR = np.nonzero(sieve)[0]
assert len(PR) == 78498 == OUT["total_primes"]
cnt = np.zeros((6, 4), dtype=np.int64)
pw = np.zeros((6, 4), dtype=np.int64)
wt = np.zeros((6, 4))
total = 0.0
npow = 0
for p in map(int, PR):
    if M % p:
        cnt[C[p % M]] += 1
    n = p
    while n <= X:
        w = math.log(p) / n ** 2
        total += w
        npow += 1
        if M % p:
            pw[C[n % M]] += 1
            wt[C[n % M]] += w
        n *= p
assert cnt.tolist() == OUT["prime_counts"] and int(cnt.sum()) == 78496
assert pw.tolist() == OUT["prime_power_counts"] and int(pw.sum()) == 78719 and npow == 78734 == OUT["total_prime_powers"]
assert np.allclose(wt, np.array(OUT["weighted_prime_powers"]), rtol=0, atol=1e-15)

# ---------------------------------------------------------------- the analytic side
with mp.workdps(30):
    ZLD = -mp.diff(mp.zeta, 2) / mp.zeta(2)
    assert abs(ZLD - mp.mpf("0.569960993094532")) < 1e-14
    removed = mp.log(3) / 8 + mp.log(37) / 1368
    assert abs(float(ZLD - removed) - OUT["principal_channel"]) < 1e-13 and abs(float(removed) - OUT["excluded_euler_terms"]) < 1e-15
assert abs((float(ZLD) - total) - 1.0004e-6) < 1e-9 and abs(total - OUT["finite_total"]) < 1e-12
assert 2 * 1.03883 / X < (math.log(X) + 1) / X and abs((math.log(X) + 1) / X - OUT["channel_tail_bound"]) < 1e-18

script_channels = {(c["h"], c["t"]): complex(c["real"], c["imag"]) for c in OUT["analytic_channels"]}
with mp.workdps(20):
    for h in range(6):
        for t in range(4):
            chi = [0] * M
            for x in U:
                chi[x] = mp.exp(2j * mp.pi * (mp.mpf(h * C[x][0]) / 6 + mp.mpf(t * C[x][1]) / 4))
            L = mp.dirichlet(2, chi)
            Lp = mp.diff(lambda s: mp.dirichlet(s, chi), 2)
            value = complex(-Lp / L)
            prime_sum = complex(sum(wt[j, k] * np.exp(2j * np.pi * (h * j / 6 + t * k / 4)) for j in range(6) for k in range(4)))
            assert abs(value - script_channels[h, t]) < 1e-9
            assert abs(value - prime_sum) < 2.1e-6

# ---------------------------------------------------------------- Michael cells and the rows
assert OUT["michael_cells"] == {"1": [0, 0], "10": [0, 0], "64": [0, 2]}
HM = {1}
while True:
    nxt = HM | {h * g % M for h in HM for g in (10, 64)}
    if nxt == HM:
        break
    HM = nxt
assert HM == {1, 10, 64, 73, 100, 307} and {C[x] for x in HM} == {(0, 0), (0, 2)}
for j in range(6):
    row = [x for x in U if C[x][0] == j]
    diff = Counter((y - x) % M for x in row for y in row)
    assert len(row) == 36 and diff[0] == 36 and sum(diff.values()) == 1296
assert sorted(x for x in U if C[x][0] == 0) == sorted(x for x in U if sympy.discrete_log(37, x % 37, 2) % 6 == sympy.discrete_log(9, x % 9, 2))

# ---------------------------------------------------------------- part 2: FARM 059 from its own constraints
sols = [(a, 12 - 2 * a, a + 4) for a in range(0, 7)]
assert all(a + b + c == 16 and 2 * a + b == 12 and b >= 0 for a, b, c in sols)
assert all(c - b == 3 * a - 8 and (c - b) % 3 == 1 for a, b, c in sols)
assert [s for s in sols if s[2] - s[1] == 1] == [(3, 6, 7)]
R = range(-3, 4)
Qs = [q for q in ((x, y, z) for x in R for y in R for z in R) if sum(q) % 3 == 1]
for energy in (lambda q: sum(v * v for v in q), lambda q: sum(abs(v) for v in q)):
    m = min(energy(q) for q in Qs)
    assert m == 1 and sorted(q for q in Qs if energy(q) == 1) == [(0, 0, 1), (0, 1, 0), (1, 0, 0)]
splits = lambda total, parts: sum(1 for v in __import__("itertools").product(range(total + 1), repeat=parts) if sum(v) == total)
assert splits(3, 3) == 10 == math.comb(5, 2)
assert splits(6, 6) == 462 == math.comb(11, 5) and splits(6, 3) == 28 == math.comb(8, 2)      # 28 is three parts, not six free gaps
assert 10 * 28 * 3 == 840 and round(840 / 42066 * 100, 4) == 1.9969 and 13 ** 3 == 2197
print("p36/run.py: hash matches line 11; cells, prime counts, 24 channels and the principal identity re-checked by other methods; p34/results.json missing")
print("FARM 059: C - B = 3A - 8 = 1 mod 3, minimum energy 1 at (3, 6, 7), 840 = 10 x 28 x 3; the 28 and the framework itself are not checkable without its definitions")
print("all assertions passed")
