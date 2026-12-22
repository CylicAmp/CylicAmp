# CLASS: AUDIT
"""
Null-control for pasted_egor_shor_hybrid_audit_2026_12_22.py: one change per mutant (training trials, local-order checks, ladder checks,
observer states, the holdout score, structured holdout pairs, the divisor factor, the pinned hash, the accepted flag); each copy must
fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_egor_shor_hybrid_audit_2026_12_22.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ('training 880 -> 881', 'assert 880 == 55 * 16', 'assert 881 == 55 * 16'),
    ('local checks 65681 -> 65682', 'assert LOCAL == 65681', 'assert LOCAL == 65682'),
    ('ladder checks 20790 -> 20791', '== 10 * sum(range(2, 65)) == 20790', '== 10 * sum(range(2, 65)) == 20791'),
    ('observer states 6561 -> 6560', '== 6561 and len(orbs)', '== 6560 and len(orbs)'),
    ('holdout score 15557 -> 15558', 'assert score(HO["ladder_precheck"], 10) == 15557', 'assert score(HO["ladder_precheck"], 10) == 15558'),
    ('structured holdout 11 -> 10', 'structured_pairs(59, 97) == 11', 'structured_pairs(59, 97) == 10'),
    ('divisor factor 73 -> 37', 'R["structured_skip"]["divisor"]["factor"] == 73', 'R["structured_skip"]["divisor"]["factor"] == 37'),
    ('pinned hash changed', 'PINNED = "a3cb675b', 'PINNED = "b3cb675b'),
    ('accepted flag False', 'rep["selection"][0]["accepted_for_fixture_model"] is True', 'rep["selection"][0]["accepted_for_fixture_model"] is False'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_shor_m%d.py" % i)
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
assert r.returncode == 0 and "EGOR Shor Hybrid" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
