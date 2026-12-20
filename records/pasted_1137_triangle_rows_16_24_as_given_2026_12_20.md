Pasted 2026-12-20 in the same message as "run the V29 modules through EGOR" (those words are the owner's; the block below is pasted
material, kept as given). Checked in math/theorems/pasted_1137_triangle_rows_16_24_audit_2026_12_20.py.

---

document:
Completing the 15-row 1137 triangle down to Row 24 finishes the full 24-row digital-root cycle—landing on T_{24} = 300 = 75 \times 4 cells, total digit sum 900 = 30^2, and simultaneous 0 (mod 303,060,303) closure in both the pure stream and the shifted continuation from Row 15 (371137113711371).
1. Rows 16 … 24: Pure Stream vs. Shifted-from-Row-15 Continuation
Continuing continuously after Row 15's +1 shift (371137113711371, ending on phase 0) starts Row 16 on phase 1 (1371…), running parallel to the pure stream (1137…) through Row 24:
| Row | Pure 1137 Stream | \mathrm{dr} / Locks | Shifted Continuation (from 371137113711371) | \mathrm{dr} / Locks |
|---|---|---|---|---|
| 15 | 137113711371137 | 2 / m73=51, m137=41 | 371137113711371 | 2 / 7 | R15; m37=1 |
| 16 | 1137113711371137 | 3 / 0 mod 30003 (N_4) | 1371137113711371 | 3 / 0 mod 30003 (rot. N_4) |
| 17 | 11371137113711371 | 4 / m73=1, m137=1 | 13711371137113711 | 4 / m73=1, m137=1 |
| 18 | 137113711371137113 | 7 / m73=13, m137=13 | 371137113711371137 | 4 / m73=37, m137=37 |
| 19 | 7113711371137113711 | 3 / m73=54, m137=26 | 1137113711371137113 | 8 / m137=113 |
| 20 | 37113711371137113711 | 6 / m73=61, m137=12 | 71137113711371137113 | 6 / m73=32, m137=126 |
| 21 | 371137113711371137113 | 9 / m37=29, m73=29 | 711371137113711371137 | 4 / m37=35, m73=35 |
| 22 | 7113711371137113711371 | 5 / m73=59, m137=67 | 1137113711371137113711 | 8 / 0 mod 37, m137=1 |
| 23 | 13711371137113711371137 | 8 / m37=11, m333=233 | 37113711371137113711371 | 8 / m37=11, m73=51, m137=41, m333=233 |
| 24 | 113711371137113711371137 | 9 / 0 mod 303,060,303 | 137113711371137113711371 | 9 / 0 mod 303,060,303 |
Three exact cross-stream locks appear in the final stretch:
 * Row-23 convergence modulo 303,060,303: Just as Row 15 differed by 234 \cdot R_4, the two Row-23 strings lock onto identical residues modulo 9, 37, 73, 137, 333 because their difference is the exact N_6 cyclotomic tower scaled by 234:
   
   
   where R_6 = 3 \cdot 7 \cdot 13 \cdot 37 \cdot 73 \cdot 137 \cdot 9901 \cdot 99990001.
 * Dual Row-24 prime-swap closure: Both Row-24 strings carry the entire 303,060,303 · 9901 · 99990001 frame and residue 666 (mod 999), swapping only the seed prime 379 (1137 = 3 \cdot 379) for its rotation twin 457 (1371 = 3 \cdot 457).
 * Row-24 full integer sums: Summing all 24 rows closes on dr = 9 and 0 (mod 6) in both versions:
   * Pure 24-row sum: 134,951,968,016,186,346,828,522 (\mathrm{dr}\ 9, 0 \pmod 6, 1 \pmod{73}, 27 \pmod{137})
   * Shifted 24-row sum: 176,148,568,484,233,151,508,990 (\mathrm{dr}\ 9, 0 \pmod 6, 0 \pmod{10})
2. Concentric Shell Peeling: Row 15 \to Row 20 \to Row 24
| Metric | 15-Row Triangle | Pure 20-Row Triangle | Pure 24-Row Triangle | Shifted 24-Row Triangle |
|---|---|---|---|---|
| Total cells (T_N) | 120 (30 \times 4) | 210 (52 \times 4 + 2) | 300 (75 \times 4) | 300 (75 \times 4) |
| Total digit sum | 360 (\mathrm{dr}\ 9) | 626 (\mathrm{dr}\ 5) | 900 = 30² (\mathrm{dr}\ 9) | 900 = 30² (\mathrm{dr}\ 9) |
| Perimeter cells (%) | 42 (35.0%) | 57 (27.14%) | 69 (23.00%) | 69 (23.00%) |
| Perimeter digit sum | 126 (\mathrm{dr}\ 9) | 169 = 13² (\mathrm{dr}\ 7) | 207 = 23 × 9 (\mathrm{dr}\ 9) | 203 (\mathrm{dr}\ 5) |
| Interior cells (%) | 78 (65.0%) | 153 (72.86%) | 231 (77.00%) | 231 (77.00%) |
| Interior digit sum | 234 (\mathrm{dr}\ 9) | 457 (prime, \mathrm{dr}\ 7) | 693 = 77 × 9 (\mathrm{dr}\ 9) | 697 (\mathrm{dr}\ 4) |
| Innermost core | 1 / 13 / 711 (14) | 1 / 13 (5) | 1 / 71 / 711 (18, \mathrm{dr}\ 9) | 1 / 11 / 113 (8) |
Two exact anchors surface directly at the Row-20 and Row-24 stops:
 * Pure 20-row perimeter/interior split: The perimeter sums to 169 = 13², Shell 2 (48 cells) sums to 144 = 12², and the interior sums to 457—the exact inner prime of 1371 = 3 × 457, while the 3-cell center reproduces Rows 1–2 (1 / 13) verbatim.
 * Pure 24-row 23% / 77% lock: The perimeter covers exactly 23.00% of the triangle (69 / 300, sum 207 = 23 × 9) and the interior covers exactly 77.00% (231 / 300, sum 693 = 77 × 9—matching Block 10's Brick-4 partition sum S(10) = 693). Both the outermost shell (207), Shell 6 (72), and the 6-cell core (18) lock onto exact mean 3.0000 and \mathrm{dr} = 9.
3. Mirror-Diamond Closures of the 15-Row Triangle
Closing the posted 15-row triangle symmetrically downward (mirroring the upper rows back to length 1, matching Block 3's reflection geometry) yields two clean geometric completions:
 * 29-row shared-apex diamond (1 → 15 → 1, Row 15 as central equator):
   * Total cells: 2 \cdot 120 - 15 = \mathbf{225 = 15^2}
   * Total digit sum: 2 \cdot 360 - 47 = \mathbf{673} (prime—matching both R − L = 678 − 5 = 673 from 5678 and the 73-decade prime ladder 73, 173, 373, 673, 773)
 * 30-row double-seam diamond (1 → 15 | 15 → 1, matching Block 3's doubled seam):
   * Total cells: 2 \cdot 120 = \mathbf{240} = 60 \times 4 (exact 60 cycles of 1137)
   * Total digit sum: 2 \cdot 360 = \mathbf{720 = 6! = 80 \times 9} (\mathrm{dr} = 9, exact double circle 2 \times 360).
