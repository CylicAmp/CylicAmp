# CLASS: AUDIT
"""
Null-control for owner_rh_route_vs_alpoge_2026_12_13.py: one change per mutant (the node count 37 in the edge identity, a measured ratio,
the "proved in the repository" verdict, the Parseval factor 37/36); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "owner_rh_route_vs_alpoge_2026_12_13.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("edge identity 36", "assert edge == 37 * sum(", "assert edge == 36 * sum("),
    ("ratio 0.0329", "[0.0328, 0.00984, 0.00293, 0.00139]", "[0.0329, 0.00984, 0.00293, 0.00139]"),
    ("proved: right", '"the bound for every x is proved in the repository": "wrong"', '"the bound for every x is proved in the repository": "right"'),
    ("Parseval 1", "abs(E - 37 / 36 * Psum)", "abs(E - 1 * Psum)"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_owner_rh_m%d.py" % i)
    try:
        f.write_text(AUDIT.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=300)
    finally:
        f.unlink()
    if r.returncode == 0 or "AssertionError" not in r.stderr:
        survived.append(label)
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=300)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
