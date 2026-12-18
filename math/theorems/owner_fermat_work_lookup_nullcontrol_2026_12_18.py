# CLASS: AUDIT
"""
Null-control for owner_fermat_work_lookup_audit_2026_12_18.py: one change per mutant (the owner's last group 62+12+4+3, Fermat's
identity taken at p - 1, the Carmichael search stopped before 41041, a factor root changed, 37 taken as a Fermat base for 29341, the
Fermat list started at F1, the period counted from n = 0, F6 taken equal to F2, the 137-map orbit broken, the 4n + 3 class used,
the old Goldilocks label, the old T106 wording, 341 taken as a base-3 pseudoprime); each must fail with an AssertionError; the
unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "owner_fermat_work_lookup_audit_2026_12_18.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ("last group 62+12+4+3", "(62, 12, 4, 2)", "(62, 12, 4, 3)"),
    ("identity at p - 1", "pow(2, p, p) == 2 % p", "pow(2, p - 1, p) == 2 % p"),
    ("search stops before 41041", "range(3, 41042)", "range(3, 41041)"),
    ("a factor root changed", "29341: ([13, 37, 61], [4, 1, 7], 1)", "29341: ([13, 37, 61], [4, 1, 6], 1)"),
    ("37 as a base for 29341", "pow(37, 29340, 29341) != 1", "pow(37, 29340, 29341) == 1"),
    ("Fermat list from F1", "FERMAT = [2 ** (2 ** n) + 1 for n in range(5)]", "FERMAT = [2 ** (2 ** n) + 1 for n in range(1, 5)]"),
    ("period from n = 0", "cycle[(n - 2) % 6]", "cycle[n % 6]"),
    ("F6 equal to F2", "fermat_mod37(6) == fermat_mod37(12) == 13 != fermat_mod37(2) == 17", "fermat_mod37(6) == fermat_mod37(2)"),
    ("orbit broken", "(35 * 26) % 37 == 22", "(35 * 26) % 37 == 17"),
    ("4n + 3 class", "range(1, 1002, 4)", "range(3, 1002, 4)"),
    ("old Goldilocks label", "'\"F0\": 3' in gold", "'\"F0\": 5' in gold"),
    ("old T106 wording", '"map onto four named classes" in t106', '"map onto distinct named" in t106'),
    ("341 base 3", "pow(3, 340, 341) != 1", "pow(3, 340, 341) == 1"),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_fermat_lookup_m%d.py" % i)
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
