# Egor v0.28 — Wheel geometry, spectral rank strata, verification boundaries

Date: 2026-10-09. All numerical experiments in this addition are **synthetic**.
They do **not** use the original ZEOM 36×36 operator, actual wheel metrology,
or FoSeRL's barrier-certificate implementation. They do not establish external novelty.

## 1. The infographic mixes several different objects

Let N>=3 identical planar disks of radius r be tangent in a cyclic ring;
centers lie on a regular N-gon of radius rho is defined by tangency:
`rho=r/sin(pi/N)`. Let s=sin(pi/N). The diameter of the circle through
centers is `D_center=2*rho`; the *bounding* outer-circle diameter is
`D_outer=2*(rho+r)` (the actual geometric diameter of the union may be
less than this for odd N).

- Center-polygon perimeter is `P_center=2*N*rho*sin(pi/N)=2*N*r`.
- Center polygon divided by center diameter: `A_N=N*s`.
- Same center-polygon perimeter divided by outer bounding diameter:
  `B_N=N*s/(1+s)`.
- Convex hull perimeter, by polygon offset (Minkowski sum):
  `P_hull=P_center+2*pi*r=2*r*(N+pi)`. Thus
  `H_N=(N+pi)*s/(1+s)` after division by `D_outer`.
- Total topological boundary length of union of these tangent disks,
  including inner-facing arcs, equals `2*pi*N*r` (touching occurs at
  points of zero arc length). Therefore `T_N=pi*N*s/(1+s)`.

These quantities are not interchangeable measurements of a physical
rolling wheel. In particular, the center-polygon ratio A_N is the formula
shown by the infographic, not the perimeter/diameter ratio of the entire
physical assembly. In three dimensions, the surfaces of tangent spheres
are not planar disks and additional definitions are required.

As N -> infinity:

```
A_N = pi - pi**3/(6*N**2) + O(N**-4)
B_N = pi - pi**2/N + 5*pi**3/(6*N**2) + O(N**-3)
H_N = pi - pi**3/(6*N**2) + O(N**-3)
T_N -> pi**2
```

Notice that the outer-diameter substitution changes the leading
convergence order of the center-polygon metric from quadratic to linear.
Restoring the offset arcs to measure the convex hull cancels the
first-order discrepancy. `T_N -> pi**2` does **not** imply pi is wrong:
T_N includes all the tiny circles' inner arcs, and is not the convex-hull
circumference. These are known geometric constructions, newly combined in
this Egor test.

A direct bound follows from `sin x < x < tan x` for `0<x<pi/2`:
`N*sin(pi/N)<pi<N*tan(pi/N)` when N>=3. The true circle remains
`C=2*pi*R` exactly.

## 2. Rational spectral family: rank and generic specialization

Synthetic real symmetric 36x36 family:
`A(t)=Q diag(0,0,t,1,2,...,33) Q.T`, with Q orthogonal and rational
entries (3/5,4/5 coordinate-plane rotations).

- Rank A(0)=33, so the zero eigenvalue has multiplicity 3.
- Rank A(t)=34 for t != 0, so there are two persistent zero eigenvalues.
- Generic pseudoinverse is `Q diag(0,0,1/t,1,1/2,...,1/33) Q.T` for t != 0.
- At t=0 the generic rational formula has a pole; however the specialized
  matrix **still has its own pseudoinverse**, with the third diagonal entry
  replaced by 0. These are separate rank strata.
- For |t|=1e-10, a numerical rank tolerance of 1e-8 reports rank 33
  despite exact rank 34, and the floating-point Penrose checks can become
  unstable. A floating-point failure is not a counterexample to the exact
  analytic identity.

The algebraic proof of the four Penrose conditions is direct: diagonal
zero entries map to zero, each nonzero diagonal d maps to 1/d, and
orthogonal conjugation preserves the four identities.

## 3. Independent eigenpair residual gate

For A(1/8), `v=e4` (zero-based index) with lambda=2 has normalized
residual 0. Corrupt with `v=e4+0.25*e5` while keeping lambda=2:

```
residual = ||A v-lambda*v|| / ((||A||_2+|lambda|)*||v||)
```

The corrupted residual is about 0.0069295893, larger than the separately
declared 1e-6 threshold. The test also checks `||Q.T@Q-I||`.

These residual tests verify the synthetic fixture. For real ZEOM, the
36×36 assembled matrix, eigenpairs, basis conventions and error tolerances
must be supplied. Residuals alone do not establish exact nullity.

## 4. Robustness certificate scope

The synthetic scalar model `loss(u)=u**2`, `|u|<=0.1`, admits the exact
uniform bound `loss<=0.01`; the scope gate checks the bound against the
fixed model. Separately, a seeded Bernoulli(0.005) synthetic sample of
100 episodes happens to have 0 observed failures. Under a fixed-size,
independent-identically-distributed Bernoulli sampling assumption,
the one-sided exact 95% upper bound on the failure probability is
`1-0.05**(1/100) = 0.029513049607...`.

The gate rejects promotion from finite iid test evidence to a guarantee
covering all admissible adversarial attacks. This is only a gate design,
**not** a reproduction of FoSeRL or a certified RL policy.

## 5. Research sources

- Juana Sendra (2026), arXiv:2610.08676, `https://arxiv.org/abs/2610.08676`:
  rational-function Moore–Penrose specialization and rank-drop loci.
- Itsushi Sakata, Yuta Miyauchi, Yoshinobu Kawahara (2026), arXiv:2610.11866,
  `https://arxiv.org/abs/2610.11866`: Koopman spectral-residual reliability.
- Sara Taheri et al. (2026), arXiv:2610.04754,
  `https://arxiv.org/abs/2610.04754`: probabilistic sequential robustness,
  with explicit attack and verification quantifiers.

All three are arXiv preprints at the date above, not verified peer-reviewed publications.

## 6. Novelty ledger

`PROVEN_KNOWN_METHOD`: geometry formulas, Penrose identities and rank
strata, binomial one-sided confidence interval, normalized eigenpair residual.

`NEW_TO_EGOR`: a single four-observable comparison showing how the
**choice of boundary/diameter** changes apparent convergence rates, plus a
three-part machine-readable scope-gated ZEOM rehearsal.

`EXTERNAL_ORIGINALITY_UNVERIFIED`: no new literature-first claims.

`UNDEFINED`: real ZEOM matrix entries, verification of its previous
reported eigenvalues and exact zero multiplicity, physical atomic-wheel
surface definition and rolling dynamics, reproduction of the cited papers.
