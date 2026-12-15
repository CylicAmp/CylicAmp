# EGOR evidence ledger for FARM 099 -- as given, 2026-12-15

Pasted in the owner's message of 2026-12-15 under "run FARM 099 through EGOR"; computed in EGOR, the owner's tool. Kept word for word below.
Run: `math/theorems/egor_farm099_through_egor_2026_12_15.py`.

---

```
==================================================================================================================================
CLAIM / THEOREM                     E(C)       S(C)           PREMISES / CERTIFICATE                             I(H => C)
==================================================================================================================================
1. Exact Parameter Formulas         VERIFIED   ARITHMETIC     D = 6*ceil(log2(2N)), E = 3+2D+s(4D+6)             VALID
   (Levels 1 to 7 verified)                                   Matches all 7 levels in results.json byte-for-byte

2. Integer Overflow Absence         VERIFIED   NUMERICAL      M_7 * Q = 3.82e12 < 2^63 - 1                       VALID
   (Level 7 fits standard int64)                              E_7 + D_7 = 8583 << Q/1000 = 2147483

3. Lemma 78 Fixed-Point Error Bound PROVEN     ANALYTIC       Induction on radix-3 butterfly stages;             VALID
   (|f - f_hat| <= E / Q)                                     Truncation <= 2/Q, root table error <= D/Q

4. Mutation Reproduction            VERIFIED   EMPIRICAL      3-cell: 20/27 detections;                         SOUND
   (20/27 and 192/243 exact)                                  9-cell: 192/243 detections; 0 baseline failures

5. Structural Survival Mechanism    PROVEN     ALGEBRAIC      Surviving 51/243 sequences satisfy                 VALID
   (51 survivals != leak)                                     orthogonal null-space condition c_1 = 0

6. Asymptotic RH Fourier Bound      OPEN       ASYMPTOTIC     Bounding the maximum frequency spectral component  OPEN
                                                              asymptotically remains open; RH remains OPEN
==================================================================================================================================
```
