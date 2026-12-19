# CLASS: AUDIT
"""
Null-control for script_rerun_audit_2026_12_19.py: one change per mutant (a fifth git-history script expected, 54 read as all
ran, the totient formula off at n = 1999, the RSA ciphertext read as 2558, 419 read as a trinity number, one G5 report field
dropped, an imported name that does not exist, the chart pairs read in the usage line's old order, temperature expected in the
sampler's request); each must fail with an AssertionError; the unchanged file passes. The astronomy re-run needs the kernel's
path and has no mutant here.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "script_rerun_audit_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ("a third git-history script", "== [29, 9, 14, 2]", "== [29, 9, 14, 3]"),
    ("all 54 ran", 'sum(s == "ran" for s, _ in lines) == 53', 'sum(s == "ran" for s, _ in lines) == 54'),
    ("totient off at 1999", "totient_product_formula(n) == sympy.totient(n) for n", "totient_product_formula(n) == sympy.totient(n) + (n == 1999) for n"),
    ("ciphertext 2558", "pow(42, 65537, n) == 2557", "pow(42, 65537, n) == 2558"),
    ("419 as trinity", 'r419["twin_prime"] and', 'r419["trinity"] and'),
    ("a G5 field dropped", '"halt_check", "dac_check_status"', '"dac_check_status"'),
    ("a name that does not exist", "hasattr(importlib.import_module(m), a)", "hasattr(importlib.import_module(m), a + '_x')"),
    ("chart pairs in the old order", "assert first == (CHART", "assert second == (CHART"),
    ("temperature expected", '== {"model", "max_tokens", "messages"}', '== {"model", "max_tokens", "messages", "temperature"}'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_script_rerun_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new), encoding="utf-8")
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=200)
    finally:
        f.unlink()
    return label, r.returncode != 0 and "AssertionError" in r.stderr


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=200)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
