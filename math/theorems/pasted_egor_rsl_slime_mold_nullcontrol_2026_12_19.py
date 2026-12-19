# CLASS: AUDIT
"""
Null-control for pasted_egor_rsl_slime_mold_audit_2026_12_19.py: one change per mutant (6 counterexamples for 5, decay 0.94 for 0.945, the
flow steady state read as 7|Q|, the floor reached at round 59, 0.945^32 read as 0.1637, the 32-round long path read as 0.906, the long-run
paths swapped, the evidence-held path below the cap, falsification subtracted in the fitness, the floor share read as 9/200, HARVEST
dropped from the lifecycle extras, the EGOR release guard misnamed, the cap reached at |Q| = 2/3 -- added 2026-12-19
      with the correction); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_egor_rsl_slime_mold_audit_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ("6 counterexamples", "ROUNDS, FAMILIES, PROOFS, COUNTER, FINITE = 32, 8, 25, 5, 2", "ROUNDS, FAMILIES, PROOFS, COUNTER, FINITE = 32, 8, 25, 6, 2"),
    ("decay 0.94", "return clip(0.945 * D + 0.33 * abs(Q)", "return clip(0.94 * D + 0.33 * abs(Q)"),
    ("steady state 7|Q|", "GAIN / DECAY == 6", "GAIN / DECAY == 7"),
    ("floor at 59", "assert t == 60", "assert t == 59"),
    ("0.1637", "round(0.945 ** 32, 4) == 0.1636", "round(0.945 ** 32, 4) == 0.1637"),
    ("0.906", "round(D32[1], 3) == 0.905", "round(D32[1], 3) == 0.906"),
    ("paths swapped", "assert DLONG == [4.0, 0.035]", "assert DLONG == [0.035, 4.0]"),
    ("evidence path below cap", "assert DEV[1] == 4.0", "assert DEV[1] < 4.0"),
    ("falsification subtracted", "return Fr(I + N + R + X) / (1 + C)", "return Fr(I + N + R - X) / (1 + C)"),
    ("floor share 9/200", "Fr(18, 100) / FAMILIES == Fr(9, 400)", "Fr(18, 100) / FAMILIES == Fr(9, 200)"),
    ("HARVEST dropped", "== {\"SEED\", \"HARVEST\"}", "== {\"SEED\"}"),
    ("guard misnamed", "\"class ReleaseBlocked(Exception):\"", "\"class ReleaseAllowed(Exception):\""),
    ("cap reached at 2/3", "assert D == 3.999999999999996", "assert D == 4.0"),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_egor_rsl_slime_m%d.py" % i)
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
