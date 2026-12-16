# CLASS: AUDIT
"""
Null-control for owner_42x67_long_multiplication_audit_2026_12_16.py: one change per mutant (the second row without its place shift, 284
for 294, a wrong carry, a wrong digit in the column sum, the reverse order, casting out nines and elevens, 61 for 67, the residue of 2814,
a twin claim for 67, the search pattern without its trailing digit boundary, the MISSING log taken out of the skip list, the citation rule turned off, a wrong Rule 30 CSV
row, a file count the scan cannot reach, 108 for 67 + 42); each copy must fail with an AssertionError; the unchanged file passes. The
transcript check runs only where the transcript is (not in CI), so no mutant targets it.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "owner_42x67_long_multiplication_audit_2026_12_16.py"
RUN = SRC.read_text()
MUTANTS = [
    ("second row unshifted", "row2 = a * tens * 10", "row2 = a * tens"),
    ("284 for 294", "assert row1 == 294", "assert row1 == 284"),
    ("carry", "4 * 7 + c0 == 29", "4 * 7 + c0 == 28"),
    ("column sum digit", "assert out == [4, 1, 8, 2]", "assert out == [4, 1, 8, 3]"),
    ("reverse order", "134 + 2680 == 2814", "134 + 2680 == 2824"),
    ("casting out nines", "dr(2814) == 6", "dr(2814) == 7"),
    ("casting out elevens", "2814 % 11 == 9", "2814 % 11 == 8"),
    ("61 for 67", "2814 == 2 * 3 * 7 * 67", "2814 == 2 * 3 * 7 * 61"),
    ("residue of 2814", "(2814, 2)]", "(2814, 3)]"),
    ("67 twin", '"twin=False cousin=True sexy=True"', '"twin=True cousin=True sexy=True"'),
    ("no trailing boundary", r'2520 ?\+ ?294)([^0-9]|$)"', r'2520 ?\+ ?294)()"'),
    ("MISSING log scanned", '    "records/MISSING_AND_OPEN_2026_12_09.md",\n', ""),
    ("citation rule off", 'CITES = "owner_42x67_long_multiplication_audit"', 'CITES = "no file names this"'),
    ("csv row", '"76,65,11,5413,2814,65,36"', '"76,65,11,5413,2814,65,37"'),
    ("file count", "assert scanned > 1000", "assert scanned > 5000"),
    ("67 + 42", '"67+42 = 109" in ladder', '"67+42 = 108" in ladder'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_owner42x67_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=200)
    finally:
        f.unlink()
    return label, r.returncode != 0 and "AssertionError" in r.stderr


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=200)
assert r.returncode == 0 and "= 42 x 67: right" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
