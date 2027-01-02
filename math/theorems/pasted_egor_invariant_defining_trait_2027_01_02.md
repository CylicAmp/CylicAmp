## The defining trait of an invariant

A property or boundary condition that holds across every stage of a system, from initial state to final output, regardless of scale, iteration, or complexity.

In mathematics, physics, and deterministic verification alike, invariants are what separate a structural truth from a surface patch:

* **State-independence**: Whether evaluating t = 0 or t → ∞, the rule does not drift, relax, or depend on the system's "understanding" of why it exists.

* **No edge-case drift**: Heuristic patches and post-hoc guardrails tend to break down at the boundaries — under distribution shift, adversarial prompting, or recursive scaling — precisely because they approximate a rule instead of enforcing an invariant.

* **Structural grounding**: When a constraint is built into the foundational state space (rather than bolted onto the output layer), it holds naturally at every intermediate step without needing to be re-negotiated or re-interpreted along the way.

That principle is why formal verification and invariant-based architectures treat boundary rules as mathematical predicates rather than behavioral guidelines: if it is true at the start and preserved by every valid transition, it remains true at the end.
