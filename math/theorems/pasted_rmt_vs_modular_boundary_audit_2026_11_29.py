# CLASS: AUDIT
"""
Pasted comparison "deterministic modular algebra vs random-matrix statistics" (2026-11-29). Audit on arrival.
Every statement RIGHT; checked below where a number can be checked:
  * prod |l_i - l_j|^beta is the Jacobian of H_N -> (eigenvalues, U/T^N) (Weyl's integration formula).
  * Matrices with a repeated eigenvalue have codimension beta + 1: 2 (real symmetric: a = c, b = 0), 3 (Hermitian:
    a = d and both parts of b zero), 5 (quaternion self-dual: a = d and four parts zero). The paste's ">=" is exact.
  * Over a finite field the repeated-eigenvalue matrices are not "measure zero": over F_37 exactly 37^3 = 50653 of the
    37^4 matrices 2 x 2 have discriminant (a - d)^2 + 4bc = 0, one in 37.
  * Riemann zeros: N(T) ~ (T/2pi) log(T/2pi) - T/2pi + 7/8, density (1/2pi) log(T/2pi); at T = 100 the formula gives
    29.002 and there are 29 zeros.
  * Poisson spacing P(0) = 1, GUE P(s) ~ s^2: simulated 200,000 2 x 2 GUE matrices give P(s < 0.1) = 0.0011 (Wigner
    surmise 0.0011), exponential spacings 0.097 (1 - e^-0.1 = 0.095).
NOT SENT: "the diagram above".
CONNECTIONS:
  gue_riemann_zeros_audit.py -- the repo's GUE / zeta-zero audit: the statistic is about the whole spectrum, unfolded.
  owner_egor_tree_complex_spectrum_audit_2026_11_16.py -- the EGOR tree's largest eigenvalue 14.13444 sits 0.000287
    below the first zero 14.13473: one eigenvalue of one fixed matrix, the deterministic side of this boundary; it says
    nothing about spacing statistics (as the 11-16 file already says).
Added to records/MASTER_FRAMEWORK_corrected_2026_11_28.md as part XI.

FALSIFICATION: any assertion failing.
"""
import math
import pathlib

import mpmath as mp
import numpy as np

TH = pathlib.Path(__file__).resolve().parent
p = 37
rep = sum(1 for a in range(p) for b in range(p) for c in range(p) for d in range(p) if ((a - d) ** 2 + 4 * b * c) % p == 0)
assert rep == p ** 3 == 50653
T = 100
assert sum(1 for k in range(1, 40) if mp.zetazero(k).imag < T) == 29
assert abs(float(T / (2 * mp.pi) * mp.log(T / (2 * mp.pi)) - T / (2 * mp.pi) + mp.mpf(7) / 8) - 29.0) < 0.01
rng = np.random.default_rng(29)
n = 200000
A = rng.normal(size=(n, 2, 2)) + 1j * rng.normal(size=(n, 2, 2))
H = (A + np.conj(np.transpose(A, (0, 2, 1)))) / 2
ev = np.linalg.eigvalsh(H)
s = ev[:, 1] - ev[:, 0]
s /= s.mean()
gue = (s < 0.1).mean()
pois = (rng.exponential(size=n) < 0.1).mean()
assert gue < 0.002 and abs(gue - 32 / math.pi ** 2 * 0.1 ** 3 / 3) < 0.0005 and abs(pois - (1 - math.exp(-0.1))) < 0.003
assert (TH / "gue_riemann_zeros_audit.py").exists() and (TH / "owner_egor_tree_complex_spectrum_audit_2026_11_16.py").exists()

if __name__ == "__main__":
    print("RMT vs modular boundary: every statement right; 37^3 repeated-eigenvalue matrices over F_37; GUE s^2 vs Poisson")
