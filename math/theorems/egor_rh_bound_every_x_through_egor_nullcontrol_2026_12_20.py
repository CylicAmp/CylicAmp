# CLASS: AUDIT
"""
Null-control for egor_rh_bound_every_x_through_egor_2026_12_20.py: one change per mutant (threshold 2647, bound with 9 pi, the right
end of each interval read at its left end, the E update 72 g + 1225 or 70 g + 1260, li - pi at 10^8 = 754.0, pi(10^8) one more, the E
supremum at 43, RH height 3 x 10^11, Johnston's constant 9.5, last failure at 2633, D without its offset, 10^7 ratio 0.000904, a printed
range marked open, max |f_r| ratio at 10^8 = 0.0014); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_rh_bound_every_x_through_egor_2026_12_20.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ('threshold 2647', 'X0 = 2657', 'X0 = 2647'),
    ('bound with 9 pi', 'np.log(x) / (8 * math.pi)', 'np.log(x) / (9 * math.pi)'),
    ('right end read at the left end', 'np.append(LI[1:], LI_N)', 'LI.copy()'),
    ('E update + 1225', '72 * G_BEFORE + 1260', '72 * G_BEFORE + 1225'),
    ('E update 70 g', '72 * G_BEFORE + 1260', '70 * G_BEFORE + 1260'),
    ('li - pi at 10^8 = 754.0', 'abs(LP8 - 754.375) < 1e-3', 'abs(LP8 - 754.0) < 1e-3'),
    ('pi(10^8) one more', 'len(P) == 5761455', 'len(P) == 5761456'),
    ('E supremum at 43', 'Q[W][np.argmax(ER[W])] == 41', 'Q[W][np.argmax(ER[W])] == 43'),
    ('RH height 3e11', 'T_RH = 3 * 10 ** 12', 'T_RH = 3 * 10 ** 11'),
    ("Johnston's constant 9.5", 'return 9.06 / math.log', 'return 9.5 / math.log'),
    ('last failure at 2633', 'assert P[FAIL[-1]] == 2647', 'assert P[FAIL[-1]] == 2633'),
    ('D without its offset', 'C5 = float(mp.li(5) - 3)', 'C5 = 0.0'),
    ('10^7 ratio 0.000904', 'round(ERX[10 ** 7], 6) == 0.000903', 'round(ERX[10 ** 7], 6) == 0.000904'),
    ('a printed range marked open', '"right at every real x", "Johnston', '"open", "Johnston'),
    ('max |f_r| ratio at 10^8 = 0.0014', '(0.0016,), (0.0013,)]', '(0.0016,), (0.0014,)]'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_rhb_m%d.py" % i)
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
assert r.returncode == 0 and "EGOR_RH_BOUND released" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
