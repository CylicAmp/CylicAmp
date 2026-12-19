Pasted 2026-12-19 in the same message as "run the six tracks through EGOR" (those words are the owner's; the block below is pasted
material, kept as given). Checked in math/theorems/pasted_1137_repeated_blocks_audit_2026_12_19.py.

---

**Verification of modular claims for repeated blocks of 1137**

**Modulo-9 identity**

For any width \(m\), \(N_k^{(m)}\equiv 3k\pmod9\) holds exactly. Digital-root sequence is \(3,6,9,3,6,9,\ldots\) with period 3, independent of block width.

**Period-3 lock for 37 (width 4)**

\(10^4\equiv10\pmod{37}\) and the order of 10 modulo 37 is 3.  
\(1137\equiv27\pmod{37}\).  
Thus \(37\mid N_k^{(4)}\iff3\mid k\), matching the stated residue law:
- \(k\equiv0\pmod3\to0\)
- \(k\equiv1\pmod3\to27\)
- \(k\equiv2\pmod3\to1\)

**Period-2 locks for 73 and 137**

\(10^4\equiv-1\pmod{73}\) and \(\pmod{137}\).  
Alternating sum vanishes exactly for even \(k\).  
Neither \(1137\equiv42\pmod{73}\) nor \(1137\equiv41\pmod{137}\) is zero, so both moduli divide \(N_k^{(4)}\) if and only if \(k\) is even.

**Period-3 lock for 333**

\(333=9\cdot37\) and the two factors are coprime. Both require \(3\mid k\), so \(333\mid N_k^{(4)}\iff3\mid k\).

**Simultaneous lock**

All four moduli divide \(N_k^{(4)}\) precisely when \(6\mid k\). First occurrence is the 24-digit number consisting of six repetitions of 1137.

**Block-width dependence**

The periods change with width exactly as tabulated. Examples confirmed by the modular recurrence \(R_{k+1}\equiv10^m R_k+B\pmod q\):

- Width 2, \(B=37\): 37 divides every \(k\); 73 and 137 divide when \(4\mid k\).
- Width 6, \(B=1137\): 37 divides when \(37\mid k\).
- Width 5: 73 and 137 divide when \(8\mid k\).

**Invariant**

The congruence \(N_k^{(m)}\equiv Bk\pmod9\) is the only width-independent relation among those examined. All other divisibility periods are consequences of the specific residue and order of \(10^m\) modulo the target divisor.

All stated theorems, residue laws, and width-dependent tables are algebraically and computationally exact.
