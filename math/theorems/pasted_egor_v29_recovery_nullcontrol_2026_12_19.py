# CLASS: AUDIT
"""
Null-control for pasted_egor_v29_recovery_audit_2026_12_19.py: one change per mutant (size 22024, refuted credit 0.130, 24 proofs, 27 remaining, residual 5.55e-16, decay 0.05, evidence on one edge, normaliser over all eight, rng key round+1, chain order swapped, mismatch from round 15, bridge 0.163613024, Fibonacci 6553, Frechet upper max, Langton period 103, cap reached at 2/3, exact 4 - 2*0.945^n, cap at round 51, manifest 122 files, outer ratio 2+sin); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_egor_v29_recovery_audit_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ('size 22024', '"igor_physarum_audit_v29.json": 22023', '"igor_physarum_audit_v29.json": 22024'),
    ('refuted credit 0.130', '"REFUTED_WITH_WITNESS": Fraction(132, 1000)', '"REFUTED_WITH_WITNESS": Fraction(130, 1000)'),
    ('24 proofs', 'Counter({"PROVED_KNOWN_METHOD": 25,', 'Counter({"PROVED_KNOWN_METHOD": 24,'),
    ('27 remaining', 'rec["remaining_tasks"] == 60 - 32 == 28', 'rec["remaining_tasks"] == 60 - 32 == 27'),
    ('residual 5.55e-16', 'max(e["flux_residual"] for e in ev) == 5.551115123125783e-16', 'max(e["flux_residual"] for e in ev) == 5.55e-16'),
    ('decay 0.05', 'u = c * (1 - DECAY) + GAIN * abs(q)', 'u = c * (1 - 0.05) + GAIN * abs(q)'),
    ('evidence on one edge', 'if k in (fi, fi + 1):', 'if k in (fi,):'),
    ('normaliser over all eight', 'for f in (FAM if over_all else avail)}', 'for f in (FAM if True else avail)}'),
    ('rng key round+1', 'f"{rec[\'seed\']}/{r}/physarum"', 'f"{rec[\'seed\']}/{r + 1}/physarum"'),
    ('chain order swapped', 'chain = hashlib.sha256((chain + e["event_sha256"]).encode()).hexdigest()', 'chain = hashlib.sha256((e["event_sha256"] + chain).encode()).hexdigest()'),
    ('mismatch from round 15', 'alt_mismatch == list(range(16, 33))', 'alt_mismatch == list(range(15, 33))'),
    ('bridge 0.163613024', '[0.163613023] * 7', '[0.163613024] * 7'),
    ('Fibonacci 6553', '== [360, 1560, 6552]', '== [360, 1560, 6553]'),
    ('Frechet upper max', 'lo, hi = max(0, a + b - 1), min(a, b)', 'lo, hi = max(0, a + b - 1), max(a, b)'),
    ('Langton period 103', '== 10288 == 9976 + 3 * 104', '== 10288 == 9976 + 3 * 103'),
    ('cap reached at 2/3', 'assert x == 3.999999991 and', 'assert x == 4.0 and'),
    ('exact 4 - 2*0.945^n', 'x == 4 - 3 * Fraction(945, 1000) ** n', 'x == 4 - 2 * Fraction(945, 1000) ** n'),
    ('cap at round 51', 'assert x == 4.0 and n == 50', 'assert x == 4.0 and n == 51'),
    ('manifest 122 files', 'assert len(manifest) == 123', 'assert len(manifest) == 122'),
    ('outer ratio 2+sin', 'n * s / (1 + s)) < 1e-12', 'n * s / (2 + s)) < 1e-12'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_v29rec_m%d.py" % i)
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
assert r.returncode == 0 and "EGOR V29 recovery:" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
