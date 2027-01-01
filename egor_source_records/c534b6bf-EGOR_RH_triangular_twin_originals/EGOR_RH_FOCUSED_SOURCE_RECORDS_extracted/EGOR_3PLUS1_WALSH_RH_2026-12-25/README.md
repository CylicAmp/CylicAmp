# EGOR — prefix/suffix, eight-state cycle, and RH 3+1 integration
Date: 2026-12-25.

## User source register
UR=323, BL=232, UL=212, BL=123; separate supplied marker 881.
Prefix/suffix reductions: 323=3+23=26; 232=2+32=34; 212=2+12=14; 123=1+23=24.
Both BL labels are retained exactly as supplied. Direct sum 890, prefix sum 98, and separately supplied 881 have digital root 8. No derivation of 881 as the raw sum is assumed.

## Exact prefix/suffix theorem
For increasing nonzero digits a<b, write P=10a+b, IC=101a+10b, NEG_H=101b+10a, and F(abc)=a+10b+c.
IC+NEG_H=111(a+b), so P+IC+NEG_H=P mod37.
F(IC)+F(NEG_H)=12(a+b). Return of this folded sum to P modulo37 is equivalent to 2a+11b=0 mod37.
Since 1<=a<b<=9, 24<=2a+11b<=115; possible multiples are 37,74,111. Reducing modulo 11 gives a=2,4,6 respectively, and then b=3,6,9. Thus the full increasing-digit solution set is 23,46,69. The folded sums are 60,120,180 and roots 6,3,9. The 36 inputs were checked exhaustively.
The two binomial solutions for 34 are (34,1) and (34,33). For 2<=k<=n-2, monotonicity and symmetry give binom(n,k)>=binom(n,2). For k=2 there is no 34 between binom(8,2)=28 and binom(9,2)=36. In the central columns k>=3 and n-k>=3, n>=7 gives binom(n,k)>=binom(7,3)=35; n=6 gives 20. Boundary coefficients 1 and n finish the proof.

## Eight-state template
The eight row-major binary matrices from the supplied sequence are 0000,1000,0010,1001,0011,1011,0111,1111.
Their two monotone paths are (1,2,4,6,8) and (1,3,5,7,8). Joined with the second path reversed, they form the closed single-bit-transition cycle 1,2,4,6,8,7,5,3,1. The two paths meet only at the pure boundary states.
For matrix (a,b;c,d), define Walsh modes S=a+b+c+d, R=a+b-c-d, C=a-b+c-d, D=a-b-c+d. Direct algebra gives det=(SD-RC)/4. For a 0/1 block with k ones, R^2+C^2+D^2=k(4-k). Centered energy is k(4-k)/4, while population variance is k(4-k)/16. These identities hold with the contrast terms scaled by the squared gap for arbitrary two-level blocks. All 16 binary states and five digit transitions 4->5,...,8->9 were checked.

## RH 3+1 spacing integration
First five unit intervals with integers 48 through 52 as left boundaries have indexed zeros 9,10,11 in slots 48,49,52, pattern 00XX0. Zero 12 lies in [56,57). The 10 possible placements of 3 zero-containing slots in 5 are enumerated in results.json.
The three old pair distances are retained; three new pair distances enter when gamma12 is appended. All ordinates and Hardy-Z values were computed with mpmath at 50 decimal digits.
For any four real or complex values x=(a,b,c,d), the Walsh identity generalizes to
sum_{i<j}|x_i-x_j|^2 = 4 sum_i |x_i|^2 - |sum_i x_i|^2 = |R|^2+|C|^2+|D|^2.
This follows by expanding the pair distances and using unnormalized Walsh orthogonality. Apply the same identity to (gamma9,gamma10,gamma11,gamma12), and to their complex 23|232|323 projected analytic values.
The earlier 23 projection is F(s)=(2X+Y)/18, where X,Y sum the residue-class Dirichlet series over the two mod37 quadratic cosets. Its identity 36F-L(s,chi37)=3(1-37^(-s))*zeta(s) follows from X+Y=(1-37^(-s))*zeta(s), X-Y=L. This exact identity was verified numerically at the four indexed zero approximations.

## Reproduction
python verify.py (mpmath required; all discrete tests are exact). results.json contains all numeric and discrete results. stdout.txt is actual run output. Indexed zero approximations do not constitute independent certification of zero counts by the argument principle; sign changes establish crossings and the indexed data specify the window.
