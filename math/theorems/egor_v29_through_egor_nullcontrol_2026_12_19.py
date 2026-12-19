# CLASS: AUDIT
"""
Null-control for egor_v29_through_egor_2026_12_19.py: one change per mutant (decay 0.05, evidence on one edge, normaliser over all eight, rng key round+1, chain order swapped, langton graded as proof, bridge floor at 59, spectral closed in 14, all-eight from round 17, Fibonacci 27847, round9 stop at 344, cap at round 51, 16 computed witnesses, 347 open family-rounds, checksum file 252 bytes, inherited rows 45920, refuted credit 0.130, recorded max residual 4.44e-16, replay residual x10); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_v29_through_egor_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ('decay 0.05', 'u = c * (1 - DECAY) + GAIN * abs(qq)', 'u = c * (1 - 0.05) + GAIN * abs(qq)'),
    ('evidence on one edge', 'if k in (fi, fi + 1):', 'if k in (fi,):'),
    ('normaliser over all eight', 'pr = {f: 0.82 * flux[f] / s_open', 'pr = {f: 0.82 * flux[f] / s_all'),
    ('rng key round+1', 'f"{rec[\'seed\']}/{r}/physarum"', 'f"{rec[\'seed\']}/{r + 1}/physarum"'),
    ('chain order swapped', 'chain = hashlib.sha256((chain + e["event_sha256"]).encode()).hexdigest()', 'chain = hashlib.sha256((e["event_sha256"] + chain).encode()).hexdigest()'),
    ('langton graded as proof', '"langton": "FINITE_VERIFIED", "falsification"', '"langton": "PROVED_KNOWN_METHOD", "falsification"'),
    ('bridge floor at 59', 'd_after = 0.035") == [(60,)]', 'd_after = 0.035") == [(59,)]'),
    ('spectral closed in 14', 'family = \'spectral\'") == [(15,)]', 'family = \'spectral\'") == [(14,)]'),
    ('all-eight from round 17', 'assert ALT == list(range(16, 33))', 'assert ALT == list(range(17, 33))'),
    ('Fibonacci 27847', 'FIB == [360, 1560, 6552, 27846,', 'FIB == [360, 1560, 6552, 27847,'),
    ('round9 stop at 344', 'AND d_round9 = 3.999999991") == [(345,)]', 'AND d_round9 = 3.999999991") == [(344,)]'),
    ('cap at round 51', 'AND d_round9 = 4.0") == [(50,)]', 'AND d_round9 = 4.0") == [(51,)]'),
    ('16 computed witnesses', '("computed", 15)', '("computed", 16)'),
    ('347 open family-rounds', 'WHERE open = 1") == [(348, 1)]', 'WHERE open = 1") == [(347, 1)]'),
    ('checksum file 252 bytes', '("SHA256SUMS.txt", 305)', '("SHA256SUMS.txt", 252)'),
    ('inherited rows 45920', 'assert checked == (18, 4, 45921), checked', 'assert checked == (18, 4, 45920), checked'),
    ('refuted credit 0.130', '"REFUTED_WITH_WITNESS": "0.132", "UNRESOLVED"', '"REFUTED_WITH_WITNESS": "0.130", "UNRESOLVED"'),
    ('recorded max residual 4.44e-16', 'WHERE recorded = 1") == [(5.551115123125783e-16,)]', 'WHERE recorded = 1") == [(4.440892098500626e-16,)]'),
    ('replay residual x10', 'res = float(np.max(np.abs(A @ np.asarray(p, dtype=np.float64) - b)))',
     'res = 10 * float(np.max(np.abs(A @ np.asarray(p, dtype=np.float64) - b)))'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_v29egor_m%d.py" % i)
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
assert r.returncode == 0 and "EGOR_V29 released" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
