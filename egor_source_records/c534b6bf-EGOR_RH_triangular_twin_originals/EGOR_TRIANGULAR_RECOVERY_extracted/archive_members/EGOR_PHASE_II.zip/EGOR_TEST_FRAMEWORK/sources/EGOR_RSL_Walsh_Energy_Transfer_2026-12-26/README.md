# EGOR RSL — Triangular weighted energy and Walsh-mode transfer
Source: Master Builder, 2026-12-26 local, message Sentinel_6ebd8c78ba888191ad081e244bae4736. Independent extension of the supplied RSL triangular-energy report; no change to the prior 10-million audit, copied upstream RSL engine, or other source files. The report's recovered-source and training/holdout execution claims are REPORTED here, not independently attributed to this new run. The notation “q=73773=18907” is interpreted from the explicit sector list as q=7*37*73=18907.

## Definitions
T_n=n(n+1)/2. R(x)=sum_{k<=x}(x-k)mu(k).
U(x)=sum_{k<=x,gcd(k,q)=1}(x-k)mu(k). Both vanish for x<1.
D=(1,7,37,259,73,511,2701,18907), in bitmask order.
For d|q, R_d(x)=mu(d)d U(x/d). Set L_p F(x)=p F(x/p); L_d is the product for the primes dividing d.
Let H_{b,j}=(-1)^popcount(b & j). Write W_b(x)=sum_j H_{b,j}R_{d_j}(x). In particular W_0=R. E_b(N)=sum_{N<=n<2N}|W_b(T_n)|^2. Analogously define E_d for R_d.

## Operations and exact transfer theorem (PROVEN)
For real sigma>0 define
  ||F||_sigma^2 = integral_1^infinity |F(x)|^2 x^(-2 sigma-3) dx.
We permit infinite norms and apply inequalities on the finite-norm domains.
By y=x/p and F(y)=0 for y<1,
  ||L_p F||_sigma^2 = p^(-2 sigma)||F||_sigma^2.
Thus L_p is a contraction with norm p^(-sigma). This is a log-scale weighted norm, not the unweighted finite-block Gram norm.

For eps_p=(-1)^(the bit of b associated with p),
  W_b = product_{p|q}(I-eps_p L_p) U.
Each factor has an inverse sum_{a>=0} eps_p^a L_p^a, geometrically convergent in norm when the input has finite norm. Pointwise the sum terminates for fixed x because F vanishes below 1. Applying the inverse to W_b gives U by finite telescoping. Consequently one finite norm implies both finite norms, with
  c_sigma ||U||_sigma <= ||W_b||_sigma <= C_sigma ||U||_sigma,
  c_sigma=product(1-p^(-sigma)), C_sigma=product(1+p^(-sigma)).
This holds for every fixed Walsh mode; no statistical-independence assumption is used. For a fixed sector the norm identity is exact:
  ||R_d||_sigma = d^(-sigma)||U||_sigma.
Hence any one fixed sector, any one fixed Walsh mode, or U has finite weighted norm iff R does at the same sigma. Any two modes' finite norms differ by at most the multiplicative factor C_sigma/c_sigma. As sigma decreases to 1/2 the constants are c≈0.458938628, C≈1.792293009 and C/c≈3.905299970. These limiting constants do not claim endpoint norm finiteness at sigma=1/2.

### Exact integrated energy identity
At each x, Parseval for H H^T=8I gives sum_b |W_b(x)|^2=8 sum_d|R_d(x)|^2. Integrate nonnegative terms and use the dilation identity:
  sum_b ||W_b||_sigma^2 = 8 product_{p|q}(1+p^(-2 sigma)) ||U||_sigma^2.
The equality is valid also in the extended nonnegative reals. At sigma=1/2 the multiplicative factor is 179968/18907, approximately 9.518591; this is an identity of norms, not an assertion that they converge there.

## Triangle sampling theorem (PROVEN)
For F=R, U, a fixed R_d, or any W_b, F is piecewise linear and zero below 1. Its derivative a.e. has absolute value <= floor(x), since in each case it is a sum of at most floor(x) coefficients of magnitude <=1. In particular on T_n<=x<T_(n+1),
  |F(x)-F(T_n)| <= (n+1) T_(n+1) = O(x^(3/2)).
Let JF(x)=F(T_n) on this interval. For sigma>1/2 the difference F-JF has finite weighted norm, because its squared norm is bounded by a constant times integral_1^infinity x^(-2 sigma) dx. Therefore F has finite norm iff JF does.
Also
  integral_{T_n}^{T_(n+1)} x^(-2 sigma-3) dx is comparable to n^(-4 sigma-5)
with constants depending on sigma, uniformly for n>=1. Hence finite norm is equivalent to convergence of sum_n |F(T_n)|^2 n^(-4 sigma-5).
For all sigma>1/2 this is equivalent to the universal dyadic bound
  sum_{N<=n<2N} |F(T_n)|^2 = O_epsilon(N^(7+epsilon)) for every epsilon>0.
Forward: finite weighted sum at sigma=1/2+epsilon/4 bounds each dyadic block by a constant times N^(4 sigma+5)=N^(7+epsilon).
Reverse: choose epsilon<4 sigma-2; the weighted dyadic sum is bounded by a convergent geometric series.
It suffices to check powers of 2 for N; an arbitrary block lies inside at most two consecutive dyadic blocks with comparable size.

## RH equivalence (PROVEN, using the classical RH-equivalent Mertens estimate)
For Re(s)>1, termwise integration of R gives
  integral_1^infinity R(x)x^(-s-2) dx = 1/[s(s+1)zeta(s)].
Indeed integral_k^infinity (x-k)x^(-s-2) dx=k^(-s)/(s(s+1)).
If the weighted norms of R are finite for every sigma>1/2, take 1/2<sigma<Re(s). Cauchy-Schwarz bounds the absolute integral by ||R||_sigma times (integral_1^infinity x^(-1-2(Re(s)-sigma)) dx)^(1/2). The convergence is locally uniform in Re(s)>1/2 (including the holomorphic integral); hence 1/zeta(s) is holomorphic in that open half-plane by meromorphic identity continuation, so zeta has no zeros there. The functional equation gives RH.
Conversely, by the classical equivalence RH => M(x)=O_epsilon(x^(1/2+epsilon)), and R(x)=integral_1^x M(t)dt, RH implies R(x)=O_epsilon(x^(3/2+epsilon)); this gives the requisite norm bounds and triangle energy bound. Combining with the preceding transfer theorem proves:
  RH <=> the N^(7+epsilon) bound for any ONE FIXED sector R_d
     <=> the N^(7+epsilon) bound for any ONE FIXED Walsh mode W_b
     <=> the same bound for all sectors and modes.
This reduces the required verification target from the full eight-channel Gram board to any individually selected channel. It does not prove the universal bound or improve the exponent. Choosing a different channel at every dyadic block is not covered by this assertion. The method generalizes to any fixed finite squarefree q by the same commuting-scale algebra.

## Executed exact computations
C++17 farm.cpp: signed Mobius sieve through T_16383=134209536; 16383 triangular endpoints; 131064 direct-versus-scale sector comparisons; 16383 inverse-U comparisons from 922160 q-smooth scale terms; 18907 direct trial-Mobius reference checks.
Independent standard-library verify.py checks signed CSV, independent direct factor oracle on first 194 triangular endpoints, Hadamard and Gram identities, exact rational norms of 64 seeded compact step functions at sigma=1/2,1,3/2 (192 cases; not tests of the infinite R/U norms). It uses explicit exceptions, not removable assert statements. Normal and optimized Python runs produce byte-identical results.json. Negative control rejected. See execution.txt and timing.txt for actual C++ output and timing (one combined run, not a benchmark approval). results.json contains all Gram matrices, exact Walsh energies, rational normalized energies, ranks, and strict monotonicity counterexamples.
The strict test E_0(2N)<=128E_0(N) fails at starting N=2,512,2048 (also at the degenerate N=1 where E_0(1)=0). Such candidate failures are not contradictions of RH or attributed claims by the user.
The universal RH-equivalent bound is OPEN. No external engine installation, RSL training approval, or self-modification is claimed.

## Reproducibility
g++ -O3 -std=c++17 farm.cpp -o farm
./farm 16383
python3 verify.py > results.json
python3 -O verify.py > optimized.json
cmp results.json optimized.json
Dependencies: C++17 compiler, Python 3.10+ standard library. C++ sieve requires approximately 200 MB memory or more including query storage. CSVs contain exact signed integers. Original files not modified.
