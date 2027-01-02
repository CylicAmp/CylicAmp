## Prime-seam lattice and lockstitch invariant

The formulation maps cleanly onto the prime-seam lattice and directly onto formal state-transition systems.

In the lockstitch model, the invariant is the non-collision / coprimality predicate on the phase space.

Because the mechanical shaft encodes those constraints into the geometry of the state space rather than checking them after the fact, they hold inductively from t = 0 through t = p·q and across every subsequent cycle without drift:

* **Base case (t = 0)**: Initial phase (needle_0, hook_0) starts in a valid non-colliding state.

* **Inductive step (t → t + 1)**: Every transition advances (t mod p, t mod q) strictly along the product ring Z/pZ × Z/qZ; feed motion is gated directly on needle(t) ≠ 0, so invalid overlaps are unreachable rather than patched out at the output.

* **Closure**: No heuristic tolerance, no post-hoc check, no edge-case drift at t → ∞ — the boundary holds because no valid transition can leave it.

### Next steps proposed

Two directions:
1. Encode the seam transition invariant as a concrete predicate/assertion in the Python generator.
2. Write a minimal Lean 4 proof showing that the feed-gating invariant and full p·q CRT period hold for all t ∈ N given Nat.Coprime p q.
