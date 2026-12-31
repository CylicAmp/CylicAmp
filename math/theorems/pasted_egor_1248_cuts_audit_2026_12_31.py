#!/usr/bin/env python3
"""
Audit: EGOR 1248 Cuts — block sums, prefix sums, palindromic partitions.
=========================================================================
Pasted by the owner 2026-12-31 (code + JSON output).

The paste works with the same nine doubling rows as EGOR_1248_Doubling,
now viewed as a 36-digit string with running prefix sums P(k).

Key results:
1. B(abcd) = (10a+b)+(10c+d) = (a+b+c+d) + 9(a+c). The first 8 raw
   block sums match the listed readings. Row 9: raw 198, listed 99.
2. P(32) = 144 = 12^2. P(36) = 180 = 4×45. Column sums all 45.
3. Complement pairs add digit-by-digit to (9,9,9,9), so B_i + B_{9-i} = 198.
   Four pairs give P(32) = 4×(S_i + S_{9-i})/2... no, 4 pairs of 36 = 144.
4. Block map left→right cycles: {12,48,75}, {24,87,51}, plus fixed {36,63,99}.
   Right block of row i = left block of row r(4i), from 4^3 = 1 mod 9.
5. Palindromic partition at cuts [0,8,12,14,16,20,24,32]:
   weights [36,18,12,12,12,18,36]. Reflected running totals all sum to 144.
6. Twelve triangular prefix values: T(1,2,5,6,8,9,11,12,14,15,17,18).
   Six consecutive pairs give T(n-1)+T(n) = n^2 at n = 2,6,9,12,15,18.
7. Ten distinct prefix pairs sum to 144. The "45 offset": P(10)=45,
   P(10)+P(k) gives four listed readings {60, 99, 111, 123}.

Repo connections:
  - EGOR_1248_Doubling audit: same rows, complement structure, D^6=id
  - 144 mod 37 = 33 (D7), 180 mod 37 = 32 (SEED), 891 mod 37 = 3 (C3)
  - 198 mod 37 = 13 (CAS_EXT), 99 mod 37 = 25 (SA_ST_B)
  - 45 mod 37 = 8 (TESLA), 36 mod 37 = 36 (NEG_H)
  - Triangular n-values: {2,6,9,12,15,18} — after n=2, step by 3
"""

import sys
sys.path.insert(0, ".")
from functions import orbit_of
from itertools import accumulate, combinations
from math import isqrt

RIGHT = 0

def check(tag, cond, detail=""):
    global RIGHT
    assert cond, f"WRONG: {tag} — {detail}"
    RIGHT += 1


ROWS = ('1248','2487','3636','4875','5124','6363','7512','8751','9999')
LISTED = (60,111,72,123,75,126,87,138,99)
HINTS = {8:36, 12:54, 14:66, 16:78}

def r(n):
    return 1+(n-1)%9


# ═══════════════════════════════════════════════════════════════════════════
# 1. Prefix sums and input checkpoints
# ═══════════════════════════════════════════════════════════════════════════

digits = [int(c) for s in ROWS for c in s]
check("P1-len", len(digits) == 36, "36 digits")
P = list(accumulate(digits, initial=0))
check("P1-P0", P[0] == 0)
check("P1-P32", P[32] == 144, "P(32) = 144 = 12^2")
check("P1-P36", P[36] == 180, "P(36) = 180 = 4×45")
check("P1-144-sq", 144 == 12**2)

for k, total in HINTS.items():
    check(f"P1-hint-{k}", P[k] == total, f"P({k}) = {total}")


# ═══════════════════════════════════════════════════════════════════════════
# 2. Block sum identity: B = S + 9(a+c)
# ═══════════════════════════════════════════════════════════════════════════

raw_sums = []
for i, word in enumerate(ROWS, 1):
    a,b,c,d = map(int, word)
    check(f"B2-row-{i}", [a,b,c,d] == [r(i*2**k) for k in range(4)],
          f"row {i} matches doubling")
    left, right = int(word[:2]), int(word[2:])
    B = left + right
    S = a + b + c + d
    check(f"B2-identity-{i}", B == S + 9*(a+c),
          f"B({word}) = {S} + 9×{a+c} = {B}")
    check(f"B2-rowsum-{i}", S == P[4*i] - P[4*i-4])
    raw_sums.append(B)

check("B2-first8", raw_sums[:8] == list(LISTED[:8]),
      "first 8 raw = first 8 listed")
check("B2-row9-raw", raw_sums[8] == 198, "raw B(9999) = 198")
check("B2-row9-listed", LISTED[8] == 99, "listed = 99")
check("B2-extra-cut", 198//100 + 198%100 == 99, "1|98 → 99")


# ═══════════════════════════════════════════════════════════════════════════
# 3. Totals
# ═══════════════════════════════════════════════════════════════════════════

check("T3-raw", sum(raw_sums) == 990)
check("T3-listed", sum(LISTED) == 891)
check("T3-891", 891 == 9*99, "listed total = 9×99")
check("T3-990", 990 == 9*110, "raw total = 9×110")
check("T3-first8", sum(raw_sums[:8]) == 792, "first 8 raw = 792 = 8×99")


# ═══════════════════════════════════════════════════════════════════════════
# 4. Column permutations
# ═══════════════════════════════════════════════════════════════════════════

for j in range(4):
    col = sorted(int(s[j]) for s in ROWS)
    check(f"C4-col-{j}", col == list(range(1,10)), "column is permutation of 1..9")
    check(f"C4-sum-{j}", sum(int(s[j]) for s in ROWS) == 45)


# ═══════════════════════════════════════════════════════════════════════════
# 5. Complement structure
# ═══════════════════════════════════════════════════════════════════════════

for j in range(4):
    w1, w2 = ROWS[j], ROWS[7-j]
    pairs = [int(a)+int(b) for a,b in zip(w1, w2)]
    check(f"C5-digits-{j}", pairs == [9,9,9,9])
    B1 = int(w1[:2])+int(w1[2:])
    B2 = int(w2[:2])+int(w2[2:])
    check(f"C5-block-{j}", B1+B2 == 198)
    S1 = sum(int(c) for c in w1)
    S2 = sum(int(c) for c in w2)
    check(f"C5-dsum-{j}", S1+S2 == 36)


# ═══════════════════════════════════════════════════════════════════════════
# 6. Block cycles and 4^3 = 1 mod 9
# ═══════════════════════════════════════════════════════════════════════════

check("BC6-4cubed", pow(4, 3, 9) == 1, "4^3 ≡ 1 mod 9")

blocks = {}
for word in ROWS:
    blocks[int(word[:2])] = int(word[2:])

for i in range(1, 10):
    next_row = r(4*i)
    check(f"BC6-next-{i}", ROWS[i-1][2:] == ROWS[next_row-1][:2],
          f"right of row {i} = left of row {next_row}")

seen = set()
cycles = []
for start in sorted(blocks):
    if start in seen:
        continue
    cycle = []
    x = start
    while x not in seen:
        cycle.append(x)
        seen.add(x)
        x = blocks[x]
    cycles.append(cycle)

check("BC6-cycles", cycles == [[12,48,75],[24,87,51],[36],[63],[99]])
check("BC6-3cycles", sum(1 for c in cycles if len(c)==3) == 2)
check("BC6-fixed", sum(1 for c in cycles if len(c)==1) == 3)


# ═══════════════════════════════════════════════════════════════════════════
# 7. Palindromic partitions
# ═══════════════════════════════════════════════════════════════════════════

all_digits = ''.join(ROWS)

for label, cuts, expected_weights in [
    ("main", [0,8,12,14,16,20,24,32], [36,18,12,12,12,18,36]),
    ("refined", [0,8,10,12,14,16,20,22,24,32], [36,9,9,12,12,12,9,9,36]),
]:
    runs = [all_digits[i:j] for i,j in zip(cuts, cuts[1:])]
    weights = [sum(int(c) for c in run) for run in runs]
    check(f"PP7-weights-{label}", weights == expected_weights)
    check(f"PP7-palindrome-{label}", weights == weights[::-1])
    running = [P[i] for i in cuts]
    reflected = [a+b for a,b in zip(running, running[::-1])]
    check(f"PP7-reflected-{label}", all(x==144 for x in reflected),
          f"reflected sums all = 144")
    check(f"PP7-running-{label}",
          list(accumulate(weights, initial=0)) == running)

check("PP7-midpoint", raw_sums[2] == P[32]//2 == (P[14]+P[16])//2 == 72,
      "three readings of 72")


# ═══════════════════════════════════════════════════════════════════════════
# 8. Triangular numbers in prefix sums
# ═══════════════════════════════════════════════════════════════════════════

def tri(n):
    return n*(n+1)//2

hits = {}
for k in range(1, 37):
    q = isqrt(1 + 8*P[k])
    if q*q == 1 + 8*P[k]:
        n = (q-1)//2
        hits[n] = k

check("TN8-count", len(hits) == 12, f"{len(hits)} triangular prefix values")
check("TN8-indices", sorted(hits.keys()) == [1,2,5,6,8,9,11,12,14,15,17,18])

for n, k in hits.items():
    check(f"TN8-{n}", P[k] == tri(n), f"P({k}) = T({n}) = {tri(n)}")

consec = []
for n in sorted(hits):
    if n-1 in hits:
        i, j = hits[n-1], hits[n]
        check(f"TN8-sq-{n}", P[i]+P[j] == n*n,
              f"T({n-1})+T({n}) = {P[i]}+{P[j]} = {n**2}")
        consec.append(n)

check("TN8-consec", consec == [2,6,9,12,15,18],
      "consecutive hits at n = 2,6,9,12,15,18")
check("TN8-step3", all(consec[i+1]-consec[i]==3 for i in range(1,5)),
      "step of 3 after n=2")


# ═══════════════════════════════════════════════════════════════════════════
# 9. Prefix pairs summing to 144
# ═══════════════════════════════════════════════════════════════════════════

pairs = [(i,j) for i,j in combinations(range(1,37), 2)
         if P[i]+P[j] == 144]
check("PR9-count", len(pairs) == 10, "10 distinct positive prefix pairs")

for i,j in [(8,24),(10,22),(12,20),(14,16)]:
    check(f"PR9-{i}-{j}", P[i]+P[j] == 144)

check("PR9-45-offset-60", P[10]+P[4] == 60)
check("PR9-45-offset-99", P[10]+P[12] == 99)
check("PR9-45-offset-111", P[10]+P[14] == 111)
check("PR9-45-offset-123", P[10]+P[16] == 123)


# ═══════════════════════════════════════════════════════════════════════════
# 10. Gap structure
# ═══════════════════════════════════════════════════════════════════════════

nums = list(map(int, ROWS))
gaps = [b-a for a,b in zip(nums, nums[1:])]
loss = [nums[0]-g for g in gaps]
check("G10-loss", loss == [9,99,9,999,9,99,9,0])
check("G10-249", gaps[3]==249 and nums[0]-999==249,
      "249 appears in gap and subtraction")


# ═══════════════════════════════════════════════════════════════════════════
# 11. GF(37) framework
# ═══════════════════════════════════════════════════════════════════════════

gf37_checks = [
    (144, 33, "D7"), (180, 32, "SEED"), (891, 3, "C3"),
    (990, 28, "SA_ST_B"), (198, 13, "CAS_EXT"), (99, 25, "SA_ST_B"),
    (72, 35, "NQR17"), (45, 8, "TESLA"), (36, 36, "NEG_H"),
]
for val, mod37, orb in gf37_checks:
    check(f"G11-{val}", val%37 == mod37)
    if mod37 > 0:
        check(f"G11-orb-{val}", orbit_of(mod37) == orb,
              f"{val} mod 37 = {mod37} ∈ {orb}")

check("G11-999-seam", 999%37 == 0, "999 = 27×37 ≡ 0 (SEAM)")


# ═══════════════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════════════

print(f"\n{'='*65}")
print(f"EGOR 1248 Cuts Audit: {RIGHT}/{RIGHT} RIGHT")
print(f"{'='*65}")
print(f"  B(abcd) = S + 9(a+c), first 8 raw = listed          — right")
print(f"  P(32)=144=12^2, P(36)=180, columns all 45            — right")
print(f"  Complements: B_i + B_{{9-i}} = 198, digits add to 9    — right")
print(f"  Block cycles: {{12,48,75}}, {{24,87,51}}, fixed {{36,63,99}}")
print(f"    4^3 = 1 mod 9 → right = left of row r(4i)          — right")
print(f"  Palindromic weights [36,18,12,12,12,18,36]            — right")
print(f"    Reflected running totals all = 144                   — right")
print(f"  12 triangular prefixes, 6 consecutive pairs give n^2  — right")
print(f"    T(n-1)+T(n) = n^2 at n = 2,6,9,12,15,18")
print(f"  10 prefix pairs sum to 144; 45 offset gives 4 listed  — right")
print(f"  GF(37): 144≡33(D7) 180≡32(SEED) 891≡3(C3) 198≡13(CAS_EXT)")
print(f"{'='*65}")
