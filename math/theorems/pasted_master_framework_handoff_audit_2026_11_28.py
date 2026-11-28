# CLASS: AUDIT
"""
Pasted "Master Framework Handoff: Unified Architecture, Epistemic Ledger & Engine Specification" (2026-11-28).
Audit on arrival; every checkable number re-run below.

NOTATION SETTLED: the handoff defines tau as the intermediate digit sum (the "gate"). Under that definition
  tau(75) = tau(48) = 12, tau(139) = 13, tau(31) = 4 are RIGHT. The audits of 2026-11-28 that called them wrong
  (pasted_phi_inversion_ledger_correction, pasted_harvest_trace_ledger_v4, pasted_sharpened_core, pasted_seven_wave)
  read tau as the number of divisors, its standard meaning (6, 10, 2, 2) -- both sets of values are true; the label
  was the whole difference.

RIGHT:
  Part I: 797 -> 23 -> 5; carry-free 2357 (+) 2481 -> 4748 -> 23; with 0136 between -> 4875 -> 24 -> 6, a shift of +1;
    a number and its flip share the digit sum, their difference divides by 9; the 101-map doubles the digit sum of every
    two-digit x, doubles the root (101 leaves 2 by 9), swaps {1,4,7} <-> {2,5,8}, and 101x is never prime.
  Target 1: the 17 primes strictly between 41 and 127 have digit sums adding to 167, and 167 = 2^-1 by 333
    (2 x 167 = 334); with 41 -> 5 and 127 -> 10 the total is 182 = 2 x 7 x 13 -> 11 -> 2.
  Target 2: p_6 = 13, p_11 = 31; 13+17+19+23+29+31 = 132 = 4 x 33; 31 - 13 = 18 = the number of squares by 37;
    17, 19, 23, 29 -> 8+10+5+11 = 34; +4+4 -> 42 -> 6.
  Target 3: 42 / 75 / 48 / 24 -> 6 / 3 / 3 / 6; 75 + 48 = 123 and (7+4, 5+8) = (11, 13) -> (2, 4) -> 6; sums 66, 123,
    differences 18, 27, 75 - 42 = 33 = pi(137), and 625 leaves 33 by 37; 48 - 24 = 24.
  Target 4: 182 (+) 281 -> 3 16 3 -> 373 (prime) -> 13 -> 4; with 013 between -> 386 -> 17 -> 8; the four digraphs
    18, 82, 28, 81 stacked -> 19, 19 -> 10, 10 -> 1, 1 -> 2.
  Target 5 (t981): N = 1,210,112,021 = 12|10|11|20|21 (blocks add to 74 = 2 x 37), root 2, N leaves 11 by 37 (order 6),
    N = 73 x 557 x 29761 with residues -1, 2, 13 and -26 -> 11; R = 1,202,110,121 leaves 27 = 11^-1 (order 6),
    R = 179 x 6715699; N|R = 11 x 163 x 6469 x 1043297422613; Collatz 170 and 245 standard steps; 116 and 162 steps
    and the peaks 1,815,168,032 and 38,992,346,540 are those of the shortcut map n -> (3n+1)/2 (the odd-to-odd map
    takes 54 and 83 steps).
  Part III: 797 - 524 = 273; 797 = 585 + 212; 524 -> 2, 273 -> 3; 16665 = 3 x 5 x 11 x 101, /4 = 4166.25;
    3,773,137 is prime, digit sum 31; the 35 primes p_38..p_72 add to 9015; the 8 primes between 37 and 73 add to
    442 = 26 x 17; p_43 = 191, p_157 = 919.
  Part IV: V's paths 139, 31, 13 -> 4; 34 - 11 = 23; product -> 31 by 37; phi(31), phi(139) -> 3; 94801 = 7 x 29 x 467
    leaves 7, 10849 = 19 x 571 leaves 8; 94801 - 10849 = 83952 -> 9; ord_37(7) = 9 with <7^3> = {10, 26, 1}.
  Part V: all 18 rows (808, 2548, 4848, 10192, 5656, 17836, 29896, 94276, 3356, 1740, 1616, 784, 208, 707, 1313, 3737,
    1911, 64337) -- values, roots and factorizations.
  Lemmas: 3 (73 the only Sheldon prime; Pomerance-Spicer, Amer. Math. Monthly 2019); 9; 10 (10^4 + 1 = 73 x 137);
    11 (19191919 = 19 x 73 x 101 x 137); 12 (7 + 1 = 8); 13 (9x^2 = x by 37 at 0 and 33 = 9^-1; 9a^2 = 144 -> a = 4, 33);
    14 (a^2 + b^2 = 25 -> 7; 37 x 11 = 407 -> 2 -- the 407 is not this ellipse's directrix, only arithmetic).
  Part VII: e_9 = 37, e_37 = 297 (37 + 297 = 334 -> 1, 37 x 297 = 10989 = 33 x 333, both idempotent);
    Psi(5, 29) = 37 x 5 + 297 x 29 = 8798 -> 140 by 333 (this settles the earlier ask about Psi).
  Part VIII.4: "every Collatz branch gap divides by 6" is false -- already proved on main in collatz_inverse_gaps.py
    (6 | gap iff 6 | (k2 - k1); no consecutive gap), now on this branch. Part VIII.5: 23^3 = 12167 -> 17 -> 8.
WRONG (each changes a value or a result):
  1. Principle 2: "X + rev(X) projects into F_2": 12 + 21 = 33 -> 6, 14 + 41 = 55 -> 1. The sum's root is twice X's root.
  2. p_179 = 1063, not 1061 (191 + 1063 = 1254, not 1252); p_367 = 2477, not 2503 (919 + 2477 = 3396, not 3422).
  3. "401 -> rotation -> 185": the turns of 401 are 014 and 140.
  4. "7 x (2, 3) -> (12, 21)": 7 x 2 = 14; 12 is the flip of 21.
  5. Lemma 15: 3 o1 + a3 = 13 has five non-negative solutions (0,13), (1,10), (2,7), (3,4), (4,1) -- three with a3 a
     single digit. Not unique.
  6. "Equilibrium 123 -> 222: OBSERVED": it is the proved map of theorem_435 ((n-1, n, n+1) -> (n, n, n), sum kept).
  7. The "production shader" is not pasted_crt333_raymarch_2026_11_28.glsl (that file is the torus shader). Saved as
     shaders/handoff_production_crt333_2026_11_28.glsl: compiles (WebGL2) and runs, but it colours only on a hit and
     stops, so it draws sparse dim specks (render saved), not the tweet's glow, and it leaves alpha at 0.
  8. ORBITS: 161 files on this branch define ORBITS, not 146 (consolidation open).
NOT IN THE REPO (any of the 18 branches): the FastAPI canary code, verify_dual_modular_field, verify_langton_tmc.py,
  state 0xABCDABCD; the base table with 12167 labelled 7.
MISSING (each blocks a check): Lemmas 1, 2, 4-8 text; the 4,812 orbit and where 401 comes from; F_C and F_E of the
  global word; the n with phi(n) = 9792; the t983 matrix; the Galperin text past 314.

FALSIFICATION: any assertion failing.
"""
import pathlib

from sympy import divisor_count, factorint, isprime, n_order, prime, primepi, totient

ROOT = pathlib.Path(__file__).resolve().parents[2]
ds = lambda n: sum(map(int, str(n)))
dr = lambda n: 1 + (n - 1) % 9
cf = lambda a, b: int("".join(str(dr(int(x) + int(y)) if int(x) + int(y) else 0) for x, y in zip(a, b)))
rev = lambda n: int(str(n)[::-1])

assert (ds(75), ds(48), ds(139), ds(31)) == (12, 12, 13, 4) and [divisor_count(n) for n in (75, 48, 139, 31)] == [6, 10, 2, 2]
assert ds(797) == 23 and dr(23) == 5 and cf("2357", "2481") == 4748 and ds(4748) == 23
assert int("".join(str(dr(int(a) + int(b) + int(c)) if int(a) + int(b) + int(c) else 0) for a, b, c in zip("2357", "0136", "2481"))) == 4875
assert ds(4875) == 24 and dr(24) == 6
assert all(ds(x) == ds(rev(x)) and (x - rev(x)) % 9 == 0 for x in range(1, 100000))
assert all(ds(101 * x) == 2 * ds(x) and dr(101 * x) == dr(2 * dr(x)) and not isprime(101 * x) for x in range(10, 100))
inner = [p for p in range(42, 127) if isprime(p)]
assert len(inner) == 17 and sum(map(ds, inner)) == 167 and 2 * 167 % 333 == 1 and 167 + ds(41) + ds(127) == 182
assert factorint(182) == {2: 1, 7: 1, 13: 1} and ds(182) == 11
assert prime(6) == 13 and prime(11) == 31 and 13 + 17 + 19 + 23 + 29 + 31 == 132 == 4 * 33
assert len({x * x % 37 for x in range(1, 37)}) == 18 == 31 - 13 and ds(17) + ds(19) + ds(23) + ds(29) == 34 and 34 + 8 == 42
assert [dr(n) for n in (42, 75, 48, 24)] == [6, 3, 3, 6] and 75 + 48 == 123 and (7 + 4, 5 + 8) == (11, 13)
assert (42 + 24, 42 - 24, 75 - 48, 75 - 42, 48 - 24) == (66, 18, 27, 33, 24) and primepi(137) == 33 and 625 % 37 == 33
assert cf("182", "281") == 373 and isprime(373) and ds(373) == 13 and 281 - 182 == 99
assert int("".join(str(dr(int(a) + int(b) + int(c))) for a, b, c in zip("182", "013", "281"))) == 386 and ds(386) == 17
assert (1 + 8 + 2 + 8, 8 + 2 + 8 + 1) == (19, 19)
N = 1210112021
R = rev(N)
assert 12 + 10 + 11 + 20 + 21 == 74 and dr(N) == 2 and N % 37 == 11 and n_order(11, 37) == 6
assert factorint(N) == {73: 1, 557: 1, 29761: 1} and [x % 37 for x in (73, 557, 29761)] == [36, 2, 13]
assert R % 37 == 27 and 11 * 27 % 37 == 1 and n_order(27, 37) == 6 and factorint(R) == {179: 1, 6715699: 1}
assert factorint(int(str(N) + str(R))) == {11: 1, 163: 1, 6469: 1, 1043297422613: 1}


def collatz(n):
    std = short = odd = 0
    m, peak_std = n, n
    while m != 1:
        m = m // 2 if m % 2 == 0 else 3 * m + 1
        std += 1
        peak_std = max(peak_std, m)
    m, peak_short = n, n
    while m != 1:
        m = m // 2 if m % 2 == 0 else (3 * m + 1) // 2
        short += 1
        peak_short = max(peak_short, m)
    m = n
    while m != 1:
        if m % 2:
            m = 3 * m + 1
            odd += 1
        while m % 2 == 0 and m != 1:
            m //= 2
    return std, short, peak_short, odd


assert collatz(N) == (170, 116, 1815168032, 54) and collatz(R) == (245, 162, 38992346540, 83)
assert 797 - 524 == 273 and 585 + 212 == 797 and dr(524) == 2 and dr(273) == 3
assert 16665 == 3 * 5 * 11 * 101 and 16665 / 4 == 4166.25 and isprime(3773137) and ds(3773137) == 31
assert sum(prime(k) for k in range(38, 73)) == 9015 and sum(p for p in range(38, 73) if isprime(p)) == 442 == 26 * 17
assert prime(43) == 191 and prime(157) == 919 and prime(179) == 1063 and prime(367) == 2477
assert {int("401"[i:] + "401"[:i]) for i in range(3)} == {401, 14, 140}
assert 7 * 2 == 14 and 7 * 3 == 21
assert [(o, 13 - 3 * o) for o in range(5)] == [(0, 13), (1, 10), (2, 7), (3, 4), (4, 1)]
assert dr(12 + 21) == 6 and dr(14 + 41) == 1
assert factorint(94801) == {7: 1, 29: 1, 467: 1} and factorint(10849) == {19: 1, 571: 1} and (94801 % 37, 10849 % 37) == (7, 8)
assert n_order(7, 37) == 9 and {pow(7, 3 * k, 37) for k in range(3)} == {1, 10, 26}
rows = {808: 7, 2548: 1, 4848: 6, 10192: 4, 5656: 4, 17836: 7, 29896: 7, 94276: 1, 3356: 8, 1740: 3, 1616: 5,
        784: 1, 208: 1, 707: 5, 1313: 8, 3737: 2, 1911: 3, 64337: 5}
assert all(dr(v) == r for v, r in rows.items())
assert (808 * 7, 2548 * 7, 808 * 37, 2548 * 37, 808 + 2548, 2548 - 808) == (5656, 17836, 29896, 94276, 3356, 1740)
assert (16 * 101, 16 * 49, 16 * 13, 101 * 7, 101 * 13, 101 * 37, 637 * 3, 637 * 101) == (1616, 784, 208, 707, 1313, 3737, 1911, 64337)
assert factorint(2548) == {2: 2, 7: 2, 13: 1} and factorint(10192) == {2: 4, 7: 2, 13: 1} and factorint(4848) == {2: 4, 3: 1, 101: 1}
assert 10 ** 4 + 1 == 73 * 137 and 19191919 == 19 * 73 * 101 * 137
assert 9 * 33 % 37 == 1 and [x for x in range(37) if 9 * x * x % 37 == x] == [0, 33] and [a for a in range(37) if 9 * a * a % 37 == 144 % 37] == [4, 33]
assert 4 ** 2 + 3 ** 2 == 25 and dr(25) == 7 and 37 * 11 == 407 and dr(407) == 2
assert (37 % 9, 37 % 37, 297 % 9, 297 % 37) == (1, 0, 0, 1) and (37 + 297) % 333 == 1 and 37 * 297 == 10989 == 33 * 333
assert 37 * 37 % 333 == 37 and 297 * 297 % 333 == 297 and (37 * 5 + 297 * 29) % 333 == 140 and (140 % 9, 140 % 37) == (5, 29)
assert 23 ** 3 == 12167 and dr(12167) == 8
assert (ROOT / "math" / "theorems" / "collatz_inverse_gaps.py").exists() and (ROOT / "math" / "theorems" / "theorem_435_equilibrium_projection_grid.py").exists()
orbit_files = [f for f in ROOT.rglob("*.py") if "node_modules" not in str(f) and any(l.startswith("ORBITS =") or l.startswith("ORBITS=") for l in f.read_text(errors="ignore").splitlines())]
assert len(orbit_files) >= 150
assert (ROOT / "shaders" / "handoff_production_crt333_2026_11_28.glsl").exists() and (ROOT / "shaders" / "handoff_production_crt333_2026_11_28.png").exists()

if __name__ == "__main__":
    print("handoff: ~150 values right; 8 faults (F_2 rule, p_179, p_367, 401 turn, 7x2, Lemma 15, 123->222, shader); tau = digit sum")
