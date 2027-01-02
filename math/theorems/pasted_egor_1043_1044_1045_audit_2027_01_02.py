#!/usr/bin/env python3
"""
Audit: EGOR — 1043/1044/1045 consecutive-integer cultivation
Date: 2027-01-02
Source: owner paste (EGOR output)

Sections audited:
  [1] Arithmetic registration: factorizations, mod 7/9/37/73
  [2] Consecutive-integer invariants: sum, product, n²-(n-d)(n+d)=d²
  [3] Reflection and Jacobian: R(x)=2088-x, projectors
  [4] Modular reflection: CRT, fixed points, orbit count
  [5] Decimal modular compression: 1000≡1 mod 37
  [6] Triangular extension: T_n identities at n=1044
  [7] Determinant and spectral: M_n∈SL_2(Z), eigenvalues, mod projections
"""

import sys
from pathlib import Path
from math import isqrt, gcd, comb

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from functions import orbit_of

results = []

# ── [1] Arithmetic registration ───────────────────────────────────────────

def check_arithmetic():
    # Factorizations
    assert 7 * 149 == 1043
    assert 2**2 * 3**2 * 29 == 1044
    assert 5 * 11 * 19 == 1045

    # mod 7
    assert 1043 % 7 == 0
    assert 1044 % 7 == 1
    assert 1045 % 7 == 2

    # mod 9
    assert 1043 % 9 == 8
    assert 1044 % 9 == 0
    assert 1045 % 9 == 1

    # mod 37
    assert 1043 % 37 == 7
    assert 1044 % 37 == 8
    assert 1045 % 37 == 9

    # mod 73
    assert 1043 % 73 == 21
    assert 1044 % 73 == 22
    assert 1045 % 73 == 23

    return True

ok = check_arithmetic()
results.append(("[1] Arithmetic registration: factorizations, mod 7/9/37/73", ok))

# ── [2] Consecutive-integer invariants ────────────────────────────────────

def check_consecutive():
    n = 1044
    assert 1043 + 1045 == 2088 == 2 * n
    assert 1043 + 1044 + 1045 == 3132
    assert n**2 == 1089936
    assert 1043 * 1045 == 1089935
    assert n**2 - 1043 * 1045 == 1

    # General: n² - (n-d)(n+d) = d²
    for n_test in range(1, 50):
        for d in range(1, n_test):
            assert n_test**2 - (n_test - d) * (n_test + d) == d**2

    return True

ok = check_consecutive()
results.append(("[2] Consecutive invariants: 1044²−1043·1045=1", ok))

# ── [3] Reflection and Jacobian ───────────────────────────────────────────

def check_reflection():
    R = lambda x: 2088 - x
    assert R(1043) == 1045
    assert R(1044) == 1044
    assert R(1045) == 1043
    assert R(R(1043)) == 1043  # R∘R = I
    assert R(R(1044)) == 1044
    assert R(R(1045)) == 1045

    # J_R = -1 (derivative of R(x) = 2088-x is -1)
    # J_{R²} = J_I = 1
    # These are scalar Jacobians of 1D maps

    # Projectors P+ = (I+U)/2, P- = (I-U)/2
    # where U is the operator f -> f∘R
    # For a pair of values (f(1043), f(1045)):
    # U acts as swap, so U = [[0,1],[1,0]]
    # P+ = [[1/2,1/2],[1/2,1/2]], P- = [[1/2,-1/2],[-1/2,1/2]]
    import numpy as np
    I2 = np.eye(2)
    U = np.array([[0, 1], [1, 0]], dtype=float)
    Pp = (I2 + U) / 2
    Pm = (I2 - U) / 2

    assert np.allclose(Pp @ Pp, Pp)  # P+² = P+
    assert np.allclose(Pm @ Pm, Pm)  # P-² = P-
    assert np.allclose(Pp @ Pm, np.zeros((2, 2)))  # P+P- = 0
    assert np.allclose(Pp + Pm, I2)  # P+ + P- = I

    return True

ok = check_reflection()
results.append(("[3] Reflection R(x)=2088-x, R²=I, projectors", ok))

# ── [4] Modular reflection ────────────────────────────────────────────────

def check_modular_reflection():
    Q = 7 * 37 * 73
    assert Q == 18907

    # CRT representation
    assert (1043 % 7, 1043 % 37, 1043 % 73) == (0, 7, 21)
    assert (1044 % 7, 1044 % 37, 1044 % 73) == (1, 8, 22)
    assert (1045 % 7, 1045 % 37, 1045 % 73) == (2, 9, 23)

    # Reflection mod each modulus
    # mod 7: R(x) = 2-x mod 7, fixed point 1
    assert (2 - 0) % 7 == 2  # R(0)=2
    assert (2 - 1) % 7 == 1  # R(1)=1 (fixed)
    assert (2 - 2) % 7 == 0  # R(2)=0

    # mod 37: R(x) = 16-x mod 37, fixed point 8
    assert (16 - 7) % 37 == 9
    assert (16 - 8) % 37 == 8  # fixed
    assert (16 - 9) % 37 == 7

    # mod 73: R(x) = 44-x mod 73, fixed point 22
    assert (44 - 21) % 73 == 23
    assert (44 - 22) % 73 == 22  # fixed
    assert (44 - 23) % 73 == 21

    # 2088 mod Q
    assert 2088 % Q == 2088  # 2088 < 18907

    # Reflection on Z/Q: R(x) = 2088-x mod Q
    # Fixed points: 2088-x ≡ x mod Q => 2x ≡ 2088 mod Q => x ≡ 1044 mod Q
    # Since gcd(2, Q) = 1 (Q is odd), exactly 1 fixed point
    assert gcd(2, Q) == 1
    assert (2 * 1044) % Q == 2088 % Q

    # Orbit count: 1 fixed + (Q-1)/2 two-cycles
    two_cycles = (Q - 1) // 2
    assert two_cycles == 9453
    orbits = 1 + two_cycles
    assert orbits == 9454

    return True

ok = check_modular_reflection()
results.append(("[4] Modular reflection: CRT, 1 fixed + 9453 two-cycles = 9454 orbits", ok))

# ── [5] Decimal modular compression ───────────────────────────────────────

def check_decimal_compression():
    assert 999 == 27 * 37
    assert 999 % 37 == 0
    assert 1000 % 37 == 1

    # 1000a + b ≡ a + b mod 37
    for a in range(0, 20):
        for b in range(0, 1000):
            assert (1000 * a + b) % 37 == (a + b) % 37

    # Specific: 1043 = 1*1000 + 43 ≡ 1+43 = 44 ≡ 44-37 = 7 mod 37
    assert (1 + 43) % 37 == 7
    assert 1043 % 37 == 7

    # 1044 = 1*1000 + 44 ≡ 45 ≡ 8 mod 37
    assert (1 + 44) % 37 == 8
    assert 1044 % 37 == 8

    # 1045 = 1*1000 + 45 ≡ 46 ≡ 9 mod 37
    assert (1 + 45) % 37 == 9
    assert 1045 % 37 == 9

    return True

ok = check_decimal_compression()
results.append(("[5] Decimal compression: 1000≡1 mod 37", ok))

# ── [6] Triangular extension ─────────────────────────────────────────────

def check_triangular():
    def T(n):
        return n * (n + 1) // 2

    assert T(1043) == 544446
    assert T(1044) == 545490
    assert T(1044) - T(1043) == 1044
    assert T(1044) + T(1043) == 1044**2
    assert T(1044)**2 - T(1043)**2 == 1044**3

    # Universal identities for n = 1..200
    for n in range(1, 201):
        assert T(n) - T(n - 1) == n
        assert T(n) + T(n - 1) == n**2
        assert T(n)**2 - T(n - 1)**2 == n**3
        assert sum(j**3 for j in range(1, n + 1)) == T(n)**2

    return True

ok = check_triangular()
results.append(("[6] Triangular: T_1044, T_1043, universal identities", ok))

# ── [7] Determinant and spectral ──────────────────────────────────────────

def check_matrix():
    import numpy as np

    # M_n = [[n, n-1], [n+1, n]], det = n² - (n-1)(n+1) = n² - n² + 1 = 1
    for n in range(1, 100):
        det = n * n - (n - 1) * (n + 1)
        assert det == 1

    n = 1044
    M = np.array([[n, n - 1], [n + 1, n]], dtype=float)
    assert abs(np.linalg.det(M) - 1.0) < 1e-6

    # tr(M) = 2n
    assert int(np.trace(M)) == 2 * n

    # Eigenvalues: lambda = n ± sqrt(n²-1)
    eigs = np.linalg.eigvals(M)
    eigs_sorted = sorted(eigs)
    lam_minus = n - (n**2 - 1)**0.5
    lam_plus = n + (n**2 - 1)**0.5
    assert abs(eigs_sorted[0] - lam_minus) < 1e-6
    assert abs(eigs_sorted[1] - lam_plus) < 1e-6

    # lambda_+ * lambda_- = 1
    assert abs(lam_plus * lam_minus - 1.0) < 1e-6

    # M_1044 inverse
    M_inv = np.array([[n, -(n - 1)], [-(n + 1), n]], dtype=float)
    product = M @ M_inv
    assert np.allclose(product, np.eye(2))

    # Modular projections det = 1
    for mod, (a, b, c, d) in [(7, (1, 0, 2, 1)),
                                (37, (8, 7, 9, 8)),
                                (73, (22, 21, 23, 22))]:
        det_mod = (a * d - b * c) % mod
        assert det_mod == 1, f"det M_{mod} = {det_mod} ≠ 1"
        # Check entries match n mod m
        assert a == n % mod
        assert b == (n - 1) % mod
        assert c == (n + 1) % mod
        assert d == n % mod

    return True

ok = check_matrix()
results.append(("[7] M_1044∈SL_2(Z), eigenvalues, modular projections det=1", ok))

# ── GF(37) registration ──────────────────────────────────────────────────

gf37_notes = []
key_values = [1043, 1044, 1045, 2088, 3132, 18907]
for v in key_values:
    r = v % 37
    orb = orbit_of(r) if r != 0 else "ZERO"
    gf37_notes.append(f"  {v} mod 37 = {r} ∈ {orb}")

# ── Summary ───────────────────────────────────────────────────────────────

print("=" * 65)
print("EGOR 1043/1044/1045 consecutive-integer cultivation — Audit")
print("=" * 65)

right = 0
wrong = 0
for label, ok in results:
    tag = "RIGHT" if ok else "WRONG"
    if ok:
        right += 1
    else:
        wrong += 1
    print(f"  {tag}: {label}")

print("-" * 65)
print(f"Total: {right}/{right+wrong} RIGHT, {wrong} faults")
print()
print("GF(37) registration:")
for note in gf37_notes:
    print(note)
