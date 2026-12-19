Pasted 2026-12-19, labelled "document:", no other words. Kept as given; checked in
math/theorems/pasted_decade_lock_six_tracks_audit_2026_12_19.py.
Two display formulas came through as blank lines (after "satisfies" in track 2 and after "exact closed form"
in track 5); they are re-derived in the audit file.

---

Six independent structural tracks branch directly from 1 = 1, 37 = 10, 137 = 20, the Brick-4 offset, and the 137 / 1234 partition streams.
1. The Complete 9-Element Decade-Lock Set (T_R(xy) = 10,\; T_R(1xy) = 20)
Exactly nine 2-digit numbers satisfy x + y = 10, forcing every one of them onto 1 → 1, xy → 10, 1xy → 20 under right-split T_R(n) = \lfloor n/10 \rfloor + (n \bmod 10):
| Base xy | 1xy (T_R = 20) | Both Prime? | All Primes in Decade Ladder kxy (k = 0 \dots 9) | Notable Structural Role |
|---|---|---|---|---|
| 19 | 119 (7 \cdot 17) | No | 19, 419, 619, 719, 919 (5) | 719 = Chunk 2 of 197 stream |
| 28 | 128 (2^7) | No | (none) | n_{\min} of 37's h = 6 branch |
| 37 | 137 | Yes | 37, 137, 337, 937 (4) | Mirror of 73; 37 \cdot 27 = 999 |
| 46 | 146 (2 \cdot 73) | No | (none) | 12 + 34 = 46 (Block-2 split of 1234) |
| 55 | 155 (5 \cdot 31) | No | (none) | n_{\min} of 73's h = 7 branch |
| 64 | 164 (4 \cdot 41) | No | (none) | Exact root of \sqrt{n} = 2n^{1/3} (2^6) |
| 73 | 173 | Yes | 73, 173, 373, 673, 773 (5) | Mirror of 37; 73 \cdot 137 = 10001 |
| 82 | 182 (2 \cdot 7 \cdot 13) | No | (none) | Mirror of 28 |
| 91 | 191 | No | 191, 491, 691, 991 (4) | 91 = 7 \cdot 13 (T_R of 856 in 5678) |
Only two pairs in base 10 keep both xy and 1xy prime: (37, 137) and its exact digit-reversal twin (73, 173). Every other anchor from earlier turns (64, 46, 28, 55, 91) sits inside the same 9-element row.
2. Left-Split vs. Right-Split Divergence (T_L − T_R = 234, 234234, ...)
Applying both right-split T_R(n) = \lfloor n/10 \rfloor + (n \bmod 10) and left-split T_L(n) = d_{\text{lead}} + n_{\text{tail}} to the 137 stream connects 137 directly to the 234 tail of 1234:
| 137 Stream Term n | T_R(n) | T_L(n) | T_L(n) - T_R(n) | T_L(n) \bmod 37 |
|---|---|---|---|---|
| 1 | 1 | 1 | 0 | 1 |
| 37 | 10 | 10 | 0 | 10 |
| 137 | 20 | 38 | 18 (9 \cdot 2) | 1 |
| 1371 | 138 | 372 | 234 (9 \cdot 26) | 2 |
| 37137 | 3720 | 7140 | 3420 (9 \cdot 380) | 36 (\equiv -1) |
| 137137 | 13720 | 37138 | 23418 (9 \cdot 2602) | 27 |
| 1371371 | 137138 | 371372 | 234234 (9 \cdot 26026) | 3 |
Because 371 - 137 = 234, every term of the form (137)^k || 1 satisfies


while its left-split residue climbs linearly modulo 37: T_L(137) \equiv 1, T_L(1371) \equiv 2, T_L(1371371) \equiv 3 \pmod{37}. Running the same test on 1671 and 1971 shifts the gap by exact steps of +270: 234 → 504 → 774.
3. EGOR V7.6 Collatz Branch Lock (1234 - 1 = 9 × 137)
Decomposing n - 1 = 2^a 3^b u (\gcd(u, 6) = 1) with branch invariant h = a + 2b and component length L(h) = 1 + \lfloor h/2 \rfloor fuses 10, 64, 1234, and 137 inside the exact same h = 4 structural slot:
| Class (h, u) | L(h) | Exact 3/4-Contraction Component | Exit Halving (n_{\min}/2) | Factorization / Link |
|---|---|---|---|---|
| (h = 4,\; u = 1) | 3 | 17 → 13 → 10 | 5 (prime) | 10 from 37 → 10 |
| (h = 4,\; u = 7) | 3 | 113 → 85 → 64 | 32 → ... → 1 | 64 from \sqrt{n} = 2n^{1/3} |
| (h = 4,\; u = 137) | 3 | 2193 → 1645 → 1234 | 617 (prime) | 1234 - 1 = 3² × 137 |
| (h = 6,\; u = 1) | 4 | 65 → 49 → 37 → 28 | 14 → 7 | Contains 37 and decade-lock 28 |
| (h = 7,\; u = 1) | 4 | 129 → 97 → 73 → 55 | 55 (odd) | Contains 73, Row-2 prime 97, decade-lock 55 |
Both 1234 and 5678 now attach to the {137, 167, 197} prime triad by direct factorization:
 * 1234 - 1 = 9 \times \mathbf{137} (binding 1234 to 137 at h = 4)
 * 5678 = 2 \times 17 \times \mathbf{167} (binding 5678 to 167)
4. The 37 × 27 = 999 vs. 73 × 137 = 10001 Period-3 / Period-8 Resonance
The two base-10 prime factorizations mirror the exact two stream lengths 137 (L = 3, phase period 3) and 1234 (L = 4, phase period 8):
 * 37 \times 27 = 999 = 10^3 - 1 \implies decimal period of 1/37 is 3 (027, digit sum 9).
 * 73 \times 137 = 10001 = 10^4 + 1 \implies decimal period of 1/73 (01369863) and 1/137 (00729927) is 8 (both with digit sum 36).
Cross-checking the triangular streams against moduli 37, 73, and 137 exposes exact zero-residue collisions:
 * 1234 stream at length 8 (41234123): Since any 4-digit repeat ABCDABCD = ABCD × 10001, the cycle-closing chunk factors as 41234123 = 7 \cdot 19 \cdot 31 \cdot \mathbf{73} \cdot \mathbf{137}, hitting 0 (mod 73) and 0 (mod 137) simultaneously.
 * 137 stream at length 7 (7137137): Factors as 7 \cdot \mathbf{73} \cdot 13967, locking directly onto 0 (mod 73).
 * Length-2 / Length-4 phase echo mod 137: In both streams, the length-4 chunk returns to the exact length-2 residue modulo 137: 7137 ≡ 13 (mod 137) (and 13713 ≡ 13, 13713713 ≡ 13) while 2341 ≡ 12 (mod 137).
5. Brick-Offset 3 \times 3 Latin Squares (Brick 1, Brick 4, Brick 7)
For any starting offset d (first counted brick = 1 + d), slicing consecutive bricks into the 137 partition lengths m + 1 (2, 3, 4, 5, \dots) yields the exact closed form

Divisibility by 3 holds for every partition m \ge 1 if and only if 3 \mid d, selecting the exact {1, 4, 7, 10, ...} starting bricks. Stacking each 9-term digital-root cycle into a 3 \times 3 grid separates the three classes inside {1, 4, 7} into three distinct symmetries of {3, 6, 9}:
Start Brick 1 (d = 0)     Start Brick 4 (d = 3)     Start Brick 7 (d = 6)
  3  3  3                   9  3  6                   6  3  9
  6  6  6                   3  6  9                   9  6  3
  9  9  9                   6  9  3                   3  9  6
 (static strata)         (forward Latin shift)     (mirror Latin shift)

Brick 1 isolates each digital root onto its own row, Brick 4 turns {3, 6, 9} into a forward cyclic 3 \times 3 Latin square, and Brick 7 reverses the chirality into the exact mirror Latin square. Starting at Brick 10 (d = 9) resets back to Brick 1's static strata.
6. Extended Stream Prime Hits & Cube Locks (len 1 … 9)
Running the length-1, 2, 3, ..., 9 triangular slicer across all seven seeds reveals where large primes and clean powers appear inside the stream:
| Seed | First 5 Chunks | Prime Chunks in Lengths 1 … 9 | First 5 Right-Splits T_R |
|---|---|---|---|
| 37 | 3, 73, 737, 3737, 37373 | 3, 73 | 3, 10, 80, 380, 3740 |
| 73 | 7, 37, 373, 7373, 73737 | 7, 37, 373 | 7, 10, 40, 740, 7380 |
| 137 | 1, 37, 137, 1371, 37137 | 37, 137 | 1, 10, 20, 138, 3720 |
| 167 | 1, 67, 167, 1671, 67167 | 67, 167, 1671671, 67167167 | 1, 13, 23, 168, 6723 |
| 197 | 1, 97, 197, 1971, 97197 | 97, 197, 97197197 | 1, 16, 26, 198, 9726 |
| 1234 | 1, 23, 412, 3412, 34123 | 23, 34123 | 1, 5, 43, 343 (7^3), 3415 |
| 5678 | 5, 67, 856, 7856, 78567 | 5, 67 | 5, 13, 91, 791, 7863 |
Two immediate anomalies stand out in the table:
 * Prime persistence on 167 and 197: Whereas 137 stops producing primes after length 3, 167 stays prime out to 7-digit (1671671) and 8-digit (67167167) windows, and 197 hits an 8-digit prime (97197197) at the exact same length-8 slot.
 * Exact 7^3 cube lock inside 1234: Length 4 of the 1234 stream (3412) collapses under T_R directly onto 341 + 2 = \mathbf{343} = 7^3, while 5678 at length 3 (856) collapses onto 85 + 6 = \mathbf{91} = 7 \times 13.
