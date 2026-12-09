# CLASS: AUDIT
"""
Audit of the pasted "HARVEST 046 -- The 1-2-31 alternating field" (owner's message, 2026-12-09; kept as given in records/pasted_harvest046_alternating_field_as_given_2026_12_09.md).
The nine entries are 19, 28, 37, 46, 55, 64, 73, 82, 91 (OEIS A052224: the numbers whose digits sum to 10, first nine terms) with the owner's labels 1, 2, 31, 2, 31, 2, 31, 2, 31.
Prior art in the repository: math/lemmas/aba_palindrome_walk.py (aba + bab = 111(a + b), aba - bab = 91(a - b), and the wrap pair 191 + 919 = 1110 = 111 x 10) and the digit-chain skill.
What the paste adds: the whole digit-sum-10 field, the mirror table and the labels.

RIGHT, every line (nothing in the paste is arithmetically wrong):
  * each entry has digit sum 10 and digital root 1 (10a + b = 9a + 10); consecutive entries differ by 9, so the odd channel 19, 37, 55, 73, 91 and the even channel 28, 46, 64, 82 each step by 18.
  * mirror table: ab + ba = 11(a + b) = 110 for every entry; ba - ab = 9(b - a) = 72, 54, 36, 18, 0 (a step of 18 each); the centre 55 is its own mirror.
  * palindromes: aba + bab = 111(a + b) = 1110 = 30 x 37 = 2 x 3 x 5 x 37 for every entry (the nine rows of the paste are exactly aba, bab); aba - bab = 91(a - b): 728, 546, 364, 182, 0 for the first five.
  * 19 + 28 + ... + 91 = 495 = 9 x 55, the mean of the nine is the centre 55 (an arithmetic progression is symmetric about its middle term).
  * the label string is 1 | 2 | 31 | 2 | 31 | 2 | 31 | 2 | 31; 31 is not a digital root (those are 1 to 9).
ALL OF THESE ARE FORCED by "digit sum 10" (the closed forms above hold for every digit pair a, b; 1110 = 111 x 10 and 110 = 11 x 10 follow from a + b = 10), not findings about the nine entries.
FACTS THE PASTE DOES NOT STATE, computed:
  * 495 is also the 3-digit Kaprekar constant (the only fixed point of the 3-digit map other than 0). Here it is 9 x 55, the sum of an arithmetic progression with 9 terms and centre 55; no deeper link is established.
  * the labels: they are the owner's; the rule that gives them is not in the paste or the repository, and none of the framework's per-number classes (residue mod 37, orbit, Z/12 class) reproduces them.
    As a string: 1 followed by four copies of 2 | 31. Reversing the field (n -> its mirror, position i -> 8 - i) the labels agree at every position except the end pair: 19 -> 1 against 91 -> 31 is the ONLY mirror
    pair with unequal labels (28/82: 2, 2; 37/73: 31, 31; 46/64: 2, 2; 55 with itself). Within positions 1 to 8 the labels alternate by position parity (even entries 2, odd entries 31). An alternation of two labels cannot close
    around a cycle of 9 entries (odd length), so a cyclic reading needs one defect; the owner's labelling puts it at the first entry, relabelled 1.
  * 191 and 919 are both prime (the only seed whose two palindromes are both prime: 373 is prime but 737 = 11 x 67); 555 = 3 x 5 x 37 (111 x 5).
  * in the framework (records/gf37_audit_harvest046_2026_12_09.txt): 37 = 0 (SEAM), 55 = 18 (the seed orbit {18, 24, 32}), 495 = 14 (C9), 1110 = 0 (SEAM); orbit membership carries no information by itself.
MISSING for the investigation the paste proposes ("the exceptional transition from 19 labeled 1 to 91 labeled 31"): the rule that assigns 1, 2, 31. It blocks the check whether the label 1 on 19 is a break of the rule or part of it.
"""
import math
import pathlib
import re
from fractions import Fraction

import sympy

SEEDS = [19, 28, 37, 46, 55, 64, 73, 82, 91]
LABELS = [1, 2, 31, 2, 31, 2, 31, 2, 31]
digits = lambda n: (n // 10, n % 10)
rev = lambda n: int(str(n)[::-1])

# ---- the entries
assert [n for n in range(10, 100) if sum(map(int, str(n))) == 10] == SEEDS                      # A052224, first nine terms (the two-digit ones)
assert all(sum(digits(n)) == 10 and (1 + (n - 1) % 9) == 1 and n % 9 == 1 for n in SEEDS)
assert all(b - a == 9 for a, b in zip(SEEDS, SEEDS[1:]))
odd, even = SEEDS[0::2], SEEDS[1::2]
assert odd == [19, 37, 55, 73, 91] and even == [28, 46, 64, 82]
assert all(b - a == 18 for a, b in zip(odd, odd[1:])) and all(b - a == 18 for a, b in zip(even, even[1:]))

# ---- the mirror
mirrors = [(n, rev(n)) for n in SEEDS]
assert [(n + m, m - n) for n, m in mirrors[:5]] == [(110, 72), (110, 54), (110, 36), (110, 18), (110, 0)]
assert all(n + m == 110 for n, m in mirrors) and mirrors[4] == (55, 55) and [rev(n) for n in SEEDS] == SEEDS[::-1]
assert all(11 * sum(digits(n)) == 110 and rev(n) - n == 9 * (digits(n)[1] - digits(n)[0]) for n in SEEDS)
for a in range(10):                                                          # the closed forms hold for EVERY digit pair, so the field's constants are forced by a + b = 10
    for b in range(10):
        ab, ba = 10 * a + b, 10 * b + a
        aba, bab = 101 * a + 10 * b, 101 * b + 10 * a
        assert ab + ba == 11 * (a + b) and ba - ab == 9 * (b - a)
        assert aba + bab == 111 * (a + b) and aba - bab == 91 * (a - b)

# ---- the palindrome pairs
rows = [(n, 101 * digits(n)[0] + 10 * digits(n)[1], 101 * digits(n)[1] + 10 * digits(n)[0]) for n in SEEDS]
assert rows == [(19, 191, 919), (28, 282, 828), (37, 373, 737), (46, 464, 646), (55, 555, 555), (64, 646, 464), (73, 737, 373), (82, 828, 282), (91, 919, 191)]
assert all(x + y == 1110 for _, x, y in rows) and 1110 == 30 * 37 == 111 * 10 and sympy.factorint(1110) == {2: 1, 3: 1, 5: 1, 37: 1}
assert [x - y for _, x, y in rows[:5]] == [-728, -546, -364, -182, 0] and [91 * (digits(n)[0] - digits(n)[1]) for n in SEEDS[:5]] == [-728, -546, -364, -182, 0]
assert 555 == 3 * 5 * 37 == 111 * 5

# ---- the sum, the mean
assert sum(SEEDS) == 495 == 9 * 55 and Fraction(sum(SEEDS), 9) == 55 == SEEDS[4]
K3 = lambda n: int("".join(sorted(f"{n:03d}", reverse=True))) - int("".join(sorted(f"{n:03d}")))
assert [n for n in range(1000) if K3(n) == n] == [0, 495]                       # 495 is the 3-digit Kaprekar constant

# ---- the labels
assert "|".join(map(str, LABELS)) == "1|2|31|2|31|2|31|2|31"
assert LABELS == [1] + [2, 31] * 4 and sorted(set(LABELS)) == [1, 2, 31] and 31 > 9
assert [LABELS[i] for i in range(1, 9)] == [2 if i % 2 == 1 else 31 for i in range(1, 9)]          # by position parity (position 0 is the seed 19)
by_n = dict(zip(SEEDS, LABELS))
unequal = [(n, rev(n)) for n in SEEDS[:5] if by_n[n] != by_n[rev(n)]]
assert unequal == [(19, 91)] and by_n[19] == 1 and by_n[91] == 31                                  # the only mirror pair whose labels differ
assert all(by_n[n] == by_n[rev(n)] for n in SEEDS[1:5])
assert sum(1 for i in range(1, 9) if LABELS[i] == LABELS[(i + 1) % 9]) == 0 and LABELS[8] != LABELS[0]
assert not any(all(L[i] != L[(i + 1) % 9] for i in range(9)) for L in ([2, 31] * 4 + [2], [31, 2] * 4 + [31]))      # ... but a 2-label alternation cannot close on 9 entries: one defect is needed
# no modular rule on the framework residue separates 19 from the other odd-channel entries
assert len({n % 18 for n in odd}) == 1 and len({by_n[n] for n in odd}) == 2                       # 19, 37, 55, 73, 91 are all 1 mod 18, and their labels are 1, 31, 31, 31, 31
assert [n % 37 for n in SEEDS] == [19, 28, 0, 9, 18, 27, 36, 8, 17] and len({n % 37 for n in SEEDS}) == 9
assert all(sympy.isprime(x) for x in (191, 919, 373)) and sympy.factorint(737) == {11: 1, 67: 1}
both_prime = [n for n, x, y in rows[:5] if sympy.isprime(x) and sympy.isprime(y)]
assert both_prime == [19]

# no per-number class of the framework (the saved run) is constant on a label class: the labels are not the orbit, the Z/12 class or the position
text = (pathlib.Path(__file__).resolve().parents[2] / "records" / "gf37_audit_harvest046_2026_12_09.txt").read_text()
blocks = re.split(r"={70}\nn = (\d+)\n={70}\n", text)
orbit = {int(blocks[i]): re.search(r"\[3\] orbit\s*=\s*(\w+)", blocks[i + 1]).group(1) for i in range(1, len(blocks), 2)}
z12 = {int(blocks[i]): (re.search(r"Z/12Z class\s*=\s*(\d+)", blocks[i + 1]) or [None, "-"])[1] for i in range(1, len(blocks), 2)}
assert [orbit[n] for n in SEEDS] == ["CAS_EXT", "SA_ST_B", "SEAM", "SA_ST_A", "SEED", "NEG_H", "NEG_H", "TESLA", "NQR17"]
assert len({orbit[n] for n in (28, 46, 64, 82)}) == 4 and len({orbit[n] for n in (37, 55, 73, 91)}) == 4          # the label-2 entries and the label-31 entries each lie in four different orbits
assert len({z12[n] for n in (28, 46, 64, 82)}) > 1 and len({z12[n] for n in (37, 55, 73, 91)}) > 1
assert orbit[55] == "SEED" and 55 % 37 == 18 and orbit[1110] == "SEAM" and 1110 % 37 == 0 and orbit[495] == "C9" and 495 % 37 == 14

print("digit-sum-10 field: ab + ba = 110, aba + bab = 1110 = 30 x 37, sum 495 = 9 x 55 (all forced); labels 1 | (2 | 31) x 4: the only mirror pair with unequal labels is (19, 91)")
print("all assertions passed")
