# CLASS: AUDIT
"""
Pasted "four pillars" for turning finite modular observations into a research program on the Riemann hypothesis
(2026-11-29). Audit on arrival.

RIGHT (checked below where a number can be checked):
  Radix dependence: in base b the digital root is the residue by b - 1, so every mod-9 digit fact is a base-10 fact;
    the zeros are not. Example: gamma_1 = 14.134725141734... begins 141 | 34725 | 141 in base 10, and the same number in
    base 9 and base 11 shows no such pattern (computed below).
  Pillar 1: a Hilbert-Polya operator would have eigenvalues 1/4 + gamma_n^2 (= s(1 - s) at s = 1/2 + i gamma_n).
  Pillar 2: the explicit formula's prime side sum_p sum_m (log p / p^(m/2)) [f(m log p) + f(-m log p)]; Weil's
    criterion: RH is equivalent to positivity of that functional on suitable test functions.
  Pillar 3: xi(s) = (1/2) s (s - 1) pi^(-s/2) Gamma(s/2) zeta(s) and xi(s) = xi(1 - s) (checked at three points).
  Pillar 4: the binomial / covolume route gives Chebyshev's theta(x) = O(x); RH is equivalent to
    psi(x) - x = O(x^(1/2) log^2 x) (von Koch 1901). Schoenfeld's explicit form |psi(x) - x| < sqrt(x) log^2 x / (8 pi)
    for x >= 73.2 holds at every x checked up to 100,000.
WRONG (label): "theta(x) = O(x) ... is the Prime Number Theorem scale" -- O(x) is Chebyshev's bound (1850s), weaker than
  the PNT (theta(x) ~ x, 1896).
STATUS NOTE: the ledger marks all four pillars OPEN as routes for this framework. RH itself: per the Lean FRO / Mathlib
  statement of 21 Nov 2026, Alpoge's proof is certified (jacobian_3d_hadamard_668_check_2026_11_21.py, item 8). What
  stays open is any theorem tying the repo's finite structures (Z/333, the digit operators) to the zeros.
CONNECTIONS: theorem_192_hilbert_polya_delta_critique.py and berry_keating_gue_audit.py (pillar 1, already in the repo);
  explicit_formula.py (pillar 2: Riemann's J inverted by Mobius); the forced-check skill's "base-10 rendering" mechanism
  and the tier-test skill (re-run in other bases) are the repo's own form of the radix barrier.

FALSIFICATION: any assertion failing.
"""
import math
import pathlib

import mpmath as mp
from sympy import primerange

mp.mp.dps = 30
TH = pathlib.Path(__file__).resolve().parent
dr_b = lambda n, b: 0 if n == 0 else 1 + (n - 1) % (b - 1)
digit_sum_root = lambda n, b: n if n < b else digit_sum_root(sum_digits(n, b), b)


def sum_digits(n, b):
    s = 0
    while n:
        s, n = s + n % b, n // b
    return s


assert all(digit_sum_root(n, b) == dr_b(n, b) for b in range(3, 17) for n in range(1, 3000))
g1 = mp.zetazero(1).imag


def digits(x, b, k=14):
    ip = int(x)
    out = []
    while ip:
        out.append(ip % b)
        ip //= b
    s = "".join("0123456789ab"[d] for d in reversed(out))
    f = x - int(x)
    for _ in range(k):
        f *= b
        s += "0123456789ab"[int(f)]
        f -= int(f)
    return s


assert digits(g1, 10).startswith("14134725141") and "141" + "34725" + "141" == digits(g1, 10)[:11]
d9, d11 = digits(g1, 9), digits(g1, 11)
assert d9[:3] != d9[8:11] and d11[:3] != d11[8:11]
assert abs(mp.mpf(1) / 4 + g1 ** 2 - (mp.mpf(1) / 2 + 1j * g1) * (1 - (mp.mpf(1) / 2 + 1j * g1))) < mp.mpf("1e-20")
xi = lambda s: mp.mpf(1) / 2 * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
assert all(abs(xi(s) - xi(1 - s)) < mp.mpf("1e-20") for s in (mp.mpf(2), mp.mpc(0.3, 5), mp.mpc(0.7, -11)))
assert abs(xi(mp.mpc(0.5, g1))) < mp.mpf("1e-20")
psi, x0, worst = 0.0, 1, 0.0
pp = {}
for p in primerange(2, 100001):
    q = p
    while q <= 100000:
        pp[q] = math.log(p)
        q *= p
for x in range(2, 100001):
    psi += pp.get(x, 0.0)
    if x >= 74:
        worst = max(worst, abs(psi - x) / (math.sqrt(x) * math.log(x) ** 2 / (8 * math.pi)))
assert worst < 1
for f in ("theorem_192_hilbert_polya_delta_critique.py", "berry_keating_gue_audit.py", "explicit_formula.py"):
    assert (TH / f).exists(), f

if __name__ == "__main__":
    print("four pillars: radix barrier, xi symmetry, von Koch / Schoenfeld to 1e5 right; 'O(x) = PNT scale' mislabelled; worst ratio",
          round(worst, 3), "| gamma_1 base 9:", d9[:11], "base 11:", d11[:11])
