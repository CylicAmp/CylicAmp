# EGOR: 23 | 232 | 323 and the first nine Riemann zeta zeros
Date: 2026-12-25. User-provided seed: 23 | 232 | 323, residues 23 | 10 | 27 (mod 37).
Prior GF(37) structure: H3={1,10,26}, K6={1,10,11,26,27,36}.
This addendum derives the analytic projection below from these exact inputs.

## Exact definitions and proofs
In GF(37)^*, 3 has multiplicative order 18. Its powers 3,6,9,12,15,18 give 27,26,36,10,11,1 respectively. The squares form Q=<3>, of size 18; the other coset V has size 18. The seed residue 23 lies in V, and 10,27 lie in Q. The H3 and K6 groups are <3^6> and <3^3>. Multiplication by 3 yields two 18-cycles.

Define R_a(s)=37^(-s) HurwitzZeta(s,a/37) for a=1,...,36; for Re(s)>1 it sums n^(-s) over n=a mod37. Write Z(s)=(1-37^(-s))*zeta(s), X(s)=sum_{a in Q}R_a(s), Y(s)=sum_{a in V}R_a(s), and L(s)=DirichletL(s,chi_37) where chi_37 is the quadratic character. Regrouping the absolutely convergent series and extending meromorphically gives
X+Y=Z; X-Y=L.
The projection onto vectors constant on the two 18-cycles is P18=(I+T+...+T^17)/18, with T induced by multiplication by 3. The sum of the 23,10,27 components of P18 R is
F=(Y+2X)/18=(3Z+L)/36.
Consequently 36F-L=3(1-37^(-s))*zeta(s). Within the open critical strip, the Euler factor is nonzero. At every nontrivial zero rho:
X(rho)=-Y(rho)=L(rho)/2, F(rho)=L(rho)/36.
This identifies a seed-specific spectral channel for zeta-zero detection.

## 369 modulus-333 CRT test
D_j,a(s)=333^(-s) HurwitzZeta(s,b/333), where b is the positive CRT residue b=a mod37, b=j mod9. j=3,6,0 (0 denotes the 9 channel).
For u=3^(-s), the change of variable n=3m or 9m proves
D_3,a+D_6,a+D_0,a=u R_(a/3)(s); D_0,a=u^2 R_(a/9)(s).
The triad has exact inverse-image sets (20,28,9) and (19,34,3). All 36 vector components are checked independently by direct Hurwitz evaluations with modulus 333. Summing gives A3+A6+A9=u Z and A9=u^2 Z. At a zeta zero A3+A6=0 and A9=0.

## Computational evidence
python verify.py (mpmath 1.3.0, 50 decimal digits; first nine mpmath.zetazero ordinates, plus sigma=0.4 and 0.6 at the first ordinate). results.json contains complete complex vectors and all residuals. stdout.txt contains actual executed log.
All nine zero cases and two controls passed the stated identities. The exact identities are valid meromorphically; the first-nine numerical test is input-specific and uses known zero approximations.
