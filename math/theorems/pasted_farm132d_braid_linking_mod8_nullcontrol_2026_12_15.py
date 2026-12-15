# CLASS: AUDIT
"""
Null-control for pasted_farm132d_braid_linking_mod8_audit_2026_12_15.py: one change per mutant (the braid relation with a sign flipped, 383
states, 1,537 edges, 190 two-component states, the order step read as 384, the formula with a = 1 mod 4, C_0 = sigma_2 sigma_1, L = N, the
criterion 4 | N, the bound F_(L+2), the labels (F_2, F_1) accepted, rho(Z) = I, Z^2 adding 4 to v_2, 2,689 kernel words, the two words equal,
W with lk 1, W mod 8 with d = 3); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_farm132d_braid_linking_mod8_audit_2026_12_15.py"
RUN = SRC.read_text()
MUTANTS = [
    ("braid relation sign", "== ((0, 1), (-1, 0))", "== ((0, 1), (1, 0))"),
    ("383 states", "assert len(SL8) == 384 == len(STATES)", "assert len(SL8) == 383 == len(STATES)"),
    ("1,537 edges", "assert edges == 384 * 4 == 1536", "assert edges == 384 * 4 == 1537"),
    ("190 two-component", "assert len(TWO) == 192 == 3 * (384 // 6)", "assert len(TWO) == 190 == 3 * (384 // 6)"),
    ("order step 384", "== 192 != 384 ==", "== 384 != 192 =="),
    ("formula a = 1 mod 4", "(c % 4 == 0 and a % 4 == 3)) % 4, M", "(c % 4 == 0 and a % 4 == 1)) % 4, M"),
    ("C_0 = sigma_2 sigma_1", "C = {0: mul(A, B), 1: B}", "C = {0: mul(B, A), 1: B}"),
    ("L = N", "L = 2 * N // gcd(2, N)", "L = N"),
    ("criterion 4 | N", "== (N % 8 == 0), N", "== (N % 4 == 0), N"),
    ("bound F_(L+2)", "assert MAXE == [fib(L + 1) for L in range(13)], MAXE", "assert MAXE == [fib(L + 2) for L in range(13)], MAXE"),
    ("labels (F_2, F_1) accepted", "assert (1, 0) != (fib(2), fib(1))", "assert (1, 0) == (fib(2), fib(1))"),
    ("rho(Z) = I", "assert MZ == ((-1, 0), (0, -1)) and eZ == 6", "assert MZ == ((1, 0), (0, 1)) and eZ == 6"),
    ("Z^2 adds 4", "[2][2] == 8", "[2][2] == 4"),
    ("2,689 kernel words", "assert NKER == NTRIV == 2688", "assert NKER == NTRIV == 2689"),
    ("words equal", "assert w1 != w2 and", "assert w1 == w2 and"),
    ("W lk 1", "(vW[2] // 2) % 4 == 3, (MW", "(vW[2] // 2) % 4 == 1, (MW"),
    ("W mod 8 d = 3", "assert W8 == ((7, 1), (2, 5))", "assert W8 == ((7, 1), (2, 3))"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert RUN.count(old) == 1, label
    f = SRC.parent / ("_nc_farm132d_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=120)
    finally:
        f.unlink()
    if r.returncode == 0 or "AssertionError" not in r.stderr:
        survived.append(label)
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=120)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
