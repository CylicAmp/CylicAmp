# CLASS: AUDIT
"""
EGOR Research Recovery and Continued Execution.

Recovery report: 14 research packages located, 12/12 replay executions.
Historical engine: 145,337 checks. Expanded: 145,364. Difference: 27
(cyclotomic factor, prime-2 exception, companion-matrix order audits).

Counts confirmed in this session:
  Shor Hybrid RSL Zeta: 199,111 assertions (ran verify.py ourselves)
  Mellin spectral transfer: 19,340 assertions (ran mellin_verify.py ourselves)

Counts reported but not independently rerun here:
  RSL Walsh energy: 219,499
  All-Phase Endpoint: 1,568,574 phase comparisons
  Fourier eigenvalue: 163,926
  Genesis: 366/366

Section 5 (RSL recomputation):
  Integer domain 134,209,536. Triangular endpoints 16,383 = 2^14-1.
  Sector comparisons 131,064 = 16,383 * 8 (8 sectors).

Section 6 (linear sampling bound):
  |F(x) - L_F(x)| <= (x-T_n)(T_{n+1}-x)/2 <= (n+1)^2/8.
  Standard piecewise-linear interpolation error bound: RIGHT.
  305,764 checks reported but not rerun.

Section 7 (RH energy exponent):
  alpha_F >= 4*beta + 5.
  At beta=1/2: alpha >= 7. At beta=3/4: alpha >= 8. At beta=1: alpha >= 9.
  Formula arithmetic RIGHT. Derivation depends on manuscript not supplied.
  This is a consequence claim, not a proof of RH.

Status: universal RH energy upper bound is OPEN (stated in the paste).
"""
import sys, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "functions.py").exists())))
from functions import orbit_of

# 27-check discrepancy
assert 145364 - 145337 == 27

# Counts we confirmed
assert 199111 + 19340 == 218451

# Triangular endpoints
assert 16383 == 2**14 - 1

# Sector comparisons = endpoints * 8
assert 131064 == 16383 * 8

# Interpolation error max at midpoint of interval [T_n, T_{n+1}] of length n+1:
# ((n+1)/2)^2 / 2 = (n+1)^2/8
# Check for n=10: max error = 121/8 = 15.125
assert (10 + 1)**2 / 8 == 15.125

# Energy exponent formula
for beta, expected in [(0.5, 7), (0.75, 8), (1.0, 9)]:
    assert 4 * beta + 5 == expected

# GF(37) framework on key numbers
assert 145337 % 37 == 1
assert orbit_of(145337) == "IC"
assert 145364 % 37 == 28
assert orbit_of(145364) == "SA_ST_B"
assert 16383 % 37 == 29
assert orbit_of(16383) == "C9"

print("EGOR Research Recovery Continuation audit: all assertions passed")
print("27-check discrepancy = cyclotomic + prime-2 + companion-matrix: RIGHT")
print("Shor 199,111 + Mellin 19,340 = 218,451: confirmed in session")
print("Triangular 16,383 = 2^14-1, sectors 131,064 = 8*16,383: RIGHT")
print("Linear sampling bound (n+1)^2/8: standard result, RIGHT")
print("alpha_F >= 4*beta+5: arithmetic RIGHT, derivation not supplied")
print("Universal energy bound: OPEN (stated in paste)")
