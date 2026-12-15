# CLASS: AUDIT
"""
Null-control for pasted_farm109_ghost_sieve_audit_2026_12_15.py: one change per mutant (63,422 rejected at L = 16, the largest repetition count
without the division by L, odd run nu_2(x - 1), r_L without the minus sign, the ceiling one more, the seventh power in the additive factor, the
integer bound without (a + 1), lifting by 2^(L+1), all-odd r_L = 2^L + 1, A076227(15) = 1296, 131,072 prefix words, (EO)^(L/2) as the survivor,
a ledger total of 863,739, and 96.78%); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_farm109_ghost_sieve_audit_2026_12_15.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("63,422 rejected", "16: (65536, 63421, 2114)", "16: (65536, 63422, 2114)"),
    ("k without / L", "k == nu2(val) // L, (w, x, k)", "k == nu2(val), (w, x, k)"),
    ("odd run nu_2(x - 1)", "assert k == nu2(x + 1)", "assert k == nu2(x - 1)"),
    ("r_L = +B/A", "    r = (-B * pow(A, -1, D)) % D", "    r = (B * pow(A, -1, D)) % D"),
    ("ceiling + 1", "v = B // (D - A)", "v = B // (D - A) + 1"),
    ("seventh power", "(6 * j + 4) ** 6 * j <= (6 * j + 3) ** 6 * (j + 1)", "(6 * j + 4) ** 7 * j <= (6 * j + 3) ** 7 * (j + 1)"),
    ("no (a + 1)", "x0 ** 6 * 3 ** (6 * a) * (a + 1)", "x0 ** 6 * 3 ** (6 * a)"),
    ("lift by 2^(L+1)", "assert r_of(w + (0,)) in (r, r + 2 ** L)", "assert r_of(w + (0,)) in (r, r + 2 ** (L + 1))"),
    ("all-odd 2^L + 1", "assert r_of((1,) * L) == 2 ** L - 1", "assert r_of((1,) * L) == 2 ** L + 1"),
    ("A076227(15) = 1296", "734, 1295, 2114]", "734, 1296, 2114]"),
    ("131,072 words", "assert nodes == 131070 == 2 ** 17 - 2", "assert nodes == 131072 == 2 ** 17"),
    ("(EO)^(L/2)", '[("OE" * (L // 2), 1, 1)]', '[("EO" * (L // 2), 1, 1)]'),
    ("ledger 863,739", "567644 == 863738", "567644 == 863739"),
    ("96.78%", "Fraction(9677, 100)", "Fraction(9678, 100)"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_farm109_m%d.py" % i)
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
