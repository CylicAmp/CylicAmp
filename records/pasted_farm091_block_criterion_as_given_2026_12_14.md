# FARM 091 -- as given, 2026-12-14

Pasted in the owner's message, 2026-12-14; computed in FARM, the owner's tool. Kept word for word below. The files it names (FARM 090 HARVEST.md,
results.json, SHA256SUMS.txt; block_audit.cpp, verify_results.py, results.csv) did not come with the message. Audit:
`math/theorems/pasted_farm091_block_criterion_audit_2026_12_14.py`.

---

FARM 091 — contraction falsification and aligned block criterion
Source: FARM 090/HARVEST.md, results.json and SHA256SUMS.txt; the three listed files passed SHA-256 verification. Original sources unchanged. The original RSL engine is not supplied; this is an independent implementation of its evidence discipline. No RH proof or originality claim.
Executed
C++17 linear sieve computes a3 by its multiplicative valuation rule, and independently computes mu for cube convolution. All 43,046,721 coefficients agree. The recurrence when p divides n is a(np)=0 if v_p(n)=1, and a(np)=a(n/p^2) if v_p(n)>=2. Otherwise a(np)=-a(n). Cube convolution uses signed 16-bit intermediates; at most floor(N^(1/3))=350 terms contribute to any coefficient. The run uses signed 64-bit prefix and energy accumulators; reported energies are within range. Python verification matches all seven FARM 090 checkpoints, checks the nine-child offsets and parent energy, and checks block-square totals at scales 0,7,8. The scales are computed directly during the C++ scan, not all independently replayed. The CSV uses tagged rows: prefix=(r,N,S,V,V_filtered,max_prefix); child=(i,L,T,U,V,C); scale=(r,L,sum T^2,max |T|,0,0); counts=(0,N,negative,zero,positive,0).
At N=9^8=43,046,721: S=-913; V=48,103,850,629,684; W=0.025959701313070887, up 62.64786686060219 percent from level 7. Thus monotone W is false; the weaker RH-equivalent subexponential bound remains open. The nine child local energies sum to 105,392,899,408,103, cross term -86,065,403,912,368 and squared-offset term 28,776,355,133,949. Their sum is V. Cancellation is real but not a universal bound.
Proposed aligned block theorem (proved here, novelty unassessed)
Let N=9^R, R>=1, L=9^r for 0<=r<=R. For 0<=j<N/L set T_{r,j}=sum_{jL<n<=(j+1)L} a3(n). Define E_r(N)=L sum_j T_{r,j}^2 and D_R=max_r E_r(N)/N^2. Then RH iff D_R=O_epsilon(9^(epsilon R)) for every epsilon>0.
Necessity: RH implies |S3(x)|=O_delta(x^(1/2+delta)), so each T_{r,j}=S3((j+1)L)-S3(jL) has square O_delta(N^(1+2delta)), uniformly in r,j. Multiplying by L and summing N/L blocks gives E_r=O_delta(N^(2+2delta)).
Sufficiency: every prefix [1,n], 0<=n<N, has a canonical decomposition into at most 8R disjoint aligned base-nine blocks, at most 8 at any scale. Cauchy-Schwarz bounds its squared sum by 8R times the sum of their squared totals. Each block of length L at scale r<R can occur only when n lies in the same length-9L parent after that block, hence at most 8L different n. Summing all prefixes and including n=N separately gives V(N)<=E_R(N)+64R sum_{r<R} E_r(N)<=(1+64R^2)N^2 D_R. The polynomial factor in R is absorbed by arbitrarily small positive exponent loss. Monotonicity of V extends this bound to all N between powers of 9. FARM 089's Mellin argument then yields RH.
Correlation identity: E_r/L = sum_{n<=N} a3(n)^2 + 2 sum_{h=1}^{L-1} sum_{n,n+h in same aligned L-block} a3(n)a3(n+h). This is obtained by expanding each T^2. The remaining gate is a uniform upper bound on these signed correlations (or directly on E_r), not just counts or one prefix. A sufficient stronger target is sum_j T_{r,j}^2 <= C_epsilon N^(1+epsilon) uniformly in r, which is not established and is not claimed necessary for RH. At N=9^8 the maximum normalized E_r is 0.04832006445585794 at r=7.
Reproduction
g++ -O3 -std=c++17 block_audit.cpp -o block_audit && ./block_audit > results.csv && python3 verify_results.py. The source fixes N=9^8; do not increase without revisiting memory, integer limits and runtime. No asymptotic assertion is inferred from finite tests.
