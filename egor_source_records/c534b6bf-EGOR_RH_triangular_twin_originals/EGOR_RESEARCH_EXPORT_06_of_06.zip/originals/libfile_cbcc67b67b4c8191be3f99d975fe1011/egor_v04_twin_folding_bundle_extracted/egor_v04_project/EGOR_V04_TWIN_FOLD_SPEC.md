# Egor v0.4 — twin-prime fold operators

## Primary fold: per-prime digit addition
For a twin-prime pair `(p,q=p+2)`, record `sum_digits(p)` and `sum_digits(q)` separately,
then compute `L=DR(p)`, `R=DR(q)`, `DR(L+R)`.

The input sequence of 99 pairs is preserved from v0.3 and independently checked for primality.
The primary-fold choice is a software convention, not a mathematically unique reading of a user-defined rule.

## Other exact folds
- Additive: `S=p+q=2m` where `m=p+1`.
- Multiplicative: `P=p*q=m*m-1`.
- Digit-fold commutation: `DR(p+q)=DR(DR(p)+DR(q))`.
- For `m=6k`, `DR(p*q)=8` always, including composite non-twin candidates.
- For `m=6k`, the endpoint-root pairs repeat by `k mod 3`:
  - `k%3=0`: `(8,1)`; sum root `9`
  - `k%3=1`: `(5,7)`; sum root `3`
  - `k%3=2`: `(2,4)`; sum root `6`
- Exceptional genuine twin pair `(3,5)` gives endpoint roots `(3,5)`, sum root `8`, product root `6`.

## User's row 81
- Inputs: `(2969,2971)`, midpoint `2970=6*495`.
- Endpoint digit sums: `26,19`; endpoint roots `8,1`; combined root `9`.
- Additive: `5940` -> root `9`.
- Product: `8820899` -> root `8`.

## Scope
This is an exact 99-pair audit; the identities are general. Digital-root patterns alone do
not detect primes or establish the twin-prime conjecture. The fold loses information.

## Run and verify
```bash
python3 egor_twin_fold_v04.py run
python3 egor_twin_fold_v04.py verify
python3 egor_v04.py run
python3 egor_v04.py verify
python3 -m unittest discover -q
```

## Integration
`egor_v04.py` verifies the upstream Egor v0.3 audit, then the v0.4 fold audit,
adds seven typed arithmetic relation edges per row (693 total), and creates a
hash-checked `egor_unified_v04_audit.json`. Prior source files and audit reports
remain unchanged inside the v0.4 project directory.
