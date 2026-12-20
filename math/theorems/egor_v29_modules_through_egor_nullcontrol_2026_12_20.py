# CLASS: AUDIT
"""
Null-control for egor_v29_modules_through_egor_2026_12_20.py: one change per mutant (ant turns left on white, flips recorded with y up,
hash lines without a newline, onset 9977, B(n) = 715 + 12n, outer ratio over 2 + s, center ratio N tan(pi/N), checkpoint digest of the
events only, residual twice the record, 31 rounds, falsification 3 not a module case, checkpoint module in the repo, 15 calls, 97 cycles
at 20000, 33-cell mask, 4 module rounds, oracle on cursor 1, 6 forward tasks); each copy must fail with an AssertionError; the
unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_v29_modules_through_egor_2026_12_20.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ('ant turns left on white', 'dx, dy = dy, -dx', 'dx, dy = -dy, dx'),
    ('flips with y up', 'flips.append((x, -y))', 'flips.append((x, y))'),
    ('hash lines without newline', r'"".join("%d,%d\n" % c for c in sorted(B))', r'"\n".join("%d,%d" % c for c in sorted(B))'),
    ('onset 9977', 'T0, PER = 9976, 104', 'T0, PER = 9977, 104'),
    ('B(n) = 715 + 12n', '714 + 12 * n for n in range(2, 12)', '715 + 12 * n for n in range(2, 12)'),
    ('outer ratio over 2 + s', 'return N * s, N * s / (1 + s)', 'return N * s, N * s / (2 + s)'),
    ('center ratio N tan(pi/N)', 'return N * s, N * s / (1 + s)', 'return N * math.tan(math.pi / N), N * s / (1 + s)'),
    ('checkpoint digest of events only', '"state_sha256": V.digest(st)', '"state_sha256": V.digest(st["events"])'),
    ('residual twice the record', 'out["max_conservation_residual"] = EV[NOW[0]]["flux_residual"]',
     'out["max_conservation_residual"] = 2 * EV[NOW[0]]["flux_residual"]'),
    ('31 rounds', 'for i in range(32):', 'for i in range(31):'),
    ('falsification 3 not a module case', 'FALS_MODULE = {0: "orbit", 1: "reflect", 2: "wheel", 3: "wheel", 6: "wheel"}',
     'FALS_MODULE = {0: "orbit", 1: "reflect", 2: "wheel", 6: "wheel"}'),
    ('checkpoint module in the repo', 'assert [m[5] for m in MODS] == [0, 0, 0, 0, 0]', 'assert [m[5] for m in MODS] == [1, 0, 0, 0, 0]'),
    ('15 calls', 'assert len(CALLS) == 16', 'assert len(CALLS) == 15'),
    ('97 cycles at 20000', '(20000, 96, 40, 1872, 1866)', '(20000, 97, 40, 1872, 1866)'),
    ('33-cell mask', 'all(o == 34 and t == 1 for _, o, t in MASK_ROWS)', 'all(o == 33 and t == 1 for _, o, t in MASK_ROWS)'),
    ('4 module rounds', '"formula fitted to the record": 4, "module": 5}', '"formula fitted to the record": 4, "module": 4}'),
    ('oracle on cursor 1', '"independent_oracle": c in (0, 4)', '"independent_oracle": c in (0, 1)'),
    ('6 forward tasks', '{"recheck": 18, "forward": 5}', '{"recheck": 18, "forward": 6}'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_v29mod_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new), encoding="utf-8")
        r = subprocess.run([sys.executable, "-B", str(f)], capture_output=True, text=True, timeout=600)
    finally:
        f.unlink()
    return label, r.returncode != 0 and "AssertionError" in r.stderr


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
r = subprocess.run([sys.executable, "-B", str(SRC)], capture_output=True, text=True, timeout=600)
assert r.returncode == 0 and "EGOR_V29_MODULES released" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
