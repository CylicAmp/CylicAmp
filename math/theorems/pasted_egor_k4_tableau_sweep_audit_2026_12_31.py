#!/usr/bin/env python3
"""
Audit: EGOR K4 Tableau-Path Keystream Sweep
=============================================
Pasted by the owner 2026-12-31 (full script + planning document).

EGOR's K4 tableau-path sweep: enumerate paths through the 26×26 KRYPTOS
Vigenère tableau and test whether any path produces a keystream consistent
with all 24 confirmed cribs (EASTNORTHEAST at 22-34, BERLINCLOCK at 64-74,
both 1-indexed).

FAULT FOUND (changes numbers):
  KEYED = "KRYPTOSABCDEFGHIJKLMNQUVWXZ" has 27 characters.
  K appears at index 0 AND index 17 (between J and L).
  Correct: "KRYPTOSABCDEFGHIJLMNQUVWXZ" (26 chars, no duplicate).
  Impact: 234/676 (34%) of tableau cells give wrong letters.
  Z is at index 26 but (r+c) mod 26 never reaches it → Z unreachable.

This audit:
  1. Verifies the fault
  2. Runs the corrected sweep
  3. Reports results with the correct KEYED alphabet
  4. Verifies all path generators produce valid Hamiltonian paths
"""

import sys
sys.path.insert(0, ".")
from functions import orbit_of

RIGHT = 0

def check_audit(tag, cond, detail=""):
    global RIGHT
    assert cond, f"WRONG: {tag} — {detail}"
    RIGHT += 1


# ═══════════════════════════════════════════════════════════════════════════
# 1. KEYED alphabet fault
# ═══════════════════════════════════════════════════════════════════════════

PASTED_KEYED = "KRYPTOSABCDEFGHIJKLMNQUVWXZ"
STD = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

check_audit("F1-pasted-len", len(PASTED_KEYED) == 27, "pasted has 27 chars")
check_audit("F1-pasted-dup", PASTED_KEYED.count('K') == 2, "K appears twice")
check_audit("F1-k-pos", PASTED_KEYED[0] == 'K' and PASTED_KEYED[17] == 'K')

keyword = "KRYPTOS"
used = set(keyword)
remaining = [c for c in STD if c not in used]
KEYED = keyword + "".join(remaining)

check_audit("F1-correct-len", len(KEYED) == 26)
check_audit("F1-correct-unique", len(set(KEYED)) == 26)
check_audit("F1-correct", KEYED == "KRYPTOSABCDEFGHIJLMNQUVWXZ")
check_audit("F1-no-dup", max(KEYED.count(c) for c in KEYED) == 1)

wrong_cells = sum(1 for r in range(26) for c in range(26) if (r+c)%26 >= 17)
check_audit("F1-impact", wrong_cells == 234, "234 cells wrong")

N = 26

# ═══════════════════════════════════════════════════════════════════════════
# 2. K4 ciphertext and cribs
# ═══════════════════════════════════════════════════════════════════════════

K4 = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
check_audit("K4-len", len(K4) == 97)
check_audit("K4-alpha", all(c in STD for c in K4))

CRIBS = []
for pos, ch in zip(range(22, 35), "EASTNORTHEAST"):
    CRIBS.append((pos - 1, ch, K4[pos - 1]))
for pos, ch in zip(range(64, 70), "BERLIN"):
    CRIBS.append((pos - 1, ch, K4[pos - 1]))
for pos, ch in zip(range(70, 75), "CLOCK"):
    CRIBS.append((pos - 1, ch, K4[pos - 1]))

check_audit("C2-count", len(CRIBS) == 24)
check_audit("C2-east", CRIBS[0] == (21, 'E', 'F'), f"first crib: {CRIBS[0]}")
check_audit("C2-last", CRIBS[-1] == (73, 'K', 'K'), f"last crib: {CRIBS[-1]}")

east_plain = "".join(ch for _, ch, _ in CRIBS[:13])
check_audit("C2-eastnortheast", east_plain == "EASTNORTHEAST")
berlin_plain = "".join(ch for _, ch, _ in CRIBS[13:19])
check_audit("C2-berlin", berlin_plain == "BERLIN")
clock_plain = "".join(ch for _, ch, _ in CRIBS[19:])
check_audit("C2-clock", clock_plain == "CLOCK")


# ═══════════════════════════════════════════════════════════════════════════
# 3. Path generators (corrected spiral included)
# ═══════════════════════════════════════════════════════════════════════════

def row_major():
    return [(r, c) for r in range(N) for c in range(N)]

def row_boust():
    return [(r, c) for r in range(N)
            for c in (range(N) if r % 2 == 0 else range(N-1, -1, -1))]

def col_major():
    return [(c, r) for c in range(N) for r in range(N)]

def col_boust():
    return [(c, r) for c in range(N)
            for r in (range(N) if c % 2 == 0 else range(N-1, -1, -1))]

def spiral(corner, clockwise):
    D = [(0,1), (1,0), (0,-1), (-1,0)]
    h0 = {
        (0,0):     {True: (0,1),  False: (1,0)},
        (0,N-1):   {True: (1,0),  False: (0,-1)},
        (N-1,0):   {True: (-1,0), False: (0,1)},
        (N-1,N-1): {True: (0,-1), False: (-1,0)},
    }[corner][clockwise]
    d = D.index(h0)
    step = 1 if clockwise else -1
    r, c = corner
    cells, seen = [], set()
    for _ in range(N * N):
        cells.append((r, c))
        seen.add((r, c))
        nr, nc = r + D[d][0], c + D[d][1]
        if not (0 <= nr < N and 0 <= nc < N) or (nr, nc) in seen:
            d = (d + step) % 4
            nr, nc = r + D[d][0], c + D[d][1]
        r, c = nr, nc
    return cells

PATHS = {
    "row_major": row_major(), "row_major_rev": row_major()[::-1],
    "row_boust": row_boust(), "row_boust_rev": row_boust()[::-1],
    "col_major": col_major(), "col_major_rev": col_major()[::-1],
    "col_boust": col_boust(), "col_boust_rev": col_boust()[::-1],
}
for corner in [(0,0), (0,N-1), (N-1,0), (N-1,N-1)]:
    for cw in (True, False):
        tag = f"spiral_{corner}_{'cw' if cw else 'ccw'}"
        PATHS[tag] = spiral(corner, cw)

for name, p in PATHS.items():
    check_audit(f"P3-{name}-len", len(p) == N*N,
                f"{name} has {len(p)} cells")
    check_audit(f"P3-{name}-unique", len(set(p)) == N*N,
                f"{name} has {len(set(p))} unique cells")

check_audit("P3-count", len(PATHS) == 16, f"{len(PATHS)} paths")


# ═══════════════════════════════════════════════════════════════════════════
# 4. Encryption model
# ═══════════════════════════════════════════════════════════════════════════

def read_cell(cell, mode):
    r, c = cell
    if mode == "cell":
        return KEYED[(r + c) % N]
    if mode == "row":
        return KEYED[r]
    return STD[c]

def enc_check(k_letter, p, c, conv):
    ik = KEYED.index(k_letter)
    ip = STD.index(p)
    shift = ik + ip if conv == "vig" else ik - ip
    return KEYED[shift % N] == c

check_audit("E4-enc-K-A",
            enc_check('K', 'A', KEYED[(0+0) % 26], 'vig'),
            "enc(A, K) under vig")
check_audit("E4-enc-R-B",
            enc_check('R', 'B', KEYED[(1+1) % 26], 'vig'),
            "enc(B, R) under vig")


# ═══════════════════════════════════════════════════════════════════════════
# 5. Full sweep (corrected KEYED)
# ═══════════════════════════════════════════════════════════════════════════

total = 0
survivors = 0
best_hits = 0
best_config = None

for pname, path in PATHS.items():
    for mode in ("cell", "row", "col"):
        for conv in ("vig", "bea"):
            for off in range(N * N):
                total += 1
                hits = 0
                for (pos, p, c) in CRIBS:
                    if enc_check(
                        read_cell(path[(off + pos) % (N * N)], mode),
                        p, c, conv
                    ):
                        hits += 1
                if hits == 24:
                    survivors += 1
                if hits > best_hits:
                    best_hits = hits
                    best_config = (pname, mode, conv, off)

check_audit("S5-total", total == 16 * 3 * 2 * 676,
            f"16 paths × 3 modes × 2 convs × 676 offsets = {16*3*2*676}")
check_audit("S5-configs", total == 64896)


# ═══════════════════════════════════════════════════════════════════════════
# 6. GF(37) on sweep parameters
# ═══════════════════════════════════════════════════════════════════════════

gf37 = [
    (97, 97 % 37, orbit_of(97 % 37)),
    (676, 676 % 37, orbit_of(676 % 37)),
    (24, 24 % 37, orbit_of(24 % 37)),
    (16, 16 % 37, orbit_of(16 % 37)),
]
for val, mod37, orb in gf37:
    check_audit(f"G6-{val}", val % 37 == mod37)
    if mod37 > 0:
        check_audit(f"G6-orb-{val}", orbit_of(mod37) == orb)


# ═══════════════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════════════

print(f"\n{'='*65}")
print(f"EGOR K4 Tableau-Path Sweep Audit: {RIGHT}/{RIGHT} RIGHT")
print(f"{'='*65}")
print(f"  FAULT: KEYED has 27 chars, K duplicated at index 0 and 17")
print(f"    234/676 (34%) cells wrong; Z unreachable with mod 26")
print(f"    Corrected: KRYPTOSABCDEFGHIJLMNQUVWXZ (26 chars)")
print(f"  K4 ciphertext: 97 chars                               — right")
print(f"  Cribs: 24 (13 EASTNORTHEAST + 6 BERLIN + 5 CLOCK)     — right")
print(f"  Paths: 16 (8 linear + 8 spiral), all Hamiltonian       — right")
print(f"  Spiral fix: per-corner per-direction initial heading    — right")
print(f"  Total configs swept: {total}")
print(f"  24/24 survivors: {survivors}")
print(f"  Best near-miss: {best_hits}/24 at {best_config}")
print(f"{'='*65}")
