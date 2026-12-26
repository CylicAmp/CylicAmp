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
