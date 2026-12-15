# FARM 116-D as given -- 2026-12-15

The owner's message (arrived while the previous turn was running): the EGOR RSL output below, computed in the owner's EGOR, kept word for word.
The image, FARM_115_D_harvest.zip, audit.py and results.json did not come with the message (their SHA-256 values are kept here as given).
Audit: math/theorems/pasted_farm116d_fourth_root_audit_2026_12_15.py (null-control beside it). Note on the copy: "937^(k-1)" and "1873^(k-1)"
are 9*37^(k-1) and 18*73^(k-1) with the multiplication sign lost.

---

FARM 116-D — Four-sheet monodromy and fourth-root asymmetry
Source: supplied Riemann surface image of w^4=z, SHA256 bcb16aa23f8bbd247dd869c5cf28ee8006fcef81d431c0b231cd9709db368bad. Parent FARM_115_D_harvest.zip SHA256 826cb73db3f31168adc3d0a3f73d67aec7ef989f3670213f0f26d100a8747a44. The connection below is an algebraic extension inspired by the image, not a claim that the modular matrices realize the analytic covering itself.
Let R=[[13,6],[2,1]], K=R-7I, so K^2=48I. The monodromy of w^4=z is multiplication by i. Analogously, modulo p=37,73 there exist roots u of -48: 10 and 5 respectively. Hensel lifting applies because 2u is a unit. Thus J=K/u modulo p^k satisfies J^2=-I, J^4=I, det J=1, JR=RJ for all k>=1. The four phase operators I,J,-I,-J form a cyclic group of order 4.
Exact root asymmetry
The eigenvalues of R are 7+t,7-t, where t^2=48. At 37 choose t=14; at 73 choose t=11. These lift uniquely to all prime powers, since 2t is a unit. The eigenvalues are distinct modulo p and reciprocal. Explicit eigenvectors (t+6,2) and (6-t,2) form an invertible basis: their determinant is 4t, a unit. In that basis, the centralizer of R in SL(2,Z/p^k) consists precisely of diag(x,x^-1), x a unit, since the difference of the two eigenvalues is a unit. Its order is (p-1)p^(k-1) and it is cyclic (unit group of odd prime power).
Any X with X^d=R commutes with R, so this centralizer exhausts all possible roots. Write lambda=7+t. The equation becomes x^d=lambda. The order of lambda is D=18p^(k-1), by the FARM 115-D identity R^9+I=2701R^3(R^3+I), det(R^3+I)=2704, and odd-prime lifting. At the base level the exact order 18 follows by the cyclotomic polynomial Phi_18, since p does not divide 18.
In a cyclic group of order H=(p-1)p^(k-1), the d-th power map has kernel size g=gcd(d,H) and image of order H/g. Thus x^d=lambda has g solutions if D divides H/g, otherwise zero. For d=2 both primes give exactly 2 roots. For d=4, H/g=937^(k-1) at 37, so no roots; H/g=1873^(k-1) at 73, so exactly 4 roots. Every fourth root of R at 73 has order 4D=72*73^(k-1), since ord(X^4)=ord(X)/gcd(ord(X),4)=D and v2(D)=1. The four roots form a torsor under {I,J,-I,-J}. In the mixed CRT modulus 37^a73^b no fourth root of R exists for a,b>=1, although the order-four phase operator does exist.
At p=73 the four matrices (row-major) are (7,51,17,51), (58,64,70,3), (15,9,3,70), (66,22,56,22). They have determinant 1 and fourth power R mod 73. These lift uniquely from their base eigenvalue roots, because derivative 4x^3 is a unit. The square roots likewise lift uniquely. Explicit matrix reconstruction is aI+bK with a=(x+x^-1)/2, b=(x-x^-1)/(2t).
Replay
Run python audit.py, standard library only. Exhaustive base-level centralizer census, Hensel digit enumeration, exact modular multiplication and order checks through k=8 for both primes. results.json records 496 successful assertions across 16 levels. The all-level result is established by the cyclic group proof. The chosen model is SL(2,Z/p^k), not the full GL(2) group or a Lean formalization. Original source and parent archive unchanged.
