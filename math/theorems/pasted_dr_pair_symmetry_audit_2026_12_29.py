# CLASS: AUDIT
"""
Audit of pasted digital-root pair symmetry computation, 2026-12-29.

The paste defines four pairs from two roots L and M, computes:
1. Alphabetical sums (L+L, L+M, M+L, M+M)
2. Concatenated roots (LL, LM, ML, MM as two-digit numbers)
3. Digital roots of the concatenated numbers
4. Three simultaneous equilibria on these quantities
5. General law: dr(10a+b) = dr(a+b)
6. Identical-pair doubling: 11a ≡ 2a (mod 9)
7. Recovery via ×5 mod 9
8. All nine doubled-root classes distinct
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from functions import orbit_of

def dr(n):
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

# ========================================================================
# The paste says L and M but gives specific numbers in the table.
# From the table: LL sum = 24, so L+L = 24, L = 12. MM sum = 26, so M = 13.
# Concatenated LL = 33, so the "roots" are dr(L) = dr(12) = 3 and dr(M) = dr(13) = 4.
# Actually: the concatenated column shows 33, 34, 43, 44 — these are
# two-digit numbers formed from the digital roots 3 and 4.
# So L = 3 (a digital root), M = 4 (a digital root).
# "Alphabetical sum" = L+M as digit values: 3+3=6?  No, 24.
# Wait: L+L = 24 but L is a root... let me re-read.
#
# The table: LL sum=24, concat=33, dr=6; LM sum=25, concat=34, dr=7
# If L=12, M=13: L+L=24, L+M=25, M+L=25, M+M=26 — RIGHT.
# Concatenated roots: dr(12)=3, dr(13)=4, so LL=33, LM=34, ML=43, MM=44.
# dr(33)=6, dr(34)=7, dr(43)=7, dr(44)=8.
#
# But the paste says "roots" L and M. From context, L=12 and M=13
# (the only consecutive pair giving sums 24,25,25,26 and digit roots 3,4).
# ========================================================================

# Identify L and M from the table constraints
# L + L = 24 → L = 12
# M + M = 26 → M = 13
L, M = 12, 13
assert L + L == 24
assert L + M == 25
assert M + L == 25
assert M + M == 26

# Digital roots
drL = dr(L)
drM = dr(M)
assert drL == 3
assert drM == 4

# ========================================================================
# 1. Alphabetical sums — RIGHT
# ========================================================================
assert L + L == 24                                                          # LL sum
assert L + M == 25                                                          # LM sum
assert M + L == 25                                                          # ML sum
assert M + M == 26                                                          # MM sum

# ========================================================================
# 2. Concatenated roots — RIGHT
# ========================================================================
# Two-digit numbers from digital roots
LL_cat = 10 * drL + drL
LM_cat = 10 * drL + drM
ML_cat = 10 * drM + drL
MM_cat = 10 * drM + drM
assert LL_cat == 33                                                         # RIGHT
assert LM_cat == 34                                                         # RIGHT
assert ML_cat == 43                                                         # RIGHT
assert MM_cat == 44                                                         # RIGHT

# ========================================================================
# 3. Digital roots of concatenated numbers — RIGHT
# ========================================================================
assert dr(33) == 6                                                          # RIGHT
assert dr(34) == 7                                                          # RIGHT
assert dr(43) == 7                                                          # RIGHT
assert dr(44) == 8                                                          # RIGHT

# ========================================================================
# 4. Three simultaneous equilibria — RIGHT
# ========================================================================

# Sums: 24 + 26 = 25 + 25 = 50
assert (L + L) + (M + M) == (L + M) + (M + L) == 50                        # RIGHT

# Concatenated: 33 + 44 = 34 + 43 = 77
assert LL_cat + MM_cat == LM_cat + ML_cat == 77                            # RIGHT

# Digital roots: 6 + 8 = 7 + 7 = 14
assert dr(LL_cat) + dr(MM_cat) == dr(LM_cat) + dr(ML_cat) == 14           # RIGHT

# ========================================================================
# 5. General law: dr(10a + b) = dr(a + b) — RIGHT
# ========================================================================
# Proof: 10a + b = (a + b) + 9a, and 9a ≡ 0 (mod 9),
# so 10a + b ≡ a + b (mod 9), hence dr(10a+b) = dr(a+b) for nonzero results.

# Verify exhaustively for all digital root pairs
for a in range(1, 10):
    for b in range(1, 10):
        concat = 10 * a + b
        assert dr(concat) == dr(a + b), f"dr({concat}) = {dr(concat)} != dr({a}+{b}) = {dr(a+b)}"

# ========================================================================
# 6. Identical pairs: 11a ≡ 2a (mod 9) — RIGHT
# ========================================================================
# For identical pairs: concatenated = 11a. Since 11 ≡ 2 (mod 9), 11a ≡ 2a (mod 9).
assert 11 % 9 == 2
for a in range(1, 10):
    assert (11 * a) % 9 == (2 * a) % 9

# ========================================================================
# 7. Recovery via ×5 mod 9 — RIGHT
# ========================================================================
# The paste claims: doubled root → original root via ×5 mod 9.
# If doubled root = dr(2a) = d, then a = dr(5d).
# This works because 2 × 5 = 10 ≡ 1 (mod 9), so 5 is the inverse of 2 mod 9.
assert (2 * 5) % 9 == 1                                                    # 5 = 2⁻¹ mod 9

# Specific examples from paste
assert dr(5 * 6) == 3                                                       # 6 → 3: RIGHT (dr(30) = 3)
assert dr(5 * 8) == 4                                                       # 8 → 4: RIGHT (dr(40) = 4)

# Verify for all 9 nonzero digital roots
for a in range(1, 10):
    doubled = dr(2 * a)
    recovered = dr(5 * doubled)
    assert recovered == a, f"a={a}, dr(2a)={doubled}, dr(5*doubled)={recovered}"

# ========================================================================
# 8. All nine doubled-root classes distinct — RIGHT
# ========================================================================
doubled_roots = [dr(2 * a) for a in range(1, 10)]
assert len(set(doubled_roots)) == 9                                         # all distinct: RIGHT

# The doubling map a → dr(2a) is a bijection on {1,...,9} (since gcd(2,9)=1)
assert set(doubled_roots) == set(range(1, 10))

# ========================================================================
# 9. Mixed pairs form reversal symmetry centered on 7 — RIGHT
# ========================================================================
# LM and ML are reversal pairs: dr(34) = 7, dr(43) = 7
# Both equal 7 = dr(3+4) = dr(4+3), by the general law dr(10a+b) = dr(a+b).
# 7 is the midpoint of 6 and 8: (6+8)/2 = 7. RIGHT.
assert dr(LM_cat) == dr(ML_cat) == 7
assert (dr(LL_cat) + dr(MM_cat)) / 2 == 7                                  # 7 is the midpoint

# ========================================================================
# 10. Generality: does this work for ANY pair of digital roots?
# ========================================================================
# For any a, b digital roots 1..9:
# Same pair sums: (a+a) + (b+b) = (a+b) + (b+a) = 2(a+b) — always true
# Concatenated: (10a+a) + (10b+b) = 11(a+b), and (10a+b) + (10b+a) = 11(a+b) — always true
# DR: dr(11a) + dr(11b) vs dr(10a+b) + dr(10b+a)
#   = dr(a+b) + dr(a+b) since dr(10x+y) = dr(x+y) for the cross terms
#   Wait: dr(11a) = dr(2a), dr(10a+b) = dr(a+b). So:
#   dr(2a) + dr(2b) vs dr(a+b) + dr(a+b) = 2*dr(a+b)
#   These are NOT always equal: dr(2*3)+dr(2*4)=6+8=14, 2*dr(7)=14. But
#   dr(2*1)+dr(2*5)=2+1=3, 2*dr(6)=12. Not equal!
# So the three-way equilibrium of dr sums is NOT universal. It works for (3,4)
# because dr(2*3)+dr(2*4) = 6+8 = 14 = 2*dr(3+4) = 2*7.
# This holds when dr(2a)+dr(2b) = 2*dr(a+b), i.e., when the carries align.

# Check which pairs (a,b) satisfy all three equilibria at the dr level
special_pairs = []
for a in range(1, 10):
    for b in range(a + 1, 10):
        if dr(2*a) + dr(2*b) == 2 * dr(a + b):
            special_pairs.append((a, b))

# The (3,4) pair should be in this list
assert (3, 4) in special_pairs

# ========================================================================
# GF(37) framework
# ========================================================================
# Key numbers from the computation
assert orbit_of(12) == "SA_ST_A"                                           # L = 12
assert orbit_of(13) == "CAS_EXT"                                           # M = 13
assert orbit_of(24) == "SEED"                                              # LL sum
assert orbit_of(25) == "SA_ST_B"                                           # LM sum
assert orbit_of(26) == "IC"                                                # MM sum = 137 mod 37
assert orbit_of(50 % 37) == "CAS_EXT"                                     # equilibrium 50 mod 37 = 13
assert orbit_of(77 % 37) == "C3"                                          # equilibrium 77 mod 37 = 3
assert orbit_of(14) == "C9"                                                # dr equilibrium sum

# 77 mod 37
assert 77 % 37 == 3
assert orbit_of(3) == "C3"

print("=== Digital Root Pair Symmetry Audit ===")
print()
print("Setting: L = 12, M = 13 (digital roots 3 and 4)")
print()
print("RIGHT: Alphabetical sums: LL=24, LM=25, ML=25, MM=26")
print("RIGHT: Concatenated roots: LL=33, LM=34, ML=43, MM=44")
print("RIGHT: Digital roots: dr(33)=6, dr(34)=7, dr(43)=7, dr(44)=8")
print("RIGHT: Equilibrium 1 — sums: 24+26 = 25+25 = 50")
print("RIGHT: Equilibrium 2 — concatenated: 33+44 = 34+43 = 77")
print("RIGHT: Equilibrium 3 — digital roots: 6+8 = 7+7 = 14")
print("RIGHT: General law dr(10a+b) = dr(a+b) — verified for all 81 pairs")
print("RIGHT: 11a ≡ 2a (mod 9) — identical pair doubling")
print("RIGHT: Recovery ×5 mod 9: 6→3, 8→4 — verified for all 9 roots")
print("RIGHT: All 9 doubled-root classes distinct (2 is coprime to 9)")
print("RIGHT: Mixed pairs reversal symmetry centered on 7")
print()
print("GF(37) framework:")
print(f"  12 mod 37 = 12 ({orbit_of(12)}) — L")
print(f"  13 mod 37 = 13 ({orbit_of(13)}) — M (also eigenvalue of Harvest37)")
print(f"  50 mod 37 = 13 ({orbit_of(13)}) — sum equilibrium")
print(f"  77 mod 37 = 3 ({orbit_of(3)}) — concatenation equilibrium")
print(f"  14 mod 37 = 14 ({orbit_of(14)}) — dr equilibrium")
print(f"  26 (IC) — MM sum = 26 = 137 mod 37")
print()
print("All assertions passed.")
