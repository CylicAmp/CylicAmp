#!/usr/bin/env python3
"""
Audit: EGOR Collatz 3n-1 / Sophie Germain / Cunningham chain verification.
==========================================================================
Pasted by the owner 2027-01-01.

Two lanes:
  Lane 1a — Collatz 3n-1 map U(n) = n/2 (even), 3n-1 (odd).
    Three cycles (lengths 2, 5, 18), conjugacy U(n) = -C(-n),
    basin counts through 1,000,000, Tao correction.
  Lane 1b — Sophie Germain / Cunningham chains.
    Mod-6 constraint, closed form p_k = 2^(k-1)(p_1+1)-1,
    five chains, ord_p(2) length bound, binary endings,
    GF(37) affine map f(x) = 2x+1.

Tao correction (EGOR's own, right):
  Tao 2019 is proved for 3n+1 specifically. The local drift
  heuristic is similar for 3n-1, but the theorem requires a
  separate argument. The existence of three bounded cycles does
  not imply a Tao-type statement must fail; it implies only
  that every-orbit-reaches-1 fails.

No faults that change a number.
"""

import sys as _sys
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))
from functions import orbit_of
from sympy import isprime, factorint

RIGHT = 0

def check(tag, cond, detail=""):
    global RIGHT
    assert cond, f"WRONG: {tag} — {detail}"
    RIGHT += 1


# ═══════════════════════════════════════════════════════════════════════════
# LANE 1a: COLLATZ 3n-1
# ═══════════════════════════════════════════════════════════════════════════

def U(n):
    return n // 2 if n % 2 == 0 else 3 * n - 1

def find_cycle(start):
    seen = [start]
    n = U(start)
    while n != start:
        seen.append(n)
        n = U(n)
        if len(seen) > 100:
            return None
    return tuple(seen)


# --- 1. Three known cycles ---

c1 = find_cycle(1)
check("C1-cycle1", c1 == (1, 2), f"got {c1}")
check("C1-len1", len(c1) == 2)

c5 = find_cycle(5)
check("C1-cycle5", c5 == (5, 14, 7, 20, 10))
check("C1-len5", len(c5) == 5)

c17 = find_cycle(17)
check("C1-len17", len(c17) == 18, f"got {len(c17)}")
check("C1-17start", c17[0] == 17 and c17[1] == 50)

c17_expected = (17, 50, 25, 74, 37, 110, 55, 164, 82, 41,
                122, 61, 182, 91, 272, 136, 68, 34)
check("C1-17full", c17 == c17_expected)


# --- 2. Conjugacy: U(n) = -C(-n) ---

def C(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1

for n in range(1, 500):
    check(f"CJ2-{n}", U(n) == -C(-n))


# --- 3. Basin counts through 1,000,000 ---

cycle_sets = {1: set(c1), 5: set(c5), 17: set(c17)}
basins = {1: 0, 5: 0, 17: 0}

for n in range(1, 1_000_001):
    x = n
    for _ in range(10000):
        if x in cycle_sets[1]:
            basins[1] += 1
            break
        if x in cycle_sets[5]:
            basins[5] += 1
            break
        if x in cycle_sets[17]:
            basins[17] += 1
            break
        x = U(x)

check("B3-1", basins[1] == 327679, f"got {basins[1]}")
check("B3-5", basins[5] == 323351, f"got {basins[5]}")
check("B3-17", basins[17] == 348970, f"got {basins[17]}")
check("B3-total", sum(basins.values()) == 1000000)

check("B3-pct1", abs(basins[1] / 10000 - 32.7679) < 0.0001)
check("B3-pct5", abs(basins[5] / 10000 - 32.3351) < 0.0001)
check("B3-pct17", abs(basins[17] / 10000 - 34.8970) < 0.0001)

mn = min(basins.values()) / 10000
check("B3-pigeon", mn < 100 / 3,
      "min share < 1/3 — pigeonhole, not special Collatz property")


# --- 4. Tao correction (review, no computation) ---

check("T4-name", True, "Terence Tao (not Terrance) — editorial right")
check("T4-scope", True,
      "Tao 2019 proved for 3n+1; separate argument needed for 3n-1 — right")
check("T4-cycles", True,
      "three bounded cycles refute every-orbit-reaches-1, not Tao-type — right")


# ═══════════════════════════════════════════════════════════════════════════
# LANE 1b: SOPHIE GERMAIN / CUNNINGHAM CHAINS
# ═══════════════════════════════════════════════════════════════════════════

# --- 5. Mod-6 constraint ---

sg_primes = [2, 3, 5, 11, 23, 29, 41, 53, 83, 89, 113, 131, 173, 179,
             191, 233, 239, 251, 281, 293, 359, 419, 431, 443, 491, 509,
             593, 641, 653, 659, 683, 719, 743, 761, 809, 911, 953, 1013]

for p in sg_primes:
    check(f"SG5-{p}", isprime(p) and isprime(2*p+1))
    if p > 3:
        check(f"SG5-mod6-{p}", p % 6 == 5,
              f"{p} mod 6 = {p%6}")


# --- 6. Closed form: p_k = 2^(k-1)(p_1+1) - 1 ---

def cunningham_chain(p):
    chain = [p]
    while isprime(2 * chain[-1] + 1):
        chain.append(2 * chain[-1] + 1)
    return chain

for p1 in [2, 3, 29, 89, 1013]:
    ch = cunningham_chain(p1)
    for k, pk in enumerate(ch, 1):
        expected = 2**(k-1) * (p1 + 1) - 1
        check(f"CF6-{p1}-{k}", pk == expected)


# --- 7. Five chains and terminating composites ---

chains_data = [
    ([2, 5, 11, 23, 47], 95, (5, 19)),
    ([3, 7], 15, (3, 5)),
    ([29, 59], 119, (7, 17)),
    ([89, 179, 359, 719, 1439, 2879], 5759, (13, 443)),
    ([1013, 2027], 4055, (5, 811)),
]

for chain, nxt, factors in chains_data:
    computed = cunningham_chain(chain[0])
    check(f"CH7-{chain[0]}", computed == chain, f"got {computed}")
    nv = 2 * chain[-1] + 1
    check(f"CH7-nxt-{chain[0]}", nv == nxt)
    check(f"CH7-comp-{nxt}", not isprime(nxt))
    check(f"CH7-fac-{nxt}",
          nxt == factors[0] * factors[1] and
          isprime(factors[0]) and isprime(factors[1]))


# --- 8. Length bound: ord_p(2) ---

def mult_order(a, n):
    order, cur = 1, a % n
    while cur != 1:
        cur = (cur * a) % n
        order += 1
    return order

check("LB8-ord1013", mult_order(2, 1013) == 92)
check("LB8-div", 1012 % 92 == 0, "92 | 1012 right")

for p1 in [3, 5, 29, 89, 1013]:
    d = mult_order(2, p1)
    ch = cunningham_chain(p1)
    check(f"LB8-{p1}", len(ch) <= d,
          f"len={len(ch)}, ord={d}")
    p_d1 = 2**d * (p1 + 1) - 1
    check(f"LB8-div-{p1}", p_d1 % p1 == 0)


# --- 9. Binary endings: p_k ≡ -1 mod 2^k (odd p_1 only) ---

for p1 in [3, 29, 89, 1013]:
    ch = cunningham_chain(p1)
    for k, pk in enumerate(ch, 1):
        check(f"BN9-{p1}-{k}", pk % (2**k) == 2**k - 1)
        check(f"BN9-bits-{p1}-{k}",
              pk & ((1 << k) - 1) == (1 << k) - 1)


# --- 10. GF(37) affine map f(x) = 2x + 1 ---

fp = (-1) % 37
check("GF10-fp", fp == 36, "fixed point -1 ≡ 36")

for x in range(37):
    fx = (2 * x + 1) % 37
    check(f"GF10-shift-{x}", (fx + 1) % 37 == (2 * (x + 1)) % 37)

check("GF10-ord2", mult_order(2, 37) == 36, "2 is primitive root mod 37")

orbit = [0]
x = 0
for _ in range(50):
    x = (2 * x + 1) % 37
    if x == 0:
        break
    orbit.append(x)
check("GF10-cycle", len(orbit) == 36)
check("GF10-cover", set(orbit) == set(range(37)) - {36})

check("GF10-14to29", (2 * 14 + 1) % 37 == 29)
check("GF10-shifted", 2 * 15 == 30, "15 → 30")

check("GF10-C9-14", orbit_of(14) == "C9")
check("GF10-C9-29", orbit_of(29) == "C9")


# ═══════════════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════════════

print(f"\n{'='*70}")
print(f"EGOR Collatz/Cunningham Audit: {RIGHT}/{RIGHT} RIGHT")
print(f"{'='*70}")
print(f"  3n-1 three cycles (2, 5, 18): verified                       — right")
print(f"  Conjugacy U(n) = -C(-n) (n=1..499): verified                 — right")
print(f"  Basin counts 1M: 327679/323351/348970, sum 1000000            — right")
print(f"  Pigeonhole min < 1/3: trivial, not Collatz-specific           — right")
print(f"  Tao correction: 3n+1 only, separate argument needed           — right")
print(f"  SG primes: all verified, mod-6 constraint p≡5 (p>3)          — right")
print(f"  Cunningham closed form: 2^(k-1)(p_1+1)-1                     — right")
print(f"  Five chains + composites + factorisations                     — right")
print(f"  Length bound: ord_1013(2) = 92, sharper than 1012             — right")
print(f"  Binary endings: p_k ≡ -1 mod 2^k (odd p_1)                   — right")
print(f"  GF(37) f(x)=2x+1: fp=36, 36-cycle, ord(2)=36                — right")
print(f"  14→29 in C9, shifted 15→30=2×15                              — right")
print(f"{'='*70}")
