# EGOR — 167/176 rotation alignment with the 23/232/323 Riemann-zeta carrier
Date: 2026-12-25. User-supplied rotation registers and earlier EGOR seed preserved.
Status: PROVEN identities; EXECUTED 123 numerical/arithmetic checks; numerical results INPUT-SPECIFIC.

## Historical continuity
- EGOR_37_73_probability_output.txt, 2026-12-22, read from Library (lines 28–37): 12+3+56+7+89=167; 98+7+65+3+21=194; 194−167=27, 167+194=361; prime-index matrix [[12,21],[37,73]] det 99.
- EGOR_23_RH_FIRST9_2026-12-25.zip, materialized and README read: residues 23,10,27; quadratic residue channels X,Y; inverse images by 3 and 9 were (20,28,9) and (19,34,3). Source SHA-256 in results.json.
- Current user-supplied 167→716→671 and 176→617→761; 12,21,31 anchor sum 64; 23 and 12 gap blocks give 110 and 88, hence 198→99.
- The earlier kinematic_focus_residue167_frames paths occur in the user-provided Git path inventory, but the underlying repo/frames were not accessible in this workspace; their contents were not inferred.

## Exact field alignment
Right decimal rotation of three positions corresponds to multiplication by 100≡26 mod37. 26=3^6 has order 3 in F_37^*. The two orbits are {19,13,5} (all nonsquares) and {28,25,21} (all squares).
9*167≡23, 3*176≡10≡232, −3*176≡27≡323 mod37.
Their sums as integers are each 1554=42*37; the six permutations sum to 3108=84*37.

## Analytic decomposition
Define R_a(s)=37^(-s) HurwitzZeta(s,a/37), a=1..36, and Z(s)=(1−37^(-s))*zeta(s). For Re(s)>1 the R_a sum absolutely convergently over positive n=a mod37; hence sum_a R_a=Z. Meromorphic continuation gives the same identity wherever defined.

Let H=<26>={1,10,26}. Since 3 has order 18, Q=<3> is the quadratic-residue subgroup, with six distinct H cosets. With V=F_37^*\Q, the sets
    {19*3^j*26^r mod37 : j=0..5, r=0..2}
    {28*3^j*26^r mod37 : j=0..5, r=0..2}
partition V and Q respectively. Thus completing both seed orbits by multiplication by 3 exactly recovers Z(s). Within 0<Re(s)<1, 1−37^(-s) is nonzero, so Z(s)=0 iff zeta(s)=0.

Let X=sum_{a in Q}R_a and Y=sum_{a in V}R_a. Then X+Y=Z and X−Y=L(s,chi_37), with chi_37 the quadratic Dirichlet character. The historical 23|232|323 projection is F=(Y+2X)/18; hence 36F−L=3Z. The present seeds reconstruct the same projected channels. At zeta zeros X=−Y=L/2 and F=L/36.
The two raw 3-orbit sums do not in general cancel at zeta zeros; the full 12-orbit completion does.

## Direct CRT-333 alignment
For j=3,6,0 and a nonzero mod37, let D_(j,a)(s)=333^(-s) HurwitzZeta(s,b/333), where b is the positive CRT representative b=j mod9, b=a mod37.
Writing u=3^(-s) and changing variables n=3m or 9m yields
    D_(3,a)+D_(6,a)+D_(0,a)=u R_(a/3);
    D_(0,a)=u^2 R_(a/9).
In particular:
    D_(0,23)=u^2 R_19      [167 seed]
    D_(3,10)+D_(6,10)+D_(0,10)=u R_28 [176 seed]
    D_(3,27)+D_(6,27)+D_(0,27)=u R_9 [negative of 176 residue].
These are exact arithmetic-progressions identities, not merely digit matches.

## Reproduce
Python 3 with mpmath 1.3.0: python verify.py
First 9 known critical-line zero ordinates at 50 decimal digits and controls s=0.4+i gamma_1, 0.6+i gamma_1. Completed orbit-sum magnitudes ≤5.72e−50 at the zeros, ≈0.070019 and 0.070211 in controls. 123 checks passed. Raw orbit values and all 12 completed channels are included.
The numerical test evaluates known ordinate approximations, rather than locating the ordinates from the seed independently; the algebraic identities themselves are exact. No repository change was made.
