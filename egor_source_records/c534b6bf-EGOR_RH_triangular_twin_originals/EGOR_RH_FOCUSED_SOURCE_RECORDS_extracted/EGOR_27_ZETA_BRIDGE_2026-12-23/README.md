# EGOR: exact 27-state/108-state zeta and 369 bridge
Date: 2026-12-23 (America/Chicago).

## Source continuity
The original EGOR cyclotomic spectral script, November SFST zeta manuscript, and December RH/Shor 3+1 package are copied unchanged from the verified 1353-file research export. Their original Library IDs are:
- egor_cyclotomic_spectral.py: libfile_e9a9688bed108191aad33a7ec3bd15be
- EGOR_SFST_ZETA_MANUSCRIPT.tex: libfile_972673fd020481918530fa86a5cf45dd
- EGOR_RH_SHOR_3PLUS1_2026-12-22.zip: libfile_a0dac43cf6a881918902c922370244de

The original 27-state Cayley graph and its spectrum, 8 cyclotomic CRT roots, 137 seed, 37/73 register, mod-37 four-character projection, 369 residue channels, and SFST substitution u=3^(-s) are the source structures. This package adds a joint arithmetic realization and analytic projector identity.

## Theorem 1: common 27-state operator
Let N=7*37*73=18907=137^2+137+1 and r_p=137 mod p=(4,26,64).
For a unit n modulo N, define ell_p(n) by
n^((p-1)/3) = r_p^ell_p(n) (mod p), ell_p in Z/3.
Each coordinate is a multiplicative character exponent, since r_p has order 3. Their triple ell is a group homomorphism into (Z/3)^3. Its values on 2,3,5 are
(1,1,1), (2,2,0), (1,2,2).
These form a basis (determinant 2 modulo 3), so the map is surjective. Each fiber has 15552/27=576 units.
Let T_p translate a state by ell(p). Then
A=T_2+T_2^(-1)+T_3+T_3^(-1)+T_5+T_5^(-1)
is precisely the original Cartesian product of three triangles, in the arithmetic basis. The spectrum is 6 (1), 3 (6), 0 (12), -3 (8).
Proof: each coordinate contributes eigenvalues 2,-1,-1, so the eigenvalue with k nonzero coordinates is 6-3k with multiplicity binom(3,k)*2^k.
Thus the principal projector is
P6=(A-3I)A(A+3I)/162=J/27.
Here J is the all-ones matrix. The equality is independently checked with integer matrix arithmetic.

## Theorem 2: exact Riemann zeta channel
For a state v define B_v(s)=sum_{n>=1, gcd(n,N)=1, ell(n)=v} n^(-s).
Absolute convergence for Re(s)>1 permits regrouping. The meromorphic continuation follows directly from the finite Hurwitz-zeta expression N^(-s) sum_a zeta(s,a/N) over that fiber.
Summing B_v over 27 states produces
Z_N(s)=zeta(s)*(1-7^(-s))*(1-37^(-s))*(1-73^(-s)).
This is Euler-factor removal of the three primes. Therefore
P6 B(s)=Z_N(s)*1/27.
On 0<Re(s)<1, each removed Euler factor is nonzero, so P6 B(s)=0 iff zeta(s)=0.
More generally, the Fourier transform in the arithmetic coordinates gives the 27 cubic Dirichlet L-functions (three independent cubic characters and products). The four original graph eigenspaces group them by character support size: 1,6,12,8.
This is a proved identification of a zeta-zero condition inside the finite prior graph's spectral projection of an analytic Dirichlet vector. The vector is defined using analytic functions; this identification establishes the zero correspondence rather than a new universal zero-location theorem.

## Theorem 3: 369 vector recurrence
Set u=3^(-s) and T=T_3. Since ell(3)=(2,2,0), T^3=I and T has nine disjoint 3-cycles.
Let C be the B-vector restricted to n not divisible by 3.
Every n either belongs to C or is 3*m. The latter membership translates ell(m) by ell(3), giving B=C+uTB, whence
B=(I+uT+u^2 T^2)C/(1-u^3), det(I-uT)=(1-u^3)^9.
Write D_j(s) for the vector with n=j mod 9, j=3,6,0. The sum over these three disjoint classes is the multiples-of-3 vector. The multiples-of-9 vector is obtained by multiplying by 9:
D_3+D_6+D_0=uTB; D_0=u^2 T^2 B.
Apply P6, which commutes with T and satisfies P6 T=P6:
P6(D_3+D_6+D_0)=u Z_N(s)*1/27; P6 D_0=u^2 Z_N(s)*1/27.
At a Riemann zero in the strip this gives exact 3/6 cancellation in the principal projection and extinction of the 9 component. The ratio of the analytic scalar coefficients is u, the same coordinate used in the November SFST manuscript.

## Theorem 4: 3+1 mod-37 branch combines with cubic branch
2 is a primitive root modulo 37 (verified by enumerating powers). Let d(a)=log_2(a) mod 4.
The four-character projector selects ker(d)=H9, order 9, while the local cubic character kernel H12 has order 12. The intersection is {1,10,26}=H3, order 3 (gcd(9,12)=3).
Adjoin d(n mod37) to ell(n). In GF37 the congruence pair modulo 3 and 4 runs through 12 combinations by CRT on the exponent; local factors at 7 and 73 each contribute three. Therefore the combined label map surjects onto (Z/3)^3 x Z/4, with 108 states, 15552/108=144 units each. The joint character projector is the product of the 27-mode and 4-mode projectors, or the average of 108 characters.
Translation by 3 has label (2,2,0,2) of order 6 and hence 18 cycles of length 6. Its principal Dirichlet component is the same Z_N(s).
This joins the previously distinct 27-state spectral branch and four-character mod-37 branch.

## Reproduction
Run: python verify.py (NumPy and mpmath required), then python quartic_extension.py (standard library).
results.json and quartic_results.json are the actual executed outputs; stdout files preserve logs. Exact tests check all 15552 units, integer matrices and cutoff-weighted 369 identities. Numerical controls evaluate the 27 Hurwitz vectors directly at 20 critical-line zero approximations and three control points, with Euler-Maclaurin double precision and independent mpmath principal evaluations; the direct 369 vectors use modulus 9N. These are numerical checks at specified ordinates, separate from the exact identities.
