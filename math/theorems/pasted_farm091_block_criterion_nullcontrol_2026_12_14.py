# CLASS: AUDIT
"""
Null-control for pasted_farm091_block_criterion_audit_2026_12_14.py: one change per mutant (S -912, the cross term's sign, the maximum at r = 6,
at most 7 blocks a scale, the use count (9 - j mod 9) L, the zero rule at v_p = 0 mod 3 instead of 2, the rise one unit lower in the last digit,
the correlation identity without its factor 2); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_farm091_block_criterion_audit_2026_12_14.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("S -912", '"S": -913,', '"S": -912,'),
    ("cross term sign", '"cross": -86065403912368,', '"cross": 86065403912368,'),
    ("max at r = 6", '"maxE_r": 7,', '"maxE_r": 6,'),
    ("7 blocks a scale", "assert dig <= 8 ", "assert dig <= 7 "),
    ("use (9 - j mod 9) L", "assert use[r] == [(8 - j % 9) * L", "assert use[r] == [(9 - j % 9) * L"),
    ("zero rule shifted", "view[(v % 3) == 0] = 0", "view[(v % 3) == 1] = 0"),
    ("rise last digit", '"rise_pct": 62.64786686060219,', '"rise_pct": 62.64786686060218,'),
    ("identity without 2", "assert SQ[r] == SQ[0] + 2 * corr", "assert SQ[r] == SQ[0] + corr"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_farm091_m%d.py" % i)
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
