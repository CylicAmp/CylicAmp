# CLASS: AUDIT
"""
Null-control for egor_twin_primes_through_egor_2026_12_20.py: one change per mutant (the walk to 5 x 10^7 + 3, place 3 predicted one
fewer, A007508 at 10^6 = 8170, the proof's culprit 2n + 1 at place 2, root 9 count 146444, residue 34 forbidden instead of 35, the orbit
{17, 22, 35} with 3 open residues, the upper member's forbidden 3, C_2 = 0.66, Brun tail 2 C_2, engine out = n + 2, 148 pairs in the
walk, three open items, the Lean rule stated from n = 2); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_twin_primes_through_egor_2026_12_20.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ('walk to 5e7 + 3', 'NW = 5 * 10 ** 7  ', 'NW = 5 * 10 ** 7 + 3  '),
    ('place 3 one fewer', 'PREDICTED = NW // 3 ', 'PREDICTED = NW // 3 - 1 '),
    ('A007508 8170', 'A007508 = [35, 205, 1224, 8169,', 'A007508 = [35, 205, 1224, 8170,'),
    ('culprit 2n + 1 at place 2', 'for place, culprit in ((1, +1), (2, -1)):', 'for place, culprit in ((1, +1), (2, +1)):'),
    ('root 9 count 146444', '{3: 146705, 6: 147163, 9: 146443}', '{3: 146705, 6: 147163, 9: 146444}'),
    ('residue 34 forbidden', 'OPEN = [r for r in range(1, 37) if r != 35]', 'OPEN = [r for r in range(1, 37) if r != 34]'),
    ('NQR_17 three open', 'open_r = [r for r in rs if r != 35]', 'open_r = list(rs)'),
    ('upper forbidden 3', 'assert CNTU[0] == 0 and CNTU[2] == 0', 'assert CNTU[0] == 0 and CNTU[3] == 0'),
    ('C_2 = 0.66', 'C2 = mp.mpf("0.660161815846869573927812110014555778432623360284733413319448")', 'C2 = mp.mpf("0.66")'),
    ('Brun tail 2 C_2', 'BRUN + 4 * float(C2) / math.log(1e8)', 'BRUN + 2 * float(C2) / math.log(1e8)'),
    ('engine out = n + 2', 'INOUT[(p + 1, "out")], root(p + 1))', 'INOUT[(p + 1, "out")] + 1, root(p + 1))'),
    ('148 pairs in the walk', 'assert IN_WALK == 151 == sum', 'assert IN_WALK == 148 == sum'),
    ('Lean rule from n = 2', '(hn : 3 ≤ n) (h1', '(hn : 2 ≤ n) (h1'),
    ('three open items', 'WHERE status = \'open\'") == [(2,)]', 'WHERE status = \'open\'") == [(3,)]'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_twin_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new), encoding="utf-8")
        r = subprocess.run([sys.executable, "-B", str(f)], capture_output=True, text=True, timeout=900)
    finally:
        f.unlink()
    return label, r.returncode != 0 and "AssertionError" in r.stderr


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
r = subprocess.run([sys.executable, "-B", str(SRC)], capture_output=True, text=True, timeout=900)
assert r.returncode == 0 and "EGOR_TWIN_PRIMES released" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
