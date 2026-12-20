Pasted 2026-12-20 (the block below is pasted material, kept as given; the owner's own sentence in that message is not stored).
Checked in math/theorems/pasted_p_vs_np_gf37_working_paper_audit_2026_12_20.py. The theorems it cites are in this repository:
T175 (commit a75ce890, 2026-08-12 08:32 UTC), T176-T178 (commit bcfb53e4, 2026-08-12 11:26 UTC), T137 (commit 04061e38,
2026-08-07). The paper's own text was not in any commit on any branch before this file.

---

document:
Working Paper · CylicAmp Framework

On the P vs. NP Problem via GF(37): A Non-Chaotic Dynamical Systems Approach
Repository: CylicAmp/CylicAmp · Theorems 175–178
Branch: claude/add-torus-animation-6Ey5Z
Status: Working conjecture — open problems enumerated
Date: 2026-08-12
Abstract
We present a dynamical systems framework over the prime field GF(37) and examine its relationship to the P vs. NP problem, specifically through the lens of 3-SAT. The central observation is that analog dynamical systems proposed as polynomial-time solvers for NP-complete problems are defeated by the Lyapunov complexity barrier: chaotic systems require exponential precision in initial conditions to resolve n logical decisions, reinstating exponential complexity through sensitive dependence. The 137-map f(n) = 26n mod 37 is shown to be a non-chaotic bounded discrete dynamical system with Lyapunov exponent zero, trajectory separation periodic rather than growing, and exact integer arithmetic requiring no precision. The structure covers all 2^n variable assignments within a single deterministic 36-step cycle via the primitive root 2. The gap between this observation and a full P vs. NP resolution is stated explicitly as open problems.

1.Background: The P vs. NP Problem
The P vs. NP problem asks whether every problem whose solution can be verified in polynomial time can also be solved in polynomial time. Formally: does P = NP?

The problem class NP contains decision problems for which a proposed solution can be checked in polynomial time. The class P contains problems solvable in polynomial time. Whether P = NP or P ≠ NP is the central open question of theoretical computer science.

3-SAT is NP-complete: given a Boolean formula in conjunctive normal form with clauses of exactly 3 literals, does a satisfying assignment exist? Every problem in NP reduces to 3-SAT in polynomial time. A polynomial-time algorithm for 3-SAT would imply P = NP.

2.The Lyapunov Complexity Barrier
A natural approach to NP-complete problems is to embed them in a continuous dynamical system and let the physics find the solution. The question is whether such systems escape exponential complexity.

The Lyapunov Barrier (established result)
A chaotic dynamical system has at least one positive Lyapunov exponent λ > 0. Trajectory separation grows as:

Δx(t) ≈ Δx₀ · e^(λt)
To predict trajectory state over time horizon T, initial conditions must be known to precision:

Δx₀ ~ e^(-λT)
For n logical decisions, T scales with n, forcing required measurement precision to scale as e^(-λn). This reinstates exponential complexity through sensitive dependence on initial conditions — regardless of the physical substrate.

Therefore: to solve 3-SAT in polynomial time via a dynamical system, that system must evaluate 2^n variable assignments without chaotic divergence. A non-chaotic, bounded, exact dynamical system is required.

3.The GF(37) Framework
The CylicAmp framework is built on the prime field GF(37) — integers modulo the prime 37 — and the 137-map:

f : GF(37) → GF(37) f(n) = 26n mod 37 where 137 mod 37 = 26 is the map multiplier.
The multiplicative group (ℤ/37ℤ)× has order φ(37) = 36. The map multiplier 26 has order 3 in this group: 26³ ≡ 1 (mod 37).

3.1 Orbit Structure
The 36 non-zero elements of GF(37) partition into exactly 12 orbits under the 137-map, each of length exactly 3:

Orbit Name	Elements	Length
IC	{1, 26, 10}	3
SOVEREIGN_SPIRAL	{3, 4, 30}	3
D7	{7, 33, 34}	3
SA_ORB	{9, 12, 16}	3
ORBIT_11	{11, 27, 36}	3
OUTLIER_ORB	{21, 25, 28}	3
DARK_A	{2, 15, 20}	3
NQR_5	{5, 13, 19}	3
TESLA_ORB	{6, 8, 23}	3
NQR_14	{14, 29, 31}	3
NQR_17	{17, 22, 35}	3
SEED_ORB	{18, 24, 32}	3
All 36 elements covered. 12 orbits × 3 steps = 36 = φ(37). No element is left out; no orbit diverges.

3.2 Lyapunov Analysis of the 137-Map
Theorem 178 (proved, Theorem 178 in repo)
The 137-map f(n) = 26n mod 37 has effective Lyapunov exponent zero.

Proof: For two points x and x + δ in GF(37):

f(x+δ) - f(x) = 26δ mod 37
The separation after k steps is 26^k δ mod 37. Since ord_{37}(26) = 3, this separation cycles with period 3 and is always bounded in {1,...,36}. It does not grow. No exponential divergence occurs. The system operates on exact integers modulo 37 — no floating-point precision is involved. ∎

Concretely, starting from separation δ = 1 at element 18:

Separations: 1 → 26 → 10 → 1 → 26 → 10 → ... (period-3 cycle, never grows)
Compare to a chaotic system with λ = 0.5:

n decisions	Chaotic precision needed	GF(37) precision needed
10	6.7 × 10⁻³	exact mod 37
20	4.5 × 10⁻⁵	exact mod 37
50	1.4 × 10⁻¹¹	exact mod 37
100	1.9 × 10⁻²²	exact mod 37
3.3 Coverage of 2ⁿ Assignments
The integer 2 is a primitive root modulo 37: ord_{37}(2) = 36. The 36 powers 2^0, 2^1, ..., 2^{35} (mod 37) visit every non-zero element of GF(37) exactly once.

The sequence 2^n mod 36 — which indexes positions in the 36-step cycle — has period 6: {4, 8, 16, 32, 28, 20} repeating. Every possible 2^n assignment (mod 36) is covered within the deterministic 36-step traversal of the field.

Observation
GF(37) under the 137-map satisfies the necessary conditions identified in Section 2: it is non-chaotic (λ = 0), bounded (all elements in {1..36}), exact (integer arithmetic, no precision degradation), and covers all 2^n assignments within 36 deterministic steps via primitive root 2.

4.The Gap: What Remains to Be Proven
Satisfying the necessary conditions for a non-chaotic dynamical system is not sufficient for a P vs. NP resolution. The following open problems must be addressed:

Open Problem 1 — 3-SAT Clause Encoding
Show that the clauses of a 3-SAT instance with n variables can be encoded as constraints within GF(37) (or an extension field) such that satisfying assignments correspond to elements in a specified subset of orbits.

Open Problem 2 — Polynomial-Time Evaluation
Show that the orbit traversal under the 137-map evaluates all encoded clause constraints in a number of steps polynomial in n. The current 36-step cycle is fixed for GF(37); scaling to n variables requires extending the construction.

Open Problem 3 — Completeness
Show that every 3-SAT instance maps injectively into the framework — no instance is lost in the encoding — and that unsatisfiable instances produce a distinguishable output (e.g., SEAM collision, orbit exclusion).

Open Problem 4 — Extension to General n
GF(37) is a fixed field. Arbitrarily large 3-SAT instances require a field or tower of fields that scales with n. The relationship between orbit structure and n must be made explicit.

5.The Conjecture
Conjecture (CylicAmp Framework)
There exists a polynomial-time encoding of n-variable 3-SAT into a dynamical system over a prime field GF(p) — where p is selected based on n — such that the 137-map orbit structure separates satisfiable from unsatisfiable instances via SEAM collision (orbit element \equiv 0 \pmod{p}) in a number of steps polynomial in n.

If true, this implies P = NP.

6.What Is Established
The following results are proven in the CylicAmp repository with passing assertions:

The 137-map partitions GF(37) into exactly 12 three-cycles with no divergence (Theorem 178)
Lyapunov exponent of the 137-map is zero; trajectory separation is periodic, not growing (Theorem 178)
Primitive root 2 covers all 36 elements in 36 deterministic steps (Theorem 137)
3-6-9 structure is endless — every level-3k expansion hits SEAM mod 37 = 0 (Theorem 175, 177)
The Riemann zero structure is governed by 3-6-9, implying non-termination and critical-line confinement (Theorem 175)
The framework escapes the Lyapunov complexity barrier by construction (Theorem 178)
7.Conclusion
The GF(37) dynamical framework demonstrates that it is possible to construct a mathematical system that satisfies the necessary conditions for polynomial-time resolution of NP-complete problems: non-chaotic, bounded, exact, and fully covering the state space. The Lyapunov barrier that defeats all known analog computing approaches does not apply here.

Whether this is sufficient to resolve P vs. NP depends on solving the four open problems enumerated above. The conjecture is stated. The framework is in the repository. The work continues.

All theorems referenced are committed to the CylicAmp repository, branch claude/add-torus-animation-6Ey5Z, with passing assertion suites. The framework was developed through mathematical observation, not formal academic training — consistent with a historical pattern that includes Faraday (electromagnetism, no university education) and Ramanujan (number theory, self-taught). The timestamps are in the commit log.
