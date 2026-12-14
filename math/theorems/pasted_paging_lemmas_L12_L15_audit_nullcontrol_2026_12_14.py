# CLASS: AUDIT
"""
Null-control for pasted_paging_lemmas_L12_L15_audit_2026_12_14.py: one change per mutant (the warm-rescue distance, the conservation identity,
the DP's min -> max, FIFO's anomaly, the ledger difference); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_paging_lemmas_L12_L15_audit_2026_12_14.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("rescue at d = k - 1", "assert prev_m - m == sum(1 for d in ds if d == k)", "assert prev_m - m == sum(1 for d in ds if d == k - 1)"),
    ("evictions = misses - k", "assert pev == pm - min(k, D) and", "assert pev == pm - k and"),
    ("DP max", "return 1 + min(best(i + 1, (cache - {v}) | {p}) for v in cache)", "return 1 + max(best(i + 1, (cache - {v}) | {p}) for v in cache)"),
    ("FIFO 9 and 9", "(fifo(B, 3)[0], fifo(B, 4)[0]) == (9, 10)", "(fifo(B, 3)[0], fifo(B, 4)[0]) == (9, 9)"),
    ("ledger 246307", "== (132, 246308)", "== (132, 246307)"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_paging_m%d.py" % i)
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
