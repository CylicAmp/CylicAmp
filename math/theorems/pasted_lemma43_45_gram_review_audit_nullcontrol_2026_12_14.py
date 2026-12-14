# CLASS: AUDIT
"""
Null-control for pasted_lemma43_45_gram_review_audit_2026_12_14.py: one change per mutant (the spectral variance with 17892, Lemma 45's
off-diagonal divided by n instead of n - 1, the variance identity with lambda_par, the base-100 ledger value, the whole-number rule
B leaves 2 by 3, the base-36 fraction over 3); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_lemma43_45_gram_review_audit_2026_12_14.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("17892 for 17982", "assert F(17982, 6) * F(14, 3) == 13986", "assert F(17892, 6) * F(14, 3) == 13986"),
    ("off-diagonal over n", "off = F(M * (R * R - W), n - 1)", "off = F(M * (R * R - W), n)"),
    ("identity with lambda_par", "assert variance(ys) == lq / len(A_)", "assert variance(ys) == lp / len(A_)"),
    ("base 100 as 153,999,864", "100: 153999846}", "100: 153999864}"),
    ("whole when B leaves 2", "== (B % 3 == 1)", "== (B % 3 == 2)"),
    ("base 36 over 3", "assert var365(36) == F(22860950, 9)", "assert var365(36) == F(22860950, 3)"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_gram_m%d.py" % i)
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
