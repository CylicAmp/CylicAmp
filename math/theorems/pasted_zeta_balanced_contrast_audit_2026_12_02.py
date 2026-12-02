# CLASS: AUDIT
"""
Pasted result (2026-12-02, another tool): a balanced-frequency contrast D_bal on zeta zeros, weights equal on p - c = +6
and p - c = -6 within each band. First 300 zeros: D_bal = -0.00134450; zeros 10^12 + 301 .. 10^12 + 600: +0.00070612;
431 validation blocks: 211 positive, 220 negative. Claimed proof: for an affine spectrum Q(t) = a + bt the original
matching contributes -1.5b and the new weights cancel an affine trend in each band (not curvature). "The attached audit
includes the full Python and actual output" -- the attachment did not come with the paste.

Prior work: none on this contrast in the repo. Nearest thread: the Riemann-zero isolation score I_n / correction J_n
(zeros 40-52) in records/HANDOFF_UNIFIED_2026_12_02.md section 19.2, with its definitions also missing; the zeros near
10^12 are public (Odlyzko's table of zeros 10^12 + 1 .. 10^12 + 10^4, accurate to about 3 x 10^-9).

RIGHT:
  211 + 220 = 431.
  The two-sided error bound: | |phi + dphi|^2 - |phi|^2 | = |2 Re(conj(phi) dphi) + |dphi|^2| <= 2|phi||dphi| + |dphi|^2
    (checked on random complex values below). An upper bound on |phi + dphi| alone would give only one side.
  A squared modulus is unchanged by a common phase: |e^{i theta} phi|^2 = |phi|^2, so a Q built as |sum|^2 does not move
    when every ordinate is shifted by the same amount.
WHAT 211 / 220 SAYS: under a fair coin the two-sided sign-test p-value of 211 of 431 is 0.700. The validation blocks
  carry no sign preference, so one block negative and another positive is what a coin gives half the time; it is not
  evidence of a systematic contrast. This agrees with the paste's own "a nonzero asymptotic contrast remains OPEN".
MISSING (blocks re-running D_bal and checking the -1.5b proof): the attached audit -- the definitions of Q(t), p and c,
  the bands, the original matching and the balanced weights, and the script with its output.

FALSIFICATION: any assertion failing.
"""
import cmath
import random

from scipy.stats import binomtest

assert 211 + 220 == 431
pv = binomtest(211, 431, 0.5).pvalue
assert 0.69 < pv < 0.71

random.seed(2)
for _ in range(10000):
    phi = complex(random.uniform(-5, 5), random.uniform(-5, 5))
    d = complex(random.uniform(-1, 1), random.uniform(-1, 1)) * random.choice((1e-6, 1e-3, 1))
    lhs = abs(abs(phi + d) ** 2 - abs(phi) ** 2)
    assert lhs <= 2 * abs(phi) * abs(d) + abs(d) ** 2 + 1e-12
    th = random.uniform(0, 6.3)
    assert abs(abs(cmath.exp(1j * th) * phi) ** 2 - abs(phi) ** 2) < 1e-9

if __name__ == "__main__":
    print(f"211 + 220 = 431; sign test p = {pv:.3f}; error bound and phase invariance right; D_bal definitions missing")
