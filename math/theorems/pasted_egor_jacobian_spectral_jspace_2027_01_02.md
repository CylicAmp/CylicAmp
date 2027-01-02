## EGOR — Jacobian spectral invariants and J-space connection

### 1. Recovered original Jacobian research

Source A: `CyclicAmp_unified_framework_handoff_2026-12-02.md`

Section 3 — Sphere, Jacobian and exact height fibers.

Real-coordinate Jacobian of a holomorphic function:

    Df = [ u_x  u_y ]  =  [ Re f'  -Im f' ]
         [ v_x  v_y ]     [ Im f'   Re f' ]

Determinant invariant: det Df = |f'|^2.

Stereographic embedding:

    P(z) = (2x, 2y, |z|^2 - 1) / (1 + |z|^2)

Source B: `salvage_manifest.md`, registry entry `SALV-0602`.

Eightfold Jacobian spectral equation:

    lambda_k = e^(2*pi*i*k/8)

### 2. Cultivation — Jacobian spectral invariants

From the eightfold spectrum, the characteristic polynomial is

    chi_J(t) = t^8 - 1

Therefore J^8 = I.

Spectral moments:

    tr(J^m) = 8  if 8 | m
    tr(J^m) = 0  if 8 does not divide m

Also: det J = -1, spectral radius rho(J) = 1.

### 3. Connection to Anthropic's J-space

Anthropic's research paper: "Verbalizable Representations Form a Global Workspace in Language Models" (Gurnee, Sofroniew, Lindsey et al., July 6 2026).

J-space describes a Jacobian lens averaging linearized influence of internal activations on future token outputs across contexts.

| Existing research    | Proposed application                           |
| -------------------- | ---------------------------------------------- |
| Jacobian determinant | Local transformation and volume distortion     |
| Jacobian eigenvalues | Stability of square state-transition operators |
| CyclicAmp            | Repeated transformations                       |
| Spectral energy      | Distribution of internal sensitivity           |
| RSL observers        | Observable and unobservable directions         |
| Walsh decomposition  | Separation of interacting response components  |

### 4. Proposed Jacobian energy observer

Let J_c(h) = D_h F_c(h) represent output sensitivity under context c.

Averaged Jacobian: J_bar = E_c[J_c]

Sensitivity energy: G = E_c[J_c^T J_c]

Exact decomposition:

    G = J_bar^T J_bar + E_c[(J_c - J_bar)^T (J_c - J_bar)]

Taking traces:

    E_c ||J_c||_F^2 = ||J_bar||_F^2 + E_c ||J_c - J_bar||_F^2

This separates total sensitivity into:
* Persistent sensitivity across contexts.
* Context-dependent sensitivity.

Normalized observer:

    R_J = ||J_bar||_F^2 / E_c ||J_c||_F^2

By Jensen's inequality: 0 <= R_J <= 1.

### 5. Testing the natural emergence hypothesis

Constraint parameter kappa, competence measure C, observed performance B.

Measure dC/dkappa, dB/dkappa, dR_J/dkappa.

Experimental signature of emergent resistance:

    dC/dkappa ~ 0,  dB/dkappa < 0

Declining demonstrated performance despite preserved underlying competence.

### 6. Research status

| Component                       | Status                          |
| ------------------------------- | ------------------------------- |
| Original Jacobian records       | Located                         |
| Holomorphic Jacobian identity   | Exact                           |
| Eightfold spectral consequences | Derived under stated assumption |
| Anthropic J-space connection    | Source verified                  |
| Jacobian energy decomposition   | Exact                           |
| Normalized sensitivity observer | Newly derived                   |
| Emergent resistance experiment  | Proposed                        |

Recovery limitation: Two distinct original Jacobian records recovered. The original eightfold matrix itself has not been recovered.
