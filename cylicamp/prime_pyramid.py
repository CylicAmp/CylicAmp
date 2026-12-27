"""
Prime Pyramid — dual-mirror structure of the first four primes {2,3,5,7}.

Grid:
    7  2  3  7   <- Top Anchor
    2  3  3  2   <- Upper Core  (P1, P2 mirrored)
    5  7  7  5   <- Lower Core  (P3, P4 mirrored)
    7  1  1  7   <- Base Anchor (DR resultants)
"""

MOD = 37
CASCADE = (8, 13, 24)
TESLA = frozenset({3, 6, 9})
NATURAL_FLUX_RATIO = 1 / 3

PRIMES4 = (2, 3, 5, 7)

GRID = [
    [7, 2, 3, 7],
    [2, 3, 3, 2],
    [5, 7, 7, 5],
    [7, 1, 1, 7],
]

ROW_LABELS = [
    "Top Anchor  (7237)",
    "Upper Core  (2332)",
    "Lower Core  (5775)",
    "Base Anchor (7117)",
]


def dr(n: int) -> int:
    if n == 0:
        return 0
    return 1 + (n - 1) % 9


def row_as_int(row):
    return int("".join(str(x) for x in row))


def analyse_pyramid():
    print("=" * 60)
    print("DUAL PYRAMID — FIRST FOUR PRIMES")
    print("=" * 60)
    _print_grid()

    print("\n--- ROW SUMS ---")
    row_sums = []
    for row, label in zip(GRID, ROW_LABELS):
        s = sum(row)
        n4 = row_as_int(row)
        r37 = n4 % MOD
        row_sums.append(s)
        flags = _row_flags(s, n4, r37)
        print(f"  {label}: sum={s:2d}  DR={dr(s)}  "
              f"{n4} mod37={r37:2d}   {' | '.join(flags)}")
    total = sum(row_sums)
    print(f"\n  Total grid sum: {total}  DR={dr(total)}  "
          f"mod37={total % MOD}  "
          f"{'← Tesla FLUX' if dr(total) in TESLA else ''}")

    print("\n--- COLUMN SUMS ---")
    for c in range(4):
        col = [GRID[r][c] for r in range(4)]
        s = sum(col)
        flags = []
        if s in CASCADE:
            flags.append("CASCADE")
        if dr(s) in TESLA:
            flags.append(f"Tesla DR={dr(s)}")
        print(f"  Col {c}: {col}  sum={s:2d}  DR={dr(s)}  {' | '.join(flags)}")

    print("\n--- DIAGONALS ---")
    main = [GRID[i][i] for i in range(4)]
    anti = [GRID[i][3 - i] for i in range(4)]
    for name, diag in [("Main", main), ("Anti", anti)]:
        s = sum(diag)
        flags = []
        if s in CASCADE:
            flags.append("CASCADE offset")
        if dr(s) in TESLA:
            flags.append(f"Tesla DR={dr(s)}")
        print(f"  {name} diagonal: {diag}  sum={s}  DR={dr(s)}  {' | '.join(flags)}")

    print("\n--- FIRST FOUR PRIMES ---")
    s4 = sum(PRIMES4)
    print(f"  P1+P2+P3+P4 = {'+'.join(str(p) for p in PRIMES4)} = {s4}"
          f"  DR={dr(s4)}  mod37={s4 % MOD}")
    print(f"  {s4} = bridge seed  (54 mod 37 = 17)")

    print("\n  Consecutive prime sums:")
    for i in range(len(PRIMES4) - 1):
        s = PRIMES4[i] + PRIMES4[i + 1]
        flags = []
        if s in CASCADE:
            flags.append("CASCADE offset")
        if s == 12:
            flags.append("123 mod 37")
        if dr(s) in TESLA:
            flags.append(f"Tesla DR={dr(s)}")
        if s == PRIMES4[i + 1] if i + 1 < len(PRIMES4) else False:
            flags.append(f"= P{i+2}")
        print(f"    P{i+1}+P{i+2} = {PRIMES4[i]}+{PRIMES4[i+1]} = {s:2d}"
              f"  DR={dr(s)}  {' | '.join(flags)}")

    print("\n--- BASE ANCHOR DERIVATION ---")
    p1, p2, p3, p4 = PRIMES4
    cross_sum = p1 + p3
    inner_dr = dr(p2 + p4)
    print(f"  P1+P3 = {p1}+{p3} = {cross_sum} = P4  → flanking value")
    print(f"  P2+P4 = {p2}+{p4} = {p2+p4}  DR={inner_dr}  → inner value")
    print(f"  Base row = ({cross_sum}, {inner_dr}, {inner_dr}, {cross_sum})")
    assert [cross_sum, inner_dr, inner_dr, cross_sum] == GRID[3], \
        "Base derivation mismatch"
    print("  Derivation verified.")

    print("\n--- 37-FIELD RESIDUES (rows as 4-digit integers) ---")
    for row, label in zip(GRID, ROW_LABELS):
        n4 = row_as_int(row)
        r37 = n4 % MOD
        flags = []
        if r37 == 1:
            flags.append("37-field identity")
        if dr(r37) in TESLA:
            flags.append(f"Tesla DR={dr(r37)}")
        if r37 in CASCADE:
            flags.append(f"CASCADE offset")
        print(f"  {n4} mod 37 = {r37:2d}   {' | '.join(flags)}")

    print("\n--- CASCADE EMBEDDING SUMMARY ---")
    lower_sum = sum(GRID[2])
    main_diag_sum = sum(GRID[i][i] for i in range(4))
    anti_diag_sum = sum(GRID[i][3 - i] for i in range(4))
    col1_sum = sum(GRID[r][1] for r in range(4))
    base_mod = row_as_int(GRID[3]) % MOD
    print(f"  CASCADE = {CASCADE}")
    print(f"  Lower Core row sum = {lower_sum}  {'= CASCADE[2]' if lower_sum == CASCADE[2] else ''}")
    print(f"  Main diagonal sum  = {main_diag_sum}  {'= CASCADE[2]' if main_diag_sum == CASCADE[2] else ''}")
    print(f"  Anti-diagonal sum  = {anti_diag_sum}  {'= CASCADE[2]' if anti_diag_sum == CASCADE[2] else ''}")
    print(f"  Column 1 sum       = {col1_sum}  {'= CASCADE[1]' if col1_sum == CASCADE[1] else ''}")
    print(f"  7117 mod 37        = {base_mod}  {'= CASCADE[1]' if base_mod == CASCADE[1] else ''}")
    print(f"  P2+P3 consecutive  = {PRIMES4[1]+PRIMES4[2]}  "
          f"{'= CASCADE[0]' if PRIMES4[1]+PRIMES4[2] == CASCADE[0] else ''}")


def _print_grid():
    print()
    for row, label in zip(GRID, ROW_LABELS):
        cells = "  ".join(str(x) for x in row)
        print(f"  [ {cells} ]   {label}")
    print()


def _row_flags(s, n4, r37):
    flags = []
    if s == 19:
        flags.append("191-pattern")
    if s in CASCADE:
        flags.append(f"CASCADE[{CASCADE.index(s)}]")
    if dr(s) in TESLA:
        flags.append(f"Tesla DR={dr(s)}")
    if r37 == 1:
        flags.append(f"{n4} mod37=1 (identity)")
    elif r37 in CASCADE:
        flags.append(f"{n4} mod37={r37} CASCADE[{CASCADE.index(r37)}]")
    elif dr(r37) in TESLA:
        flags.append(f"{n4} mod37={r37} Tesla-DR={dr(r37)}")
    return flags


if __name__ == "__main__":
    analyse_pyramid()
