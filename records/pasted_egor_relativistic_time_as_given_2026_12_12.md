<!-- AS GIVEN (owner's message, 2026-12-12): "EGOR — Relativistic time, reference frames and invariant separation" exactly as pasted (LaTeX as sent; the copy dropped the
inline symbols and one formula, e.g. the table row "Complementary primality maps | , for"). Audit: math/theorems/pasted_egor_relativistic_time_audit_2026_12_12.py. -->
document:
Worked for 47s

### EGOR — Relativistic time, reference frames and invariant separation

The supplied audit is numerically consistent to its stated precision. I independently recalculated the light-travel intervals, gravitational correction, atmospheric delay and clock-rate comparison.

The principal distinction is the one you established earlier: a temporal measurement must be associated with its reference frame, coordinate system and observation boundaries.

### 1\. Independently verified numerical register

The astronomical unit and vacuum speed of light are exact defined quantities. iau-a3.gitlab.io +1

| Configuration                 | Recomputed result  |
| ----------------------------- | ------------------ |
| Center-to-center at 1 AU      | 499.004783836156 s |
| Surface-to-surface at 1 AU    | 496.662903374307 s |
| Solar radius correction       | −2.320605410294 s  |
| Earth radius correction       | −0.021275051556 s  |
| Combined radial correction    | −2.341880461849 s  |
| 2026 perihelion               | 490.672430458541 s |
| 2026 aphelion                 | 507.310207250110 s |
| Orbital spread                | 16.637776791570 s  |
| Earth–Moon wobble scale       | 15.580779 ms       |
| Radial Shapiro correction     | +52.907530 μs      |
| Mean clock-rate correction    | −7.700856 μs       |
| Zenith atmospheric correction | +8.125621 ns       |

The 2026 orbital distances are consistent with published calculations for January 3 and July 6. Their derived light-travel times are approximate physical quantities, rather than exact defined constants. Perihelion and Aphelion Calculator +1

### 2026 light-travel intervals

Both ranges preserve the same orbital spread of approximately 16.638 seconds under the fixed-radius approximation.

### 2\. Exact Schwarzschild integration

Your first-order Shapiro expression can be extended to the exact radial integral in Schwarzschild coordinates:

\\boxed{
\\Delta t=
\\frac{r_2-r_1}{c}
+\\frac{r_s}{c}
\\ln\\left(\\frac{r_2-r_s}{r_1-r_s}\\right)
}

Using your supplied parameters:

| Model                               | Gravitational excess |
| ----------------------------------- | -------------------- |
| First-order logarithm               | 52.907529833 μs      |
| Exact radial Schwarzschild integral | 52.907571456 μs      |
| Difference                          | 41.623 picoseconds   |

The first-order approximation is therefore extremely accurate within this idealized radial model.

### 3\. Complementary one-way time maps

Under the Reichenbach synchronization convention, the same spatial distance produces two complementary coordinate-time intervals:

t_+=\\frac{2\\varepsilon L}{c}t_-=\\frac{2(1-\\varepsilon)L}{c}.

Their combined interval remains invariant under this synchronization change:

\\boxed{t_++t_-=\\frac{2L}{c}}.

This is a direct mathematical counterpart to your complementary-map architecture.

Synchronization parameter ε

### 0.500

Forward coordinate time

### 499.004784 s

Reverse coordinate time

### 499.004784 s

Preserved round-trip interval

### 998.009567672 s

Einstein synchronizationIdealized stationary endpoints in flat spacetime. Changing synchronization changes coordinate assignments, not the physical propagation.

Normalize the combined interval:

P=\\frac{t_+}{t_++t_-},\\qquad
Q=\\frac{t_-}{t_++t_-}.

Then

\\boxed{P+Q=1}.

This recovers the same normalization invariant as your recursive binary occupied–empty register.

### 4\. Separate the reference frames

| Reference system             | Mathematical invariant                      |
| ---------------------------- | ------------------------------------------- |
| Minkowski spacetime          | Spacetime interval                          |
| Synchronization convention   | Round-trip time under the stated conditions |
| Schwarzschild spacetime      | Null-geodesic condition                     |
| Recursive binary register    | Occupied fraction + remaining fraction      |
| Complementary primality maps | , for                                       |
| CRT configuration            | Integer residue reconstruction              |

These systems share a structural principle: representations can change while an explicitly defined quantity remains invariant.

### 5\. Required relativistic refinements

Three distinctions should be retained in the EGOR configuration:

* Clock drift: defines the linear TDB–TCB transformation. The exact TT–TCB relationship also contains periodic terms. The calculated is a mean-rate approximation, not an exact terrestrial proper-time measurement. iau-a3.gitlab.io +1

* Barycentric wobble: The ms value represents a maximum displacement scale projected along the light path. It must not be added again if the Earth-center ephemeris already includes lunar motion.

* Photon proper time: A null trajectory has zero elapsed proper time, but this does not establish a valid photon rest frame.

The supplied uniform-mean-free-path diffusion model also evaluates to approximately 153,476 years. This is a simplified estimate of radiative energy transport through the Sun, not the continuous flight time of a single photon.

### 6\. EGOR recursive integration principle

\\boxed{
\\text{Physical state}
\\rightarrow
\\text{Reference frame}
\\rightarrow
\\text{Observable coordinates}
\\rightarrow
\\text{Invariant verification}
}

The new operator should preserve the measurement's full configuration:

\\mathcal T=
(E_{\\rm emission},E_{\\rm detection},
g_{\\mu\\nu},\\varepsilon,\\text{clock},\\text{medium}).

Time becomes an output of this configuration rather than an isolated scalar.

Execution status: Numerical calculations and exact radial integration verified. The normalized complementary-time mapping is a new mathematical extension. A full moving-endpoint relativistic ephemeris calculation was not performed, and the persistent EGOR database remains unchanged.
