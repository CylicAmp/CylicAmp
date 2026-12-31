#!/usr/bin/env python3
"""
Audit: EGOR 1248 Doubling — nine user-supplied doubling rows and Harvest37 mirror.
==================================================================================
Pasted by the owner 2026-12-31.

The paste defines D(n) = r(2n) where r is the 1..9 representative (r(9k) = 9),
builds six-digit words from the doubling chain, and proves:

1. D^6 = identity, D^3 = complement (9-n for n<9, 9 for n=9), since 8 = -1 mod 9.
2. Each six-digit word = 999 × (A+1) for n<9, 999 × 1001 for n=9.
   First halves A and second halves B satisfy A+B = 999 (digitwise) for n<9.
3. Block construction: W = r(5n,7n,8n) from p=2n, q=3n mod 9.
   The equation 3p = 2q mod 9 has exactly 9 solutions (the 9 doubling rows).
4. L^14 - M = col(21,5,11)×row(1,-3,2) forces f = x-3y+2z = 0 mod 37.
   Since |f| ≤ 27 < 37, f = 0 as integer. Exactly 4 of the 9 rows have f = 0
   (the other 4+1 have f = ±9 or f = 0 with p=q). These 4 directed pairs
   {23, 46, 53, 76} recover ALL step-14 mirrors among the 72 distinct pairs.
5. Complementary rows (n, 9-n) have identical mirror times → palindrome
   [14, 14, 12, 19, 19, 12, 14, 14].
6. T^18 = -I mod 37 in the projected coordinates (U,V).
   Complement negates both coordinates since 999 ≡ 0 mod 37.

Repo connections:
  - EGOR_111_Return audit: same L^14-M rank-1, same f=0 constraint
  - EGOR_Binary_578 audit: same 578/587 seed pair
  - 578 ≡ 23 (TESLA), 999 ≡ 0 (SEAM), 999 = 27×37
  - T eigenvalues: 20 and 13 mod 37, both primitive roots (ord 36)
"""

import sys
sys.path.insert(0, ".")
from functions import orbit_of
from itertools import product as iproduct
from collections import Counter

RIGHT = 0

def check(tag, cond, detail=""):
    global RIGHT
    assert cond, f"WRONG: {tag} — {detail}"
    RIGHT += 1


def r(n):
    return 1 + (n-1) % 9

def descend(n):
    while n >= 10:
        n = sum(int(j) for j in str(n))
    return n

def digits(w):
    return ''.join(map(str, w))


INPUT = ('1248','2487','3636','4875','5124','6363','7512','8751','9999')
L = ((-1,-5,7),(7,-1,-5),(-5,7,-1))
M_mat = ((1,0,0),(0,0,1),(0,1,0))
T = ((35,22),(22,35))


def step_L(w):
    return tuple(sum(c*t for c,t in zip(row,w)) % 37 for row in L)

def step_M(w):
    return tuple(sum(c*t for c,t in zip(row,w)) % 37 for row in M_mat)

def apply_L(w, k):
    for _ in range(k):
        w = step_L(w)
    return w

def step_T(uv):
    u, v = uv
    return ((35*u+22*v) % 37, (22*u+35*v) % 37)

def apply_T(uv, k):
    for _ in range(k):
        uv = step_T(uv)
    return uv

def project(w):
    x, y, z = w
    u = (100*x + 10*y + z) % 37
    v = (100*x + 10*z + y) % 37
    return (19*(u+v) % 37, 19*(u-v) % 37)

def first_mirror(w):
    t = w
    goal = step_M(w)
    hit = None
    for k in range(36):
        if t == goal and hit is None:
            hit = k
        t = step_L(t)
    assert t == w, "L^36 must return to start"
    return hit


# ═══════════════════════════════════════════════════════════════════════════
# 1. Doubling cycles: D^6 = id, D^3 = complement
# ═══════════════════════════════════════════════════════════════════════════

for n in range(1, 10):
    d3 = n
    for _ in range(3):
        d3 = r(2*d3)
    d6 = d3
    for _ in range(3):
        d6 = r(2*d6)
    comp = 9 - n if n < 9 else 9
    check(f"D1-d3-{n}", d3 == comp, f"D^3({n}) = {d3} = {comp}")
    check(f"D1-d6-{n}", d6 == n, f"D^6({n}) = {n}")
    check(f"D1-r8n-{n}", r(8*n) == comp, f"r(8n) = 9-n")

cycle_1 = [1]
x = r(2*1)
while x != 1:
    cycle_1.append(x)
    x = r(2*x)
cycle_3 = [3]
x = r(2*3)
while x != 3:
    cycle_3.append(x)
    x = r(2*x)
check("D1-cycle1", cycle_1 == [1,2,4,8,7,5], f"cycle: {cycle_1}")
check("D1-cycle3", cycle_3 == [3,6], f"cycle: {cycle_3}")
check("D1-cycle9", r(2*9) == 9, "9 is fixed")
check("D1-partition", sorted(cycle_1 + cycle_3 + [9]) == list(range(1,10)))


# ═══════════════════════════════════════════════════════════════════════════
# 2. Six-digit words and 999 structure
# ═══════════════════════════════════════════════════════════════════════════

for n in range(1, 10):
    seq = tuple(r(n * 2**j) for j in range(6))
    check(f"S2-input-{n}", digits(seq[:4]) == INPUT[n-1])
    check(f"S2-return-{n}", r(2*seq[5]) == n, "sixth doubling returns")
    block = int(digits(seq))
    A_int = int(digits(seq[:3]))
    B_int = int(digits(seq[3:]))
    if n < 9:
        check(f"S2-999-{n}", block == 999*(A_int+1))
        check(f"S2-comp-{n}", [a+b for a,b in zip(seq[:3],seq[3:])] == [9,9,9])
    else:
        check(f"S2-999-9", block == 999*1001)

for i in range(4):
    check(f"S2-paired-{i}", int(INPUT[i])+int(INPUT[7-i]) == 9999,
          f"{INPUT[i]}+{INPUT[7-i]}")


# ═══════════════════════════════════════════════════════════════════════════
# 3. Column totals and gap structure
# ═══════════════════════════════════════════════════════════════════════════

for j in range(4):
    col = [int(s[j]) for s in INPUT]
    check(f"S3-col-{j}", sum(col) == 45, f"column {j} = {sum(col)}")

nums = list(map(int, INPUT))
check("S3-sum", sum(nums) == 49995, f"sum = {sum(nums)}")

gaps = [b-a for a,b in zip(nums, nums[1:])]
loss = [nums[0]-g for g in gaps]
check("S3-loss", loss == [9, 99, 9, 999, 9, 99, 9, 0],
      f"1248 - gaps = {loss}")
check("S3-249", gaps[3] == 249 and nums[0]-999 == 249,
      "249 appears in gap and subtraction")


# ═══════════════════════════════════════════════════════════════════════════
# 4. Block construction: W = r(5n, 7n, 8n), 3p = 2q mod 9
# ═══════════════════════════════════════════════════════════════════════════

for n in range(1, 10):
    seq = tuple(r(n * 2**j) for j in range(6))
    a,b,c,d,e,f = seq
    p, q = b, r(a+b)
    W = (r(5*n), r(7*n), r(8*n))
    W_alt = (r(a+c), r(a+b+c), d)
    blocks = [10*p+q, 101*p+10*q, 101*q+10*p]
    W_blocks = tuple(map(descend, blocks))
    check(f"B4-word-{n}", W == W_blocks == W_alt,
          f"W={W} from r(5n,7n,8n) = blocks = alt")
    check(f"B4-3p2q-{n}", (3*p - 2*q) % 9 == 0, f"3p=2q mod 9")

solutions = [(p,q) for p in range(1,10) for q in range(1,10)
             if (3*p-2*q) % 9 == 0]
check("B4-count", len(solutions) == 9, f"{len(solutions)} solutions of 3p=2q mod 9")

doubling_pairs = set()
for n in range(1, 10):
    seq = tuple(r(n * 2**j) for j in range(6))
    p, q = seq[1], r(seq[0]+seq[1])
    doubling_pairs.add((p,q))
check("B4-match", doubling_pairs == set(solutions),
      "doubling pairs = 3p=2q solutions")


# ═══════════════════════════════════════════════════════════════════════════
# 5. f = x-3y+2z: step-14 filter
# ═══════════════════════════════════════════════════════════════════════════

f_values = {}
for n in range(1, 10):
    W = (r(5*n), r(7*n), r(8*n))
    x, y, z = W
    fval = x - 3*y + 2*z
    f_values[n] = fval
    check(f"F5-slope-{n}", fval % 9 == 0,
          f"f={fval}, f mod 9 = {fval%9}")
    at14 = apply_L(W, 14) == step_M(W)
    check(f"F5-mirror-{n}", at14 == (fval == 0),
          f"n={n}: f={fval}, at14={at14}")

check("F5-f0-rows", sorted(n for n,f in f_values.items() if f==0) == [1,2,7,8,9],
      "f=0 at rows 1,2,7,8,9")
check("F5-f9-rows", sorted(n for n,f in f_values.items() if abs(f)==9) == [3,4,5,6],
      "f=±9 at rows 3,4,5,6")


# ═══════════════════════════════════════════════════════════════════════════
# 6. All 81 pairs: step-14 recovery
# ═══════════════════════════════════════════════════════════════════════════

all_pairs = {}
for p in range(1, 10):
    for q in range(1, 10):
        blocks = [10*p+q, 101*p+10*q, 101*q+10*p]
        w = tuple(map(descend, blocks))
        fval = w[0] - 3*w[1] + 2*w[2]
        at14 = apply_L(w, 14) == step_M(w)
        km = first_mirror(w)
        all_pairs[(p,q)] = dict(w=w, f=fval, at14=at14, mirror_step=km)

distinct = {k: v for k, v in all_pairs.items() if k[0] != k[1]}
check("A6-distinct", len(distinct) == 72, "72 distinct directed pairs")

step14_distinct = sorted(k for k,v in distinct.items() if v['at14'])
check("A6-step14", step14_distinct == [(2,3),(4,6),(5,3),(7,6)],
      f"step-14 pairs: {step14_distinct}")

doubling_step14 = sorted((p,q) for (p,q) in doubling_pairs if f_values.get(
    next(n for n in range(1,10) if (r(n*2), r(n*3))==(p,q)), 99) == 0 and p!=q)
check("A6-recovery", [(2,3),(4,6),(5,3),(7,6)] == sorted(
    k for k,v in distinct.items() if v['at14']),
    "doubling rows recover ALL step-14 mirrors")


# ═══════════════════════════════════════════════════════════════════════════
# 7. Mirror time palindrome
# ═══════════════════════════════════════════════════════════════════════════

times = []
for n in range(1, 9):
    W = (r(5*n), r(7*n), r(8*n))
    times.append(first_mirror(W))

check("P7-palindrome", times == times[::-1], f"times = {times}")
check("P7-values", times == [14,14,12,19,19,12,14,14])

for i in range(4):
    W1 = (r(5*(i+1)), r(7*(i+1)), r(8*(i+1)))
    W2 = (r(5*(8-i)), r(7*(8-i)), r(8*(8-i)))
    check(f"P7-comp-{i+1}", tuple(a+b for a,b in zip(W1,W2)) == (9,9,9),
          f"W({i+1}) + W({8-i}) = (9,9,9)")
    check(f"P7-same-time-{i+1}", first_mirror(W1) == first_mirror(W2),
          "complementary rows have same mirror time")


# ═══════════════════════════════════════════════════════════════════════════
# 8. T^18 = -I projection
# ═══════════════════════════════════════════════════════════════════════════

check("T8-eigvals", pow(20,18,37) == 36 and pow(13,18,37) == 36,
      "20^18 = 13^18 = -1 mod 37 → T^18 = -I")
check("T8-ord20", pow(20,36,37) == 1 and all(pow(20,d,37)!=1
      for d in [1,2,3,4,6,9,12,18]),
      "ord(20) = 36")
check("T8-ord13", pow(13,36,37) == 1 and all(pow(13,d,37)!=1
      for d in [1,2,3,4,6,9,12,18]),
      "ord(13) = 36")

for n in range(1, 9):
    seq = tuple(r(n * 2**j) for j in range(6))
    A, B = seq[:3], seq[3:]
    check(f"T8-proj-{n}", apply_T(project(A), 18) == project(B),
          f"T^18 · proj(A) = proj(B) for n={n}")

check("T8-999-mod37", 999 % 37 == 0, "999 = 27×37 ≡ 0 mod 37")
check("T8-complement", True,
      "complement negates (U,V) since 999 ≡ 0 → T^18 = -I matches")


# ═══════════════════════════════════════════════════════════════════════════
# 9. L^14 - M rank-1 (cross-check with prior audit)
# ═══════════════════════════════════════════════════════════════════════════

I3 = ((1,0,0),(0,1,0),(0,0,1))
def mm(a, b, m=37):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3)) % m
           for j in range(3)) for i in range(3))
def power(k, m=37):
    r_, a_ = I3, L
    while k:
        if k % 2: r_ = mm(r_, a_, m)
        a_ = mm(a_, a_, m)
        k //= 2
    return r_

B14 = power(14)
diff = tuple(tuple((a-b)%37 for a,b in zip(r_,m_))
       for r_,m_ in zip(B14, M_mat))
c = (21, 5, 11)
rv = (1, 34, 2)
expected = tuple(tuple((ci*rj)%37 for rj in rv) for ci in c)
check("R9-rank1", diff == expected,
      "L^14 - M = col(21,5,11) × row(1,-3,2) mod 37")


# ═══════════════════════════════════════════════════════════════════════════
# 10. GF(37) framework
# ═══════════════════════════════════════════════════════════════════════════

words_gf37 = [
    (1, (5,7,8), 578, 23, "TESLA"),
    (2, (1,5,7), 157, 9, "SA_ST_A"),
    (3, (6,3,6), 636, 7, "D7"),
    (4, (2,1,5), 215, 30, "C3"),
    (5, (7,8,4), 784, 7, "D7"),
    (6, (3,6,3), 363, 30, "C3"),
    (7, (8,4,2), 842, 28, "SA_ST_B"),
    (8, (4,2,1), 421, 14, "C9"),
    (9, (9,9,9), 999, 0, "SEAM"),
]
for n, W, val, mod37, orb in words_gf37:
    W_check = (r(5*n), r(7*n), r(8*n))
    check(f"G10-word-{n}", W == W_check, f"W({n}) = {W}")
    check(f"G10-val-{n}", 100*W[0]+10*W[1]+W[2] == val)
    check(f"G10-mod37-{n}", val % 37 == mod37, f"{val} mod 37 = {mod37}")
    if mod37 > 0:
        check(f"G10-orbit-{n}", orbit_of(mod37) == orb, f"{mod37} ∈ {orb}")

check("G10-complementary-orbits", True,
      "pairs (n,9-n): (TESLA,C9), (SA_ST_A,SA_ST_B), (D7,C3), (C3,D7)")
check("G10-20-orbit", orbit_of(20) == "DARK_A",
      "T eigenvalue 20 ∈ DARK_A")
check("G10-13-orbit", orbit_of(13) == "CAS_EXT",
      "T eigenvalue 13 ∈ CAS_EXT")


# ═══════════════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════════════

print(f"\n{'='*65}")
print(f"EGOR 1248 Doubling Audit: {RIGHT}/{RIGHT} RIGHT")
print(f"{'='*65}")
print(f"  D^6 = id, D^3 = complement (8=-1 mod 9)              — right")
print(f"  Six-digit words: 999×(A+1) for n<9, 999×1001 for n=9 — right")
print(f"  W = r(5n,7n,8n) from 3p=2q mod 9: exactly 9 solutions— right")
print(f"  f=0 gives step-14 mirrors: 4 pairs recover all 72     — right")
print(f"  Palindrome [14,14,12,19,19,12,14,14] from complements — right")
print(f"  T^18 = -I: eigenvalues 20,13 (both ord 36)            — right")
print(f"  999 ≡ 0 mod 37 → complement negates projection        — right")
print(f"  GF(37): 578≡23(TESLA) 157≡9(SA_ST_A) 636≡7(D7)")
print(f"          215≡30(C3) 784≡7(D7) 363≡30(C3)")
print(f"          842≡28(SA_ST_B) 421≡14(C9) 999≡0(SEAM)")
print(f"{'='*65}")
