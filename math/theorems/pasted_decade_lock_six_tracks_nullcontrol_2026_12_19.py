# CLASS: AUDIT
"""
Null-control for pasted_decade_lock_six_tracks_audit_2026_12_19.py: one change per mutant (91 left out of the decade lock, 919 left
out of the 19 ladder, 97/197 left out of the all-xy pairs, 137137's residue read as 28, the climb read as k + 2, the 1971 gap read as
775, 1234 read as 1235 in the u = 137 component, L(h) read as 2 + floor(h/2), the 1/137 digit sum read as 35, 13967 read as 13963,
1371371 mod 73 read as 65, the brick closed form with 3d for 2d, one cell of the d = 3 grid swapped, the mirror dropped, 67167167
left out of the 167 primes, T_R(3412) read as 344, the cited 1/137 block read as 00729928, 1671671 left out of the
Sophie Germain primes); each must fail with an AssertionError;
the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_decade_lock_six_tracks_audit_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ("91 left out", "assert LOCK == [19, 28, 37, 46, 55, 64, 73, 82, 91]", "assert LOCK == [19, 28, 37, 46, 55, 64, 73, 82]"),
    ("919 left out", "19: [19, 419, 619, 719, 919]", "19: [19, 419, 619, 719]"),
    ("97/197 left out", "(79, 179), (97, 197)]", "(79, 179)]"),
    ("137137 residue 28", "(137137, 13720, 37138, 23418, 27)", "(137137, 13720, 37138, 23418, 28)"),
    ("climb k + 2", "assert TL(n) % 37 == (k + 1) % 37", "assert TL(n) % 37 == (k + 2) % 37"),
    ("1971 gap 775", "assert GAPS == [234, 504, 774]", "assert GAPS == [234, 504, 775]"),
    ("1234 as 1235", "(4, 137): [2193, 1645, 1234]", "(4, 137): [2193, 1645, 1235]"),
    ("L(h) off by one", "len(c) == 1 + h // 2", "len(c) == 2 + h // 2"),
    ("digit sum 35", "sum(map(int, B137)) == 36", "sum(map(int, B137)) == 35"),
    ("13963", "{7: 1, 73: 1, 13967: 1}", "{7: 1, 73: 1, 13963: 1}"),
    ("1371371 mod 73 = 65", "1371371 % 73 == 66", "1371371 % 73 == 65"),
    ("3d for 2d", "(m + 1) * (m * (m + 2) + 2 * d) // 2", "(m + 1) * (m * (m + 2) + 3 * d) // 2"),
    ("d = 3 grid cell", "assert GRID[3] == [[9, 3, 6], [3, 6, 9], [6, 9, 3]]", "assert GRID[3] == [[9, 3, 6], [3, 6, 9], [6, 3, 9]]"),
    ("mirror dropped", "assert GRID[6] == [r[::-1] for r in GRID[3]]", "assert GRID[6] == [r for r in GRID[3]]"),
    ("67167167 left out", "[67, 167, 1671671, 67167167]", "[67, 167, 1671671]"),
    ("T_R(3412) 344", "TR(3412) == 343 == 7 ** 3", "TR(3412) == 344 == 7 ** 3"),
    ("3343343 dropped", "assert SG == [173, 191, 113, 1671671]", "assert SG == [173, 191, 113]"),
    ("cited block 00729928", "\"assert block_137 == '00729927'\"", "\"assert block_137 == '00729928'\""),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_decade_lock_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new), encoding="utf-8")
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=250)
    finally:
        f.unlink()
    return label, r.returncode != 0 and "AssertionError" in r.stderr


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=250)
assert r.returncode == 0 and "faults that change a number: none" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
