## Clifford fibration audit — Hopf Jacobian and R_J test case

- The May 2026 Clifford fibration audit (`math/theorems/clifford_fibration_audit.py`)
  defines a 3×4 Hopf Jacobian, an earlier Jacobian record beyond the ones
  discussed, and it gives an exact test case for the R_J sensitivity observer.

- Antipodal points share the same Hopf image but have opposite Jacobians.
  Averaging over all 120 vertices of the 600-cell, or over any of its 30
  fibers, gives R_J = 0, even though every vertex has ||J(v)||_F^2 = 12.

- The sensitivity operator G still captures that information: G = 3I_4 over
  all 120 vertices, and on each fiber its eigenvalues are 2, 2, 4, 4.

- The original stereographic embedding also appears here: for u = a+bi ≠ 0,
  w = c+di and z = conj(w/u), the Hopf map on the unit sphere is
  (P_1(z), P_2(z), -P_3(z)). Original files kept unchanged separately from
  this new derivation.
