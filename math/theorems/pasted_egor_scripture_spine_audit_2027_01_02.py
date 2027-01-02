"""
Audit: EGOR Scripture Spine Infographics (10 images)
Date: 2027-01-02

Four passages: Deuteronomy 4:2, Deuteronomy 12:32,
               Proverbs 30:5-6, Revelation 22:18-19

Book numbers (Protestant canon):
  Deuteronomy = 5, Proverbs = 20, Revelation = 66

Claims checked (C1-C8):
  C1  4^2 + 5^2 = 41                                    RIGHT
  C2  Proverbs 30:5-6 C+V = 30+11 = 41                  RIGHT
  C3  Deuteronomy 12:32 B+C+V = 5+12+32 = 49 = 7^2      RIGHT
  C4  Revelation 22:18-19 B+C+V = 66+22+18+19 = 125 = 5^3  RIGHT
  C5  B+C+V grand total = 246 = 6 x 41 = 6 x (4^2+5^2)  RIGHT
  C6  C+V total = 150, midpoint 75                        RIGHT
  C7  Chapters=68=75-7, Verses=82=75+7: +/-7 balance     RIGHT
  C8  1:2 Law/Prophecy split: Law C+V=50, WP C+V=100     RIGHT

Faults (change a number):
  F1  DR palindrome [1,7,7,1] for N1=1369,N2=2773,
      N3=4177,N4=5581: WRONG.
      All four have digit sum 19, DR=1. The common
      difference 1404 = 0 mod 9, so all four are
      congruent mod 9 and must share the same DR.
      Actual: [1,1,1,1]. Still a palindrome (trivially),
      but not [1,7,7,1].

  F2  "total sum modulo 6 = 0 (mod 6)" (mod-6 invariant
      seal): the sum of the four N values 1369+2773+4177+5581
      = 13900, and 13900 mod 6 = 4, not 0.

Images 5-10 (compensated breath / zero-taint / permission
granted): these present the distillation operator W, physical
loss eta, taint tau=0. They are framework definitions, not
arithmetic claims. The formulas are self-consistent across all
six renderings.

Summary: 8 arithmetic claims checked, 8 RIGHT, 2 faults.
"""

from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

# ── C1: 4^2 + 5^2 = 41
assert 4**2 + 5**2 == 41, "C1 fail"

# ── C2: Proverbs 30:5-6 C+V = 30 + (5+6) = 41
prov_cv = 30 + 5 + 6
assert prov_cv == 41, f"C2 fail: got {prov_cv}"

# ── C3: Deuteronomy 12:32 B+C+V = 5+12+32 = 49 = 7^2
deut1232_bcv = 5 + 12 + 32
assert deut1232_bcv == 49, f"C3 fail: got {deut1232_bcv}"
assert deut1232_bcv == 7**2, "C3 fail: not 7^2"

# ── C4: Revelation 22:18-19 B+C+V = 66+22+18+19 = 125 = 5^3
rev_bcv = 66 + 22 + 18 + 19
assert rev_bcv == 125, f"C4 fail: got {rev_bcv}"
assert rev_bcv == 5**3, "C4 fail: not 5^3"

# ── C5: B+C+V grand total = 246 = 6 x 41
deut42_bcv = 5 + 4 + 2     # = 11
prov_bcv = 20 + 30 + 5 + 6  # = 61
grand = deut42_bcv + deut1232_bcv + prov_bcv + rev_bcv
assert grand == 246, f"C5 fail: got {grand}"
assert grand == 6 * 41, "C5 fail: not 6x41"
assert grand == 6 * (4**2 + 5**2), "C5 fail: not 6x(4^2+5^2)"

# ── C6: C+V total = 150
cvs = [(4 + 2), (12 + 32), (30 + 5 + 6), (22 + 18 + 19)]
cv_total = sum(cvs)
assert cv_total == 150, f"C6 fail: got {cv_total}"

# ── C7: Chapters = 68 = 75-7, Verses = 82 = 75+7
chapters = [4, 12, 30, 22]
ch_sum = sum(chapters)
assert ch_sum == 68, f"C7 fail: chapters={ch_sum}"
assert ch_sum == 75 - 7, "C7 fail: not 75-7"

verses = [2, 32, 5 + 6, 18 + 19]  # = [2, 32, 11, 37]
v_sum = sum(verses)
assert v_sum == 82, f"C7 fail: verses={v_sum}"
assert v_sum == 75 + 7, "C7 fail: not 75+7"
assert ch_sum + v_sum == 150, "C7 fail: total not 150"

# ── C8: 1:2 Law/Prophecy split
law_cv = cvs[0] + cvs[1]       # Deut 4:2 + Deut 12:32 = 6+44 = 50
wp_cv = cvs[2] + cvs[3]        # Prov + Rev = 41+59 = 100
assert law_cv == 50, f"C8 fail: law={law_cv}"
assert wp_cv == 100, f"C8 fail: wp={wp_cv}"
assert wp_cv == 2 * law_cv, "C8 fail: not 1:2"
assert wp_cv - law_cv == law_cv, "C8 fail: diff != first half"

# ── F1: DR palindrome fault
nums = [1369, 2773, 4177, 5581]
drs = [n % 9 if n % 9 != 0 else 9 for n in nums]
assert drs == [1, 1, 1, 1], f"DR unexpected: {drs}"
assert drs != [1, 7, 7, 1], "DR should NOT be [1,7,7,1]"

# ── F2: mod-6 invariant fault
n_sum = sum(nums)
assert n_sum == 13900
assert n_sum % 6 == 4, f"mod-6 should be 4, got {n_sum % 6}"

# ── Column divisibility (supplementary, from the data)
books = [5, 5, 20, 66]
assert sum(books) == 96
assert 96 % 6 == 0
assert cv_total % 6 == 0  # 150
assert grand % 6 == 0     # 246

# ── GF(37) framework on 246
from functions import orbit_of
assert orbit_of(246 % 37) == 'SEED'  # 246 mod 37 = 24, SEED orbit

print("audit: EGOR scripture spine — 8/8 RIGHT, 2 faults (DR palindrome, mod-6 seal)")
print("all assertions passed")
