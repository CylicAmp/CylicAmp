# CLASS: AUDIT
"""
Null-control for pasted_layer4_collatz_tail_graph_audit_2026_12_15.py: one change per mutant (a fully reachable disagreement expected, the
threshold with one more factor of 2, 1,831 odd-step checks, T(2^(k+1) - 1) = 3 2^k + 1, the B recurrence with 2^(j+1), the DP keeping the smallest
B, B = 349 on EOEOEOEO, M = 1 at L = 8, Karp with max for min, and the walk bound without the |V| - 1 transient); each copy must fail with an
AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_layer4_collatz_tail_graph_audit_2026_12_15.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("reachable disagreement", "== (365, 0)", "== (365, 1)"),
    ("threshold 2^(q+1)", "(3 ** pp < 2 ** qq)", "(3 ** pp < 2 ** (qq + 1))"),
    ("1,831 checks", "checks == 1830", "checks == 1831"),
    ("3 2^k + 1", "T(x) == 3 * 2 ** k - 1", "T(x) == 3 * 2 ** k + 1"),
    ("B with 2^(j+1)", "        B = 3 ** s * B + s * 2 ** j", "        B = 3 ** s * B + s * 2 ** (j + 1)"),
    ("DP keeps smallest B", "if key not in nxt or val > nxt[key]", "if key not in nxt or val < nxt[key]"),
    ("B = 349", "affine([0, 1] * 4) == (4, 350)", "affine([0, 1] * 4) == (4, 349)"),
    ("M = 1 at L = 8", "[2, 2, 7, 2, 3, 2, 2]", "[2, 2, 7, 2, 3, 1, 2]"),
    ("Karp max for min", "m = min(Fraction", "m = max(Fraction"),
    ("no transient", "assert top <= lam * steps + n - 1", "assert top <= lam * steps"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_layer4_m%d.py" % i)
    try:
        f.write_text(AUDIT.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=600)
    finally:
        f.unlink()
    if r.returncode == 0 or "AssertionError" not in r.stderr:
        survived.append(label)
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=600)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
