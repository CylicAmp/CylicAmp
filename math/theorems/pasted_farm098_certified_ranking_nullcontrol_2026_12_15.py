# CLASS: AUDIT
"""
Null-control for pasted_farm098_certified_ranking_audit_2026_12_15.py: one change per mutant (a pathway count +1, the 128 row at 128 bits, 65.98%,
208 digits, the remainder bound 8/4 for 9/4, exact powers compared by <= instead of ==, 1,069 equal cases, the adversarial truth flipped, and the
tool's enclosure moved up one unit); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_farm098_certified_ranking_audit_2026_12_15.py"
AUDIT = SRC.read_text()
IMP = "from tools.certified_compare import compare, exact_equal, iroot, ln_enclosure  # noqa: E402"
SHIFT = ("import tools.certified_compare as CC  # noqa: E402\n_o = CC.ln_enclosure\n"
         "CC.ln_enclosure = lambda x, W: (lambda t: (t[0] + 1, t[1] + 1))(_o(x, W))\n" + IMP)
MUTANTS = [
    ("equal base 617", '"equal base": 616}', '"equal base": 617}'),
    ("128 at 128 bits", "128: 256,", "128: 128,"),
    ("65.98%", "== 65.99", "== 65.98"),
    ("208 digits", "len(str(2 ** 694 - 1)) == 209", "len(str(2 ** 694 - 1)) == 208"),
    ("bound 8/4", "mpmath.mpf(9) / 4 * z", "mpmath.mpf(8) / 4 * z"),
    ("<= for ==", "truth = pa == q ** B", "truth = pa <= q ** B"),
    ("1,069 equal", "assert eq == 1068", "assert eq == 1069"),
    ("adversarial truth flipped", "wrong += s != sign", "wrong += s != -sign"),
    ("enclosure up one unit", IMP, SHIFT),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_farm098_m%d.py" % i)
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
