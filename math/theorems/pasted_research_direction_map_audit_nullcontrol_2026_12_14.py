# CLASS: AUDIT
"""
Null-control for pasted_research_direction_map_audit_2026_12_14.py: one change per mutant (the 137-map multiplier 26 -> 10 in the
orbit build, the prime count, the Hasse bound 4 x 37 -> 4 x 31 (4 x 36 = 144 = 12^2 is still met by the largest |a| = 12), the number of orbit characters, the parity rule a = chi(-1) swapped,
the twin count); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_research_direction_map_audit_2026_12_14.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("orbit set from x -> 6x", "orbits = {frozenset({x, 26 * x % Q, 26 * 26 * x % Q}) for x in range(1, Q)}",
     "orbits = {frozenset({x, 6 * x % Q, 6 * 6 * x % Q}) for x in range(1, Q)}"),
    ("78,498 primes", "assert n_primes == 78497", "assert n_primes == 78498"),
    ("Hasse with q = 31 (2 sqrt 31 = 11.1 < 12)", "assert (N - 38) ** 2 <= 4 * 37", "assert (N - 38) ** 2 <= 4 * 31"),
    ("orbit characters every 4th", "assert orbit_chars == list(range(0, 36, 3)) and len(orbit_chars) == 12",
     "assert orbit_chars == list(range(0, 36, 4)) and len(orbit_chars) == 9"),
    ("parity swapped", "    a = 0 if par == 1 else 1\n", "    a = 1 if par == 1 else 0\n"),
    ("8,168 twins", "assert twins == 8169", "assert twins == 8168"),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_map_m%d.py" % i)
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
