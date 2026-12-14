# CLASS: AUDIT
"""
Null-control for egor_twin_primes_199_109_2026_12_14.py: one change per mutant (the engine's edge count, the run step 90 -> 810, the
chain count 52 -> 51, the mod-7 proof with four pairs, a V7.3 root, the root with dr(9) = 0, L(11) at the wrong index); each copy
must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "egor_twin_primes_199_109_2026_12_14.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("edges 17", "(6, 18, 10, 18, 0)", "(6, 18, 10, 17, 0)"),
    ("run step 810", "low = [17 + 90 * t for t in range(4)]", "low = [17 + 810 * t for t in range(4)]"),
    ("51 chains", "len(chains) == 52", "len(chains) == 51"),
    ("four pairs by 7", "{(r + 90 * k) % 7 for k in range(5)} | {(r + 2 + 90 * k) % 7 for k in range(5)}",
     "{(r + 90 * k) % 7 for k in range(4)} | {(r + 2 + 90 * k) % 7 for k in range(4)}"),
    ("199 split roots 1 | 3", "199: (418, 4218, 228, 190, 3, 1)", "199: (418, 4218, 228, 190, 1, 3)"),
    ("root with dr(9) = 0", "return 0 if x == 0 else 1 + (x - 1) % 9", "return x % 9"),
    ("L(10) = 199", "luc[11] == 199", "luc[10] == 199"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_tw199_m%d.py" % i)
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
