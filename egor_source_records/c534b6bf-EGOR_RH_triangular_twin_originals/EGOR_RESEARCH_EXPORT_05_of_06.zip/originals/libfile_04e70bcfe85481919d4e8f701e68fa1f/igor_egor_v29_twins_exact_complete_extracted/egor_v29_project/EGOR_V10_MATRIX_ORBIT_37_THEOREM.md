# Egor v0.10 — Exact matrix, orbit, decimal-period, and 37-digit audit

## Scope and provenance

The prior Egor v0.9 project is preserved as-is and is verified by `egor_v09.verify()` before this release's new typed links are accepted. This release audits new claims about the three-by-three `121/212/121` grid, the positional rotation orbit `121→112→211→121`, percentage-digit folding, exact repeating decimals, and two complementary 37-digit growth streams. These are separate mathematical objects; their similarities are established through explicit identities only.

## Symmetric 3×3 grid: proven spectrum

Let

    M = [[1,2,1], [2,1,2], [1,2,1]].

Its row and column sums are `[4,5,4]`, both diagonal sums are 3, and its total is 13 (digital root 4). It has determinant 0, rank 2, trace 3, and trace of M² equal to 21. In particular, M(1,0,-1)^T=0.

The characteristic polynomial follows from the trace/square-trace coefficients:

    χ_M(λ) = λ³ − 3λ² − 6λ = λ(λ² − 3λ − 6).

Its eigenvalues are **0, (3+√33)/2, (3−√33)/2**. The earlier asserted eigenvalues 0,−1,4 have correct total trace but an incorrect second moment: 0²+(−1)²+4²=17 ≠21. This matrix is indefinite (has one negative eigenvalue) despite nonnegative entries; it is invariant under quarter-turns and reflections of the square.

## Three-number positional rotation: orbit arithmetic

Right-rotate the last decimal digit to the front:

    121 → 112 → 211 → 121.

Each word has digit sum 4, therefore each is congruent to 4 modulo 9. Their pairwise sums, digital roots, differences, and percentage values are:

| Pair | Sum | Root(sum) | Signed difference | Percent of each other | Root(integer cents) |
|---|---:|---:|---:|---:|---:|
| 121,112 | 233 | 8 | 9 | 135.52 | 7 |
| 112,211 | 323 | 8 | −99 | 236.32 | 7 |
| 211,121 | 332 | 8 | 90 | 255.31 | 7 |

The percentage results are exact rationals `121×112/100`, `112×211/100`, and `211×121/100`. A digital root is ordinarily defined on nonnegative **integers**, not arbitrary decimals: here the specified convention is to read the percentage as **an integer number of cents**, i.e. multiply the exact value by 100. Since 100≡1 mod9, this integer has the product's residue modulo9. Negative signed differences have no ordinary positive digital root without an explicit sign policy.

### New structural theorem: cyclic averaging forces factor 37

For any decimal digits a,b,c (including zero, if leading zeros are interpreted as padded three-slot words), define ABC=100a+10b+c, BCA=100b+10c+a, and CAB=100c+10a+b. Then

    ABC+BCA+CAB = 111(a+b+c) = 3×37(a+b+c).

Hence the **mean of the three cyclic rotations** is exactly the integer `37(a+b+c)`.

For 121, the orbit sum is 444=12×37, the arithmetic mean is 148=4×37, and the transfer vector toward the common integer equilibrium is

    (148−121,148−112,148−211) = (+27,+36,−63).

These shifts add to zero and transform (121,112,211)→(148,148,148). In contrast, the **digit-level** triple (1,2,1) has total 4, so a three-slot equal-integer digit balance is impossible without a change of total. Distinguishing micro digit-level from macro word-level balancing is essential.

The **symmetric grid's rows are 121,212,121**, not the three numbers 121,112,211 in this cyclic orbit. The two patterns are never silently identified.

## Long division: multiplicative order, not denominator−1

For an irreducible fraction a/b, remove all factors 2 and 5 from b to obtain q. If q>1, the minimal repeating block has length `ord_q(10)`; digits arising from factors 2 and 5 form an initial nonrepeating prefix.

- 112/121 and 211/121: fractional decimal repeating period 22.
- 112/211 and 121/211: fractional decimal repeating period **30**, not 210 (211 is prime, but 10 has order 30 modulo 211).
- 1/21 and 12/21=4/7: period 6.
- 121/112 and 211/112: decimal preperiod 4 and repeating period 6.

The accompanying program obtains the shortest period through exact long division; it does not infer it from decimal display precision.

## Complementary alternating strings: all lengths 1..37

Let A_n have alternating decimal digits 2/1 **ending in 2**, and B_n have alternating digits 1/2 **ending in 1**. For every n,

    A_n+B_n=(10^n−1)/3 = 333...333 (n digits).

Their digit roots have periods six (for n=1..6):

    A: 2,3,5,6,8,9
    B: 1,3,4,6,7,9.

At n=37 the exact endpoints are

    A37=2121212121212121212121212121212121212
    B37=1212121212121212121212121212121212121.

A37 has 19 twos and 18 ones, digit sum 56, root2. B37 has 19 ones and 18 twos, digit sum 55, root1. Their sum is 37 copies of 3, and their difference is (10^37+1)/11. Both are palindromes.

Since 10³≡1 modulo 999 and 37=1+12×3, splitting into 12 three-digit groups shows

    A37 ≡ 2 (mod 999), B37 ≡1 (mod 999)

and also modulo37 because 37 divides 999.

## Closed forms and ratio parity — critical qualification

For **odd** n, with Q=10^n,

    A_n=(7Q−4)/33,       B_n=(4Q−7)/33.

Thus

    A_n/B_n − 7/4 = 33/[4(4Q−7)] > 0,
    4/7 − B_n/A_n = 33/[7(7Q−4)] > 0.

For n→infinity through **odd** lengths, A_n/B_n→7/4 and B_n/A_n→4/7. These approximations are extraordinarily close but not exact for n=37.

For **even** n=2m, write U=(100^m−1)/99. Then

    A_{2m}=12U, B_{2m}=21U,
    A_{2m}/B_{2m}=4/7,
    B_{2m}/A_{2m}=7/4.

**Therefore the unqualified all-length ratio sequences have no limits:** their odd- and even-length subsequences approach different values. This fixes a potentially misleading claim in the pasted text.

## Proven vs unproven

Verified: matrix spectrum; rotation identities; exact quotient periods; equality of percentages interpreted as scaled rational products; cyclic-number mean formula with factor 37; alternating-stream formulas; odd/even ratio behavior. None implies a result on twin-prime infinitude, Riemann zeros, or the Collatz conjecture. No physical fluid-equilibrium dynamics are assumed without additional quantitative definitions.

## Reproduce

    python3 egor_orbit_matrix_v10.py run
    python3 egor_orbit_matrix_v10.py verify
    python3 egor_orbit_matrix_v10.py pair --a 112 --b 211
    python3 egor_v10.py verify
    python3 -m unittest discover -q
