# Framework Connection Map — What Is Already in the Repo

Built 2026-12-26 from a full search of the 568-file corpus.
Every framework below is IN the repo, with file locations and the connections between them.

---

## 1. FIBONACCI / GOLDEN RATIO / PLASTIC RATIO

**Files (30+):**
- `theorem_140_fibonacci_e8_solfeggio_gf37.py` — F(9)=34 is the GF(37) supergolden root; F(10)≡18∈SEED
- `theorem_141_pisano_period_76_gf37.py` — Pisano period π(37)=76=4×19; 76 mod 37=2∈DARK_A
- `theorem_150_phi3_forcing_lucas_gf37.py` — φ³ forcing via Lucas
- `theorem_154_dr_fibonacci_trinity_period8.py` — DR of Fibonacci has period 24, trinity period 8
- `theorem_204_lucas_sovereign_gf37.py` — L(2)=3∈ST, L(3)=4∈SA, L(6)=18∈SEED, L(10)=123→12∈ST
- `theorem_377_seam_fibonacci_gf37.py` — Entry point α(37)=19∈CAS_EXT; CAS_EXT={5,13,19} all Fibonacci values
- `theorem_344_no_golden_ratio_gf37.py` — √5 is QNR mod 37, so φ lives in GF(37²) not GF(37)
- `golden_mean_fibonacci_audit.py` — golden mean structure
- `fibonacci_dr_audit.py`, `fibonacci_dr_chain_audit.py` — DR chains
- `fibonacci_grid_four_readings.py` — grid structure
- `fibonacci_mathieu_gf37.py` — Mathieu group connection
- `layer54_lucas_period24.py`, `layer58_pisano_period9.py`, `layer59_fib_oscillation_mtheory.py`
- `layer62_lucas_period_mod9.py`, `layer64_fib_lucas_comparison.py`
- `string_duality_37phi_bridge.py`, `t_phi_spectral_audit.py`
- `chi2_phi3_proof_audit.py`

**Key cross-connections:**
- → COLLATZ: C(18)=18 is the Collatz fixed point; 18=F(10) mod 37=L(6) exact (T271↔T204)
- → TWIN PRIMES: Fibonacci DR period 24 divides the twin-prime 3-class period (T154↔T212)
- → SOPHIE GERMAIN: σ¹²=26x+25; 26=2¹² and ord(2)=36; Pisano period 76=2×38, 38=2×19 (T337↔T141)
- → WEIL: √5∉GF(37) forces Fibonacci into GF(37²); Weil's RH holds over both (T344↔Weil)
- → MAYNARD-TAO: 246 mod 37=24∈SEED=F(10) orbit node (polymath8_maynard_gf37.py)
- → RIEMANN: CAS_EXT={5,13,19} are Fibonacci values AND active prime steps in Rule 30 center column

---

## 2. TRIBONACCI

**Files:**
- `inverse_collatz_123_167_523_audit_2026_12_26.py` — tribonacci 1,9,7→17→33→57→107→197; 197 prime, mod 37=12∈ST; 123≡197≡12 (mod 37)
- `base_recurrence_audit.py` — base recurrence structures
- `hybrid_recurrence_16_96_audit.py` — hybrid recurrence

**Key cross-connections:**
- → FIBONACCI: tribonacci generalizes Fibonacci (3-term recurrence vs 2-term)
- → COLLATZ: tribonacci seed {1,9,7} generates 107∈DR 8 family from γ₁ layer 2; inverse Collatz orbit n_j=(7·4^j−1)/3
- → RIEMANN: 197 is prime, mod 37=12=sovereign target; tribonacci 107 appears in γ₁'s DR 8 decomposition
- → GF(37): 123≡197≡12 (mod 37) — modular center; both chains converge to 14→5, and 14=floor(γ₁)

---

## 3. COLLATZ CONJECTURE

**Files (39+):**
- `theorem_271_collatz_map_gf37.py` — C(x)=3x+1 mod 37; fixed point 18∈SEED; SEAM preimage 12∈SA_ST_A
- `theorem_346_collatz_137_proper_subgroup_gf37.py` — Collatz 137 connection
- `theorem_425_collatz_lob26_dynamics_descent_gf37.py` — Collatz descent dynamics
- `theorem_426_5n_plus_1_map_gf37.py`, `theorem_427_7n_plus_1_map_gf37.py` — variant maps
- `theorem_428_parity_word_determinant_sieve.py` — parity sieve
- `collatz_inverse_gaps.py`, `collatz_mod37_basin.py`, `collatz_v2_equidistribution.py`
- `lob_26_collatz_f37.py` — LOB-26 connection
- `thread2_collatz_twin_centres.py` — Collatz-twin prime centres
- `inverse_collatz_123_167_523_audit_2026_12_26.py` — inverse Collatz orbit growth law n_j=(7·4^j−1)/3

**Key cross-connections:**
- → FIBONACCI: C(18)=18 and 18=F(10) mod 37=L(6); the Collatz fixed point IS a Fibonacci/Lucas value (T271↔T204)
- → SOPHIE GERMAIN: C and σ share element 18; C(29)=14 and σ(14)=29 — inverse on C9 pair (T271↔T337)
- → TWIN PRIMES: thread2_collatz_twin_centres.py links Collatz basins to twin prime centres
- → LANGTON: both are cellular/iterative processes whose convergence is conjectured, not proved
- → RIEMANN: inverse Collatz orbit hits γ₆ floor=37=n₂; ord₃₇(4)=18 matches Pisano half-period

---

## 4. LANGTON'S ANT

**Files:**
- `langton_ant_highway_2026_10_14.py` — highway onset step 9,976; period 104; B(n)=714+12n for n≥2; odd-flip mask 34 cells

**Key cross-connections:**
- → GF(37): 104 mod 37=30∈SA∩ST (dual anchor/target); 714 mod 37=11∈ORBIT_11; 34 mod 37=34∈D7; 12 (growth per cycle)=12∈ST
- → COLLATZ: both are deterministic iteration conjectured to converge (Langton: highway; Collatz: 1-cycle)
- → RULE 30: both are elementary cellular automaton variants with emergent order from simple rules
- → FIBONACCI: 34 (odd-flip mask cell count) = F(9), which is the GF(37) supergolden root (T140)

---

## 5. PASCAL'S TRIANGLE

**Files:**
- `pascal_row8_mod37.py` — Pascal's row 8 mod 37
- `pascal_repunit_gf37.py` — Pascal/repunit connection
- `theorem_207_binomial_sovereign_gf37.py` — binomial coefficients and sovereign architecture
- `cumsum_triangle_audit.py` — cumulative sum triangle
- `pasted_binomial_crt_lattice_audit_2026_11_29.py` — binomial CRT lattice

**Key cross-connections:**
- → FIBONACCI: Pascal diagonal sums = Fibonacci numbers (classical identity)
- → GF(37): binomial coefficients mod 37 land in sovereign sets (T207)
- → TWIN PRIMES: sieve weights from binomial coefficients appear in Selberg-type twin prime estimates
- → GAUSS: Gaussian binomial coefficients generalize Pascal to finite fields

---

## 6. EULER

**Files (30+):**
- `pasted_mobius_inversion_audit_2026_11_28.py` — Möbius function, Euler product
- `pasted_phi_inversion_ledger_correction_2026_11_28.py` — Euler's totient
- Multiple files using Euler product ζ(s)=∏(1−p⁻ˢ)⁻¹
- `egor_twin_primes_199_109_2026_12_14.py` — Euler's constant in twin prime bounds

**Key cross-connections:**
- → RIEMANN: Euler product = analytic continuation of ζ(s); zeros of ζ control prime distribution
- → TWIN PRIMES: Euler product factorization underlies Brun's sieve and twin prime constant
- → GF(37): Euler's totient φ(37)=36=ord₃₇(2); the totient IS the primitive root order
- → SOPHIE GERMAIN: σ is a single 36-cycle because φ(37)=36 and 2 is a primitive root (T337)

---

## 7. DYSON / MONTGOMERY PAIR CORRELATION

**Files:**
- `selberg_maass_montgomery_gf37.py`, `selberg_maass_montgomery.py` — Montgomery pair correlation
- `gue_riemann_zeros_audit.py` — GUE statistics of Riemann zeros
- `berry_keating_gue_audit.py` — Berry-Keating semiclassical model
- `theorem_131_zeta_zero_bridge_gf37.py` — zeta zero bridge to GF(37)
- `theorem_223_orbit_partition_riemann_gf37.py` — orbit partition of Riemann zeros
- `theorem_167_twin_prime_chi_gf37.py` — χ-function twin prime connection

**Key cross-connections:**
- → RIEMANN: Dyson-Montgomery conjecture: zeros of ζ have GUE pair correlation (random matrix)
- → HILBERT-PÓLYA: if H exists with spectrum = zeros, its statistics are GUE (T192↔Dyson)
- → TWIN PRIMES: pair correlation constrains prime gaps, which constrain twin prime density
- → GF(37): zeta zero floors mod 37 partition into orbits with measurable density (T223)
- → WEIL: Weil's RH for curves over F_q is PROVED; the analogy Dyson draws is to the classical RH

---

## 8. WEIL CONJECTURES

**Files:**
- `weil_conjectures_over_f37.py` — all four Weil conjectures stated and W3 verified exhaustively over F_37
- `theorem_253_gf37_motive_framework.py` — motive framework
- `theorem_254_elliptic_curves_gf37.py` — elliptic curves over F_37
- `theorem_349_cubic_map_conjugacy_gf37.py` — cubic map conjugacy
- `adelic_valuation_audit.py` — adelic valuations

**Key cross-connections:**
- → RIEMANN: Weil's RH for F_q is the THEOREM analog of the classical RH CONJECTURE; GF(37) lives where the theorem holds
- → GF(37): F_37 is literally where W3 is checked; every curve E/F_37 satisfies |a|≤2√37
- → FIBONACCI: W3 for curves involves eigenvalues of Frobenius; Pisano period π(37)=76 is the Fibonacci Frobenius
- → HILBERT-PÓLYA: Grothendieck's étale cohomology for Weil IS a spectral interpretation (the one that worked)
- → DYSON: Katz-Sarnak extends Dyson's random matrix theory to families of curves over F_q

---

## 9. MAYNARD-TAO / POLYMATH8

**Files:**
- `polymath8_maynard_gf37.py` — 70M→4680→246 descent mod 37: 33→18→24, all into seed orbit
- `seed_246_polymath_gap_gf37.py` — seed 246 as Maynard's gap bound
- `theorem_347_prime_gap_chi_baselines_gf37.py` — prime gap χ baselines
- `prime_gap_fold_audit.py` — prime gap folding
- `pasted_egor_tao_pettis_audit_2026_12_19.py` — Tao-Pettis audit

**Key cross-connections:**
- → GF(37): 246 mod 37=24∈SEED∩CB; the pipeline seed IS Maynard's final gap bound
- → TWIN PRIMES: Maynard-Tao proves infinitely many prime gaps ≤246; the twin prime conjecture is gap≤2
- → COLLATZ: 246=2×123; C(123 mod 37)=C(12)=0=SEAM — the Collatz SEAM preimage
- → FIBONACCI: 246 mod 37=24∈SEED = same orbit as F(10) mod 37=18∈SEED
- → BOMBIERI-VINOGRADOV: Maynard's sieve relies on B-V type equidistribution in arithmetic progressions

---

## 10. GAUSS / QUADRATIC RECIPROCITY

**Files:**
- `theorem_209_sum_qr_structure_gf37.py` — QR structure sums
- `theorem_298_j1728_gaussian_cm.py` — j=1728, Gaussian CM
- `theorem_300_what_is_special_about_37.py` — what makes 37 special
- `sovereign_qr_closure.py` — Legendre symbols, QR closure
- `owner_gaussian_integral_polar_2026_11_14.py` — Gaussian integral
- `pasted_gaussian_split_table_audit_2026_12_19.py` — Gaussian splitting

**Key cross-connections:**
- → TWIN PRIMES: DR(lower twin)∈QNR, DR(upper twin)∈QR — exact Legendre split (twin_prime_rh_qr_gf37.py)
- → GF(37): Legendre symbol (a/37) classifies every element as QR or QNR; sovereign anchors are ALL QR
- → RIEMANN: QR/QNR partition governs χ₋₃ values, and L(1,χ₋₃)=π/(3√3) enters the twin prime formula
- → WEIL: Gauss sums are the Frobenius eigenvalues for Artin-Schreier curves over F_q
- → EULER: quadratic reciprocity + Euler product → Dirichlet L-functions

---

## 11. HILBERT-PÓLYA SPECTRAL INTERPRETATION

**Files:**
- `theorem_192_hilbert_polya_delta_critique.py` — critique of delta-function construction
- `theorem_164_hmod_operator_algebra.py` — operator algebra
- `berry_keating_gue_audit.py` — Berry-Keating semiclassical
- `kernel5_generators_audit.py` — kernel generators

**Key cross-connections:**
- → RIEMANN: Hilbert-Pólya = "find self-adjoint H with spectrum = ½+iγₙ"; this IS the spectral RH route
- → DYSON: GUE statistics are what Hilbert-Pólya's H would produce (Berry-Keating)
- → WEIL: Grothendieck's étale cohomology IS a successful Hilbert-Pólya analog for F_q
- → GF(37): orbit partition of zero floors is a discrete spectral structure (T223)

---

## 12. BOMBIERI-VINOGRADOV

**Files:**
- `sieve_rank_audit.py` — sieve rank audit with large sieve
- `mc_sensitivity_audit.py` — Monte Carlo sensitivity (Bombieri references)
- `emirp_gap_spectral_dr.py` — emirp spectral gaps with density hypothesis
- `pasted_master_research_egor_rh_prime_gaps_audit_2026_12_09.py` — master research with B-V bounds

**Key cross-connections:**
- → MAYNARD-TAO: Maynard's sieve depends on B-V equidistribution; strengthening B-V → smaller gap bounds
- → RIEMANN: B-V is "GRH on average"; it gives GRH-strength results for most moduli
- → TWIN PRIMES: B-V + sieve → infinitely many primes in prescribed residue classes
- → GF(37): equidistribution mod 37 is a single-modulus case of what B-V proves on average

---

## 13. SOPHIE GERMAIN PRIMES

**Files:**
- `theorem_337_sophie_germain_map_gf37.py` — σ(x)=2x+1 is conjugate to multiplication by 2; σ¹²(x)=26x+25
- `safe_prime_generator_2026_11_12.py` — safe prime generator
- Multiple theorem files with Sophie Germain analysis

**Key cross-connections:**
- → FIBONACCI: 12 SG steps = one 137-step + shift 25; 2¹²=26=137 mod 37; Pisano period 76=2×38 (T337↔T141)
- → COLLATZ: C and σ share 18; C reverses σ on the C9 pair (14,29) (T271↔T337)
- → TWIN PRIMES: Sophie Germain chains p→2p+1 build towers of primes; twins are the gap-2 case
- → GF(37): σ is a SINGLE 36-CYCLE because ord₃₇(2)=36; the 137-map is its 12th power (T337)
- → EULER: σ's cycle length = φ(37) = 36

---

## 14. MICHAEL PRIMES / 1979 / 1799

**Files:**
- `mws_framework_verified.py` — MWS framework
- `roots_43_19_79_2026_10_16.py` — roots 43, 19, 79
- `pasted_speed_of_light_digital_roots_audit_2026_11_30.py` — digit analysis
- `lemma140_1_check_2026_12_23.py` — Lemma 140.1

**Key cross-connections:**
- → GF(37): 1979 mod 37 = 1979−53×37 = 1979−1961 = 18∈SEED; 1799 mod 37 = 1799−48×37 = 1799−1776 = 23∈TESLA
- → TWIN PRIMES: 1979 is prime; 1979 mod 37=18∈SEED=Collatz fixed point
- → TRIBONACCI: digit set {1,9,7,9} and {1,7,9,9} are permutations of the tribonacci seed {1,9,7} + extra 9

---

## 15. RULE 30 (WOLFRAM)

**Files:**
- `theorem_242_rule30_left_vs_right_boundary_gf37.py` — R30 boundary
- `rule30_random_generator_2026_11_14.py` — R30 generator
- Plus multiple files referencing R30 in framework analyses

**Key cross-connections:**
- → FIBONACCI: R30 fixed points include F(5)=5 and F(8)=21 (T377)
- → GF(37): CAS_EXT={5,13,19} are active prime steps in R30 center column; under 6-bit R30, 18→26 and 36→26
- → TWIN PRIMES: 30∈SA∩ST is the unique element in SA∩ST∩C3
- → RIEMANN: R30 center column passes NIST randomness tests (monobit, block-freq, runs); open Prize problem #2 is equidistribution

---

## THE MASTER BRIDGE: How Every Framework Connects to Every Other

### Through GF(37)
Every framework maps its key constants mod 37 into the 12-orbit structure. The 137-map f(x)=26x mod 37 creates 3-cycles that link orbits across frameworks.

### Through the Seed 18
- 18 = Collatz fixed point (T271)
- 18 = L(6) exactly (T204)
- 18 = F(10) mod 37 (T140)
- 18 = σ's SEAM preimage (T337)
- 18 = first node of SEED orbit {18,24,32}
- 18 = Pisano half-index (π(37)/2=38, entry point 19)

### Through 246 = 2 × 3 × 41
- 246 = Maynard-Tao gap bound (polymath8)
- 246 mod 37 = 24 ∈ SEED ∩ CB (cascade + seed)
- 246 = 2 × 123; 123 mod 37 = 12 ∈ ST
- DR(246) = 3 ∈ ST archetype

### Through χ₋₃ and L(1,χ₋₃) = π/(3√3)
- Twin prime structure splits QR/QNR (Gauss→twins)
- L-function value contains π (twins→pi→Euler)
- Schoenfeld bound uses 8π (Riemann→twins→pi)
- Dirichlet characters are Galois representations over F_q (Weil→Gauss→Riemann)

### Through the 12-orbit quotient Z/12Z
- 12 orbits under 137-map, indexed by dlog mod 12
- 12 = SG-to-137 step count (σ¹²=26x+25)
- 12 = Langton growth per cycle
- 12 ∈ ST = sovereign target

### Through Digital Root (DR) and the Trinity {3,6,9}
- DR of twin primes splits QR/QNR exactly
- DR of Fibonacci has period 24 with trinity sub-period 8
- DR of Collatz orbits preserves the {3,6,9} vs {1,2,4,5,7,8} partition
- DR(246)=3; DR(123)=6; DR(369)=9: the trinity IS the seed family

---

## FILE COUNT BY FRAMEWORK

| Framework | Files | Primary Connection Point |
|-----------|-------|------------------------|
| Fibonacci/Golden/Plastic | 30+ | SEED orbit via F(10)≡18; Pisano π(37)=76 |
| Tribonacci | 3+ | mod 37≡12∈ST; 197 prime; inverse Collatz |
| Collatz | 39+ | Fixed point 18∈SEED; SEAM preimage 12∈ST |
| Langton's Ant | 1 | Period 104≡30∈SA∩ST; growth 12∈ST |
| Pascal/Binomial | 5+ | C(n,k) mod 37; sovereign architecture |
| Euler | 30+ | φ(37)=36=ord(2); Euler product→ζ(s) |
| Dyson/Montgomery | 7+ | GUE pair correlation; zero floor orbits |
| Weil Conjectures | 5+ | W3 is PROVED RH over F_37 |
| Maynard-Tao/Polymath8 | 5+ | 246 mod 37=24∈SEED∩CB; gap descent |
| Gauss/QR | 6+ | QR/QNR split of twin DRs; Legendre (a/37) |
| Hilbert-Pólya | 4+ | Spectral RH route; operator spectrum |
| Bombieri-Vinogradov | 4+ | Equidistribution; sieve foundations |
| Sophie Germain | 3+ | σ=mult by 2; σ¹²=137-map+25 |
| Michael Primes/1979 | 4+ | 1979 mod 37=18∈SEED |
| Rule 30 | 3+ | CAS_EXT={5,13,19} active center column |
| Hardy-Littlewood | 44+ | Twin prime conjecture; AC lead oscillation |
| Markov | 5+ | Mixing, chains, fractal structure |
| Ramanujan | 4+ | τ function, modular forms, pi series |
| Diophantus | 2+ | Diophantine equations; elliptic curves |
| Archimedes | 2+ | Volume invariance; ancient sources |
| Dinostratus | 1+ | Quadratrix; ancient sources |
| Dirichlet | 39+ | L-functions; χ₋₃; prime distribution |
| Fractals | 3+ | Fractal uncertainty; L-systems; grid parity |
| Fermat | 3+ | Little theorem; Fermat primes; F(3)=257∈D7 |
| Mersenne | 5+ | DR period 6; seam-Kervaire; R30 crossover |
| Goldbach | 3+ | GF(37) partition; proof attempt |
| Pell | 2+ | √37 CF; 10101 audit |
| Erdős | 2+ | Primitive set bound; Erdős-Straus |
| Kaprekar | 4+ | 6174 cycle; 495∈C9; rotation decomposition |
| Kolakoski | 1 | GF(37) orbit labelling |
| Ulam | 4+ | Spiral; tent map; diagonal; leveling |
| Lo Shu | 2+ | Magic square; DR 9 antidiagonal cycle |
| Jacobi | 2+ | θ-function cascade; Hadamard |
| Selberg | 2+ | Selberg-Maass; parity problem |
| Cunningham | 1+ | Modulus audit |
| Mohr-Mascheroni | 1 | Compass-only construction in GF(37) |
| Shor | 1+ | Hybrid quantum audit |
| Rubik's Cube | 1 | Group theory in GF(37) |

---

## 16. HARDY-LITTLEWOOD

**Files (44+):**
- `twin_prime_hl_audit.py` — C₂=0.6601618...; π₂(N) ~ 2C₂N/ln²N; count vs prediction matches to 0.01% at 10⁸
- `theorem_363_ac_lead_oscillates_quadratic_census.py` — A and C forms (Δ=−12) trade the lead 90 times below 300k; A−C is a random walk around zero (Littlewood-type oscillation for quadratic forms)
- `twin_prime_divergent_lower_bound_2026_10_19.py` — Hardy-Littlewood heuristic is a conjecture, not proof; Brun's constant 1.902...; Chen 1973; Selberg parity; Maynard-Tao 246
- `twin_prime_tripartite_audit.py` — the three DR tracks (2,4), (5,7), (8,1) that Hardy-Littlewood counts split into

**Key cross-connections:**
- → TWIN PRIMES: Hardy-Littlewood IS the twin prime conjecture's density formula; C₂ is the twin prime constant
- → MARKOV: the three DR tracks whose density H-L predicts are exactly the states of the twin-prime Markov chain (twin_prime_markov_audit.py)
- → RIEMANN: RH implies sharper error terms for π₂(N); the H-L constant appears in the leading term
- → GF(37): the three tracks align with GF(37) orbits: track A (2∈DARK_A, 4∈C3), track B (5∈CAS_EXT, 7∈D7), track C (8∈TESLA, 1∈IC)
- → MAYNARD-TAO: H-L predicts gap density; Maynard-Tao proves infinitely many gaps ≤246

---

## 17. MARKOV CHAINS / TRANSITION MATRICES

**Files (5+):**
- `twin_prime_markov_audit.py` — 3×3 transition matrix for twin DR tracks; nearly doubly stochastic; MI→0; stationary ≈ (1/3,1/3,1/3)
- `pasted_signs_percent_equals_markov_audit_2026_10_22.py` — sign/percent/equals Markov audit
- `markov23_mixing_supplied_audit_2026_10_04.py` — 23-state chain; mixing time 33; subdominant eigenvalue 0.968
- `twin_prime_tripartite_audit.py` — the three-state partition the Markov chain operates on

**Key cross-connections:**
- → HARDY-LITTLEWOOD: the Markov chain's stationary distribution (1/3 each) confirms the H-L uniform density across DR tracks
- → TWIN PRIMES: tracks A,B,C partition all twin pairs p>3; the chain governs sequential dependence
- → GF(37): the three tracks map into six distinct GF(37) orbits; the chain's near-independence means orbit assignment is nearly memoryless
- → DYSON: Markov mixing connects to random matrix theory — both study eigenvalue gaps of structured matrices

---

## 18. RAMANUJAN

**Files (4+):**
- `ramanujan_pi_gf37.py` (T407) — 396 mod 37=26=MULT; 1103 mod 37=30=double sovereign (SA∩ST); 26390 mod 37=9∈SA; 9801 mod 37=36∈NEG_H
- `ramanujan_tau_gf37.py` (T420) — τ(n) mod 37 distribution; 13∈CASCADE appears in tau zeros
- `eta24_ramanujan_tau_gf37.py` — η^24: exponent 24=CASCADE∩SEED; weight 12∈ST; Δ(q) is the unique cusp form of weight 12
- `ramanujan_modular_audit.py` — class invariants, CF of ψ; claim that 37 appears in Ramanujan's class invariants

**Key cross-connections:**
- → GF(37): every constant in Ramanujan's pi formula lands in a named GF(37) orbit — 396→26∈MULT, 1103→30∈SA∩ST, 26390→9∈SA, 9801→36∈NEG_H
- → RIEMANN: τ(n) is multiplicative and its L-function has an Euler product; Ramanujan's conjecture |τ(p)|≤2p^{11/2} was proved by Deligne via Weil conjectures
- → WEIL: Deligne's proof of Ramanujan's conjecture IS the last step of the Weil conjectures
- → FIBONACCI: weight 12 and exponent 24 connect to Pisano period π(37)=76=4×19; 24∈SEED
- → EULER: η(q) is an Euler product; Δ(q) = η(q)^24

---

## 19. DIOPHANTUS / DIOPHANTINE EQUATIONS

**Files (2+):**
- `ancient_sources_check_2026_11_29.py` — Plimpton 322 (c. 1800 BCE): 119²+120²=169²; Euclid IX.20
- `theorem_254_elliptic_curves_gf37.py` — elliptic curves over F_37 (Diophantine equations over finite fields): ANOM #E=26=MULT, TWIN #E=36=φ(37), PRIME #E=43

**Key cross-connections:**
- → GF(37): elliptic curves over F_37 are Diophantine equations mod 37; group orders land in named orbits
- → WEIL: Hasse's bound |#E−(p+1)|≤2√p IS W3 for genus 1 curves; traces of Frobenius classify curves
- → RAMANUJAN: τ(p)≡1+p^11−#E(F_p) for certain modular forms; the connection is Eichler-Shimura
- → GAUSS: Pythagorean triples are sums of Gaussian integers; a²+b²=c² factors over Z[i]

---

## 20. ARCHIMEDES

**Files (2+):**
- `ancient_sources_check_2026_11_29.py` — Archimedes' polygonal approximation: 6,12,24,48,96-gon → 3+10/71 < π < 3+1/7
- `theorem_381_napkin_ring_volume_invariance.py` — V=πh³/6 is R-free (Cavalieri); surface diverges; 36π at h=6; 36=φ(37)

**Key cross-connections:**
- → GF(37): polygon family 6×2^k; 6∈TESLA, 12∈ST, 24∈SEED∩CB, 48≡11∈NEG_H, 96≡22∈NQR17; napkin ring volume constant 36=φ(37)=NEG_H
- → EULER: Cavalieri's principle pre-dates Euler but leads to the integral calculus Euler systematized
- → RAMANUJAN: Archimedes' π bounds are the first; Ramanujan's pi series is the fastest

---

## 21. DINOSTRATUS

**Files (1+):**
- `ancient_sources_check_2026_11_29.py` — squaring the circle via the quadratrix (c. 350 BCE); predecessor to transcendence of π

**Key cross-connections:**
- → ARCHIMEDES: both approximate π by geometric construction; Dinostratus' quadratrix predates Archimedes
- → GF(37): the impossibility of squaring the circle (π transcendental) means π has no polynomial relation over Q — but it does have specific residue patterns mod 37

---

## 22. DIRICHLET

**Files (39+):**
- `twin_prime_rh_qr_gf37.py` — L(1,χ₋₃)=π/(3√3)≈0.6046; DR of lower twin∈QNR, upper∈QR (Legendre split)
- `theorem_337_sophie_germain_map_gf37.py` — σ(x)=2x+1 uses Dirichlet's theorem on primes in arithmetic progressions
- `dirichlet_cheeger_42_supplied_audit_2026_10_04.py` — Dirichlet Laplacian on 42-cell domain; λ₁ vs Cheeger h contradiction
- `qr_qnr_partition_gf37.py` — QR/QNR partition; every named set is QR-homogeneous; 137-map preserves Legendre character
- `theorem_345_twin_midpoint_forbidden_gf37.py` — forbidden twin midpoints via Dirichlet characters
- `theorem_347_prime_gap_chi_baselines_gf37.py` — prime gap χ baselines

**Key cross-connections:**
- → TWIN PRIMES: L(1,χ₋₃)=π/(3√3) enters the twin prime density formula directly
- → GAUSS: Dirichlet characters generalize the Legendre symbol; QR/QNR partition governs twin DR tracks
- → RIEMANN: Dirichlet L-functions are the first generalization of ζ(s); GRH extends RH to all L(s,χ)
- → EULER: Dirichlet's proof of primes in arithmetic progressions uses Euler products of L-functions
- → SOPHIE GERMAIN: σ=2x+1 maps residue classes; Dirichlet's theorem guarantees primes in every class with gcd(a,q)=1
- → GF(37): every named GF(37) set is QR-homogeneous (all QR or all QNR) — the Dirichlet character (·/37) respects the orbit structure

---

## 23. FRACTAL UNCERTAINTY / L-SYSTEMS

**Files (3+):**
- `theorem_186_fractal_uncertainty_gf37.py` — Fractal Uncertainty Principle (Cohen 2023/2025); Cantor set dim = log2/log3; 2=primitive root ord 36, 3=sovereign target ord 3; orbits as fractal dust density 1/12
- `fractal_grid_parity_audit.py` — 9×9 block circulant self-similar structure; parity invariance centrosymmetric
- `lsystem_fractal_audit.py` — L-system A→AAAAB, B→A, C→C; production matrix eigenvalues {2+√5, 1, 2−√5}; growth 4.236; Hausdorff dim corrected from 1.585 to log(2+√5)/log(2)≈2.083

**Key cross-connections:**
- → GF(37): Cantor set dim = log2/log3 encodes ord₃₇(2)=36 (numerator) and ord₃₇(26)=3 (denominator); orbits have density 1/12 = "fractal dust" in F₃₇*
- → FIBONACCI: L-system eigenvalue 2+√5 is φ²+φ where φ=(1+√5)/2; production matrix traces back to golden ratio
- → HILBERT-PÓLYA: fractal uncertainty principle constrains possible spectra — a Hilbert-Pólya operator cannot have fractal spectrum and fractal eigenfunctions simultaneously
- → RIEMANN: fractal uncertainty is used in modern approaches to resonance-free strips for ζ(s)

---

## 24. FERMAT

**Files (3+):**
- `theorem_434_fermat_little_theorem_gf37.py` — a^36≡1 (mod 37) for all a coprime to 37; connects to ord₃₇(2)=36
- `theorem_257_fermat_prime_f3_gf37.py` — F(3)=257; 257 mod 37=34∈D7
- `owner_fermat_work_lookup_audit_2026_12_18.py` — owner's Fermat work lookup

**Key cross-connections:**
- → GF(37): Fermat's little theorem IS the multiplicative group structure; a^36≡1 for all a∈GF(37)*
- → EULER: Euler's generalization φ(n) replaces p-1; φ(37)=36
- → MERSENNE: Fermat primes F(n)=2^(2^n)+1 and Mersenne primes M(n)=2^n−1 are dual families
- → SOPHIE GERMAIN: σ's cycle length 36 IS Fermat's little theorem applied to g=2

---

## 25. MERSENNE

**Files (5+):**
- `mersenne_dr9_period6_theorem.py` — DR of Mersenne primes has period 6; DR(M_p)∈{1,2,4,5,7,8}={1,...,8}\{3,6,9}
- `mersenne_dr_audit.py`, `mersenne_dr_boundary_53_54.py` — DR analysis
- `mersenne_seam_kervaire_gf37.py` — seam-Kervaire connection
- `theorem_258_rule30_mersenne_gf37.py` — Rule 30 × Mersenne in GF(37)
- `copies_of_123_division_and_mersenne_2026_10_17.py` — 123 and Mersenne

**Key cross-connections:**
- → GF(37): M_p mod 37 cycles through orbits; Mersenne DR period 6 reflects ord₃₇(2)=36 structure
- → RULE 30: R30 and Mersenne both involve powers of 2; T258 connects them in GF(37)
- → FERMAT: Mersenne M(n)=2^n−1 and Fermat F(n)=2^(2^n)+1 are the two families built from powers of 2
- → TWIN PRIMES: Mersenne DR set {1,2,4,5,7,8} is exactly the doublings set, complement of trinity {3,6,9}

---

## 26. GOLDBACH

**Files (3+):**
- `theorem_166_goldbach_gf37.py` — Goldbach representation in GF(37)
- `goldbach_gf37.py`, `goldbach_proof_attempt_gf37.py` — partition and proof attempt

**Key cross-connections:**
- → GF(37): every even n>2 as sum of two primes; GF(37) restricts which orbit pairs contribute
- → TWIN PRIMES: Goldbach uses the same prime pool; twin primes are gap-2 Goldbach pairs
- → HARDY-LITTLEWOOD: H-L also conjectured Goldbach density: G(N) ~ C_G N/ln²N

---

## 27. PELL EQUATIONS

**Files (2+):**
- `theorem_206_pell_sqrt_gf37.py` — Pell equation x²−37y²=1; continued fraction of √37; fundamental solution
- `pell_10101_audit.py` — Pell and 10101

**Key cross-connections:**
- → GF(37): Pell's equation x²−37y²=1 is literally about the prime 37; the CF of √37 encodes the unit group of Q(√37)
- → GAUSS: class number 1 for Q(√37); every ideal is principal
- → DIRICHLET: Dirichlet's class number formula connects L(1,χ) to the class number and the fundamental unit

---

## 28. ERDŐS

**Files (2+):**
- `erdos_primitive_set_bound.py` — primitive set density bound
- `pasted_erdos_straus_840_audit_2026_12_10.py` — Erdős-Straus conjecture at n=840

**Key cross-connections:**
- → TWIN PRIMES: Erdős contributed to the probabilistic model of prime gaps
- → MAYNARD-TAO: Erdős' conjecture on large gaps was proved by Maynard-Ford-Green-Konyagin-Tao
- → GF(37): 840 mod 37 = 26∈MULT (the 137-map multiplier)

---

## 29. KAPREKAR

**Files (4+):**
- `kaprekar_6174.py` — the Kaprekar constant 6174; 6174 mod 37=0 (SEAM)
- `kaprekar_2481_1572_3693.py` — cycle structure
- `theorem_348_cycle_495_c9_gf37.py` — 3-digit Kaprekar cycle 495; 495 mod 37=14∈C9
- `theorem_350_kaprekar_rotation_decomposition_gf37.py` — rotation decomposition

**Key cross-connections:**
- → GF(37): 6174 mod 37=0 (SEAM); 495 mod 37=14∈C9; Kaprekar iterations land on named nodes
- → COLLATZ: both are deterministic iterations converging to fixed points/cycles; both have GF(37) orbit structure
- → TWIN PRIMES: C9={14,29,31}; 29 and 31 are a twin pair; Kaprekar's 495→14∈C9 hits the twin pair's orbit

---

## 30. KOLAKOSKI

**Files (1):**
- `theorem_276_kolakoski_gf37.py` — Kolakoski sequence through GF(37) orbits

**Key cross-connections:**
- → GF(37): orbit names used as labels for the Kolakoski run-length encoding
- → RULE 30: both are self-referential sequences; Kolakoski describes its own run lengths

---

## 31. ULAM

**Files (4+):**
- `ulam_quadratic_k5000_audit.py` — Ulam spiral quadratic
- `ulam_tent_map_pf_audit.py` — Ulam tent map
- `ulam_diagonal_b4k2_gf37.py` — diagonal analysis
- `leveling_ulam_audit.py` — leveling

**Key cross-connections:**
- → GF(37): Ulam spiral quadratics evaluated mod 37 land on specific orbits
- → HARDY-LITTLEWOOD: Ulam spiral's visible lines are explained by H-L Conjecture F
- → EULER: Euler's lucky primes n²+n+41 is the most famous Ulam spiral quadratic

---

## 32. LO SHU (MAGIC SQUARES)

**Files (2+):**
- `theorem_104_lo_shu_gf37.py` — 3×3 magic square: 4,9,2/3,5,7/8,1,6; every line 15; in GF(37): 4∈SA, 9∈SA, 5∈CAS_EXT
- `theorem_422_lo_shu_dr9_antidiagonal_cycle_gf37.py` — DR 9 antidiagonal cycle

**Key cross-connections:**
- → GF(37): Lo Shu entries {1,...,9} are the first 9 elements; {4,9}⊂SA; magic constant 15 mod 37=15∈DARK_A
- → PASCAL: magic squares and Pascal's triangle both involve combinatorial summation constraints
- → ARCHIMEDES: Lo Shu is the oldest known mathematical artifact (c. 2800 BCE); Archimedes is ancient Greece

---

## 33. JACOBI

**Files (2+):**
- `jacobi_theta_cascade_audit.py` — Jacobi θ-function cascade through GF(37) orbits
- `jacobian_3d_hadamard_668_check_2026_11_21.py` — Jacobian/Hadamard

**Key cross-connections:**
- → RAMANUJAN: Jacobi θ-functions are the building blocks of Ramanujan's modular forms; η(q) = q^{1/24}∏(1−q^n)
- → RIEMANN: ζ(s) has an integral representation via Jacobi θ; the functional equation comes from θ's transformation
- → GF(37): cascade structure of θ-function coefficients mod 37

---

## 34. SELBERG

**Files (2+):**
- `selberg_maass_montgomery.py`, `selberg_maass_montgomery_gf37.py` — Selberg trace formula; Maass forms; Montgomery pair correlation

**Key cross-connections:**
- → RIEMANN: Selberg proved a positive proportion of ζ zeros are on the critical line (1942)
- → DYSON: Montgomery-Dyson: GUE pair correlation was discovered at tea with Dyson at IAS
- → HARDY-LITTLEWOOD: Selberg's parity problem explains why sieves can't reach the twin prime conjecture
- → HILBERT-PÓLYA: Selberg trace formula IS a spectral interpretation — for hyperbolic surfaces, not ζ(s)
