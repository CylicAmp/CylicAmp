"""Audit of a supplied note (date claim corrected 2027-01-02) on the Hopf Jacobian in clifford_fibration_audit.py
(pasted 2027-01-02; author not stated).

Supplied claims, each re-run below against the repo's own hopf_map / hopf_jacobian
and the repo's 600-cell (hexacosichoron_600cell.generate_vertices):

  C1  antipodal points: same Hopf image, opposite Jacobians        RIGHT
  C2  ||J(v)||_F^2 = 12 at every vertex                            RIGHT
  C3  mean J over all 120 vertices = 0, and over each of 30 fibers RIGHT
      (the note calls this R_J; R_J is not defined in the repo --
       read here as the mean Jacobian)
  C4  G = mean J^T J = 3 I_4 over all 120                          RIGHT
  C5  on each fiber, eig(G) = 2, 2, 4, 4                           RIGHT
  C6  for u=a+bi != 0, w=c+di, z=conj(w/u): Hopf = (P1, P2, -P3)   RIGHT
      with P = inverse stereographic projection
      (2Re z, 2Im z, |z|^2-1)/(|z|^2+1); P1..P3 are not defined in
      this file or elsewhere in the repo, so the standard P is assumed.

Faults in the note:
  F1  WITHDRAWN. This audit first said the file dated to 2026-10-06, not May.
      Wrong: the note was right. The file was first committed 2026-05-12,
      commit 35ac1bae "Add Clifford Fibration Audit -- 600-cell 120 long radii
      verified", on another branch; 2026-10-06 is only when it reached main's
      line. The first check searched main's history alone. A commit date is
      also only when a file entered git, not when the work was done.
  F2  C1-C5 are forced, not properties of the 600-cell:
      J is linear in v, so any antipodally closed set has mean J = 0;
      ||J||_F^2 = 12|v|^2 on every point of S^3; G = 3 I holds for any
      spherical 2-design (the 600-cell is far more); each fiber here is
      {+-v, +-v i}, four evenly spaced points on the fiber circle, and any
      such set gives eig(G) = 2,2,4,4 (fiber plane averages 4 and 0 to 2,2;
      the horizontal plane keeps 4,4). The file's own line "no fragile long
      radius" is forced the same way.
  F3  Not a fault: P1..P3 and R_J were not found in the repo's git history on
      any branch (searched 2027-01-02). That says where they are not recorded,
      not that they do not exist: they may be in the other tool's session or in
      work that never reached git. Definitions wanted, to check against.
"""
import math
import sys
import os

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hexacosichoron_600cell import generate_vertices  # noqa: E402


def hopf_map(v):
    a, b, c, d = v
    return np.array([2 * (a * c + b * d), 2 * (b * c - a * d), a * a + b * b - c * c - d * d])


def hopf_jacobian(v):
    a, b, c, d = v
    return np.array([[2 * c, 2 * d, 2 * a, 2 * b],
                     [-2 * d, 2 * c, 2 * b, -2 * a],
                     [2 * a, 2 * b, -2 * c, -2 * d]])


V = np.array([tuple(v) for v in generate_vertices()], float)
assert len(V) == 120

# C1
for v in V:
    assert np.allclose(hopf_map(v), hopf_map(-v))
    assert np.allclose(hopf_jacobian(-v), -hopf_jacobian(v))
# C2
assert np.allclose([np.sum(hopf_jacobian(v) ** 2) for v in V], 12)
# fibers
fib = {}
for v in V:
    fib.setdefault(tuple(np.round(hopf_map(v), 6)), []).append(v)
assert len(fib) == 30 and all(len(f) == 4 for f in fib.values())
# C3
assert np.allclose(sum(hopf_jacobian(v) for v in V), 0)
assert all(np.allclose(sum(hopf_jacobian(v) for v in f), 0) for f in fib.values())
# C4
G = sum(hopf_jacobian(v).T @ hopf_jacobian(v) for v in V) / 120
assert np.allclose(G, 3 * np.eye(4))
# C5
for f in fib.values():
    Gf = sum(hopf_jacobian(v).T @ hopf_jacobian(v) for v in f) / 4
    assert np.allclose(np.linalg.eigvalsh(Gf), [2, 2, 4, 4])
# C6
rng = np.random.default_rng(1)
for _ in range(2000):
    v = rng.normal(size=4)
    v /= np.linalg.norm(v)
    a, b, c, d = v
    z = (complex(c, d) / complex(a, b)).conjugate()
    n = abs(z) ** 2
    P = np.array([2 * z.real, 2 * z.imag, n - 1]) / (n + 1)
    assert np.allclose(hopf_map(v), [P[0], P[1], -P[2]])

# F2: forcing -- random points reproduce C1-C3 and C5; a random 2-design is not
# needed for the point, a random antipodal set already gives mean J = 0.
R = rng.normal(size=(60, 4))
R /= np.linalg.norm(R, axis=1, keepdims=True)
R = np.vstack([R, -R])
assert np.allclose(sum(hopf_jacobian(v) for v in R), 0)
assert np.allclose([np.sum(hopf_jacobian(v) ** 2) for v in R], 12)
v = R[0]
vi = np.array([-v[1], v[0], -v[3], v[2]])
assert np.allclose(hopf_map(vi), hopf_map(v))           # v*i on the same fiber
Gf = sum(hopf_jacobian(p).T @ hopf_jacobian(p) for p in (v, -v, vi, -vi)) / 4
assert np.allclose(np.linalg.eigvalsh(Gf), [2, 2, 4, 4])

if __name__ == "__main__":
    print("C1-C6 RIGHT; May 2026 date RIGHT (35ac1bae, 2026-05-12); F2 all forced (random points reproduce), P and R_J definitions not in git; requested")
    print("All assertions passed.")
