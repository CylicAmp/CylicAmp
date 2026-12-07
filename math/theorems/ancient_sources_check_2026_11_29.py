# CLASS: RECORD
"""
Ancient sources for methods used in this repo (2026-11-29), after the owner's point that many answers given now were
answered in ancient times. Each row of LITERATURE_MAP.md section 8 checked:
  Sunzi Suanjing (3rd-5th c. CE): leaves 2 by 3, 3 by 5, 2 by 7 -> 23 -- the Chinese remainder theorem used for
    Z/333 = Z/9 x Z/37 (Psi(5, 29) = 140, michael_prime_crt.py).
  Archimedes (c. 250 BCE): polygons 6, 12, 24, 48, 96 -> 3 10/71 < pi < 3 1/7 -- the family n = 6 x 2^k of
    math/exhaustion/ellipse_selector/.
  Lo Shu: 4 9 2 / 3 5 7 / 8 1 6, every line 15 (theorem_104_lo_shu_gf37.py).
  Euclid IX.20 (c. 300 BCE): 2.3.5.7.11.13 + 1 = 30031 = 59 x 509.
  Plimpton 322 (c. 1800 BCE): 119^2 + 120^2 = 169^2.
"""
import math
import pathlib
from fractions import Fraction as F

from sympy import factorint
from sympy.ntheory.modular import crt

ROOT = pathlib.Path(__file__).resolve().parents[2]
assert crt([3, 5, 7], [2, 3, 2])[0] == 23 and (37 * 5 + 297 * 29) % 333 == 140
assert [6 * 2 ** k for k in range(5)] == [6, 12, 24, 48, 96]
n = 96
assert 3 + F(10, 71) < math.pi < 3 + F(1, 7)
assert n * math.sin(math.pi / n) < math.pi < n * math.tan(math.pi / n) and 3 + 10 / 71 < n * math.sin(math.pi / n)
L = [[4, 9, 2], [3, 5, 7], [8, 1, 6]]
lines = L + [list(c) for c in zip(*L)] + [[L[i][i] for i in range(3)], [L[i][2 - i] for i in range(3)]]
assert all(sum(l) == 15 for l in lines) and len(lines) == 8
assert 2 * 3 * 5 * 7 * 11 * 13 + 1 == 30031 and factorint(30031) == {59: 1, 509: 1}
assert 119 ** 2 + 120 ** 2 == 169 ** 2
assert "## 8. Ancient sources" in (ROOT / "docs" / "LITERATURE_MAP.md").read_text()
assert (ROOT / "math" / "theorems" / "theorem_104_lo_shu_gf37.py").exists()

if __name__ == "__main__":
    print("ancient sources: Sunzi 23, Archimedes 96-gon, Lo Shu 15, Euclid 30031, Plimpton 119/120/169 -- all right")
