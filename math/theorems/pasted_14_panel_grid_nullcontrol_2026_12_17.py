# CLASS: AUDIT
"""
Null-control for pasted_14_panel_grid_audit_2026_12_17.py: one change per mutant (panel counts compared the wrong way round, the
centre taken as column 4, the hash taken over rows joined by newlines, the mirror of column c taken as 9 - c, the all-R stretch
started one row early, the next row put into its own history, the next cell put into its own neighbourhood, one horizontal edge per
row left out, diagonal neighbours counted as adjacent, rows counted without their first cell, 115 taken as prime, a tracked image
path required); each must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_14_panel_grid_audit_2026_12_17.py"
RUN = SRC.read_text()
MUTANTS = [
    ("panel counts reversed", '!= p["counts"]', '== p["counts"]'),
    ("centre is column 4", 'CENTRE = "".join(r[4] for r in FLAT)', 'CENTRE = "".join(r[3] for r in FLAT)'),
    ("hash with newlines", 'hashlib.sha256("".join(FLAT).encode()).hexdigest() == target',
     'hashlib.sha256("\\n".join(FLAT).encode()).hexdigest() == target'),
    ("mirror 9 - c", "r[(10 - c) - 1]", "r[(9 - c) - 1]"),
    ("all-R one row early", 'CENTRE[251:] == "R" * 1149', 'CENTRE[250:] == "R" * 1150'),
    ("next row in its history", "nxt[tuple(p[i - k:i])].add(p[i])", "nxt[tuple(p[i - k:i + 1])].add(p[i])"),
    ("next cell in its neighbourhood", "tab[key].add(b[i])", "tab[(key, b[i])].add(b[i])"),
    ("one edge per row left out", "if c < 8:", "if c < 7:"),
    ("diagonals adjacent", "(a, b - 1))", "(a, b - 1), (a + 1, b + 1))"),
    ("rows without first cell", "ROWS = Counter(FLAT)", "ROWS = Counter(r[1:] for r in FLAT)"),
    ("115 prime", "not is_prime(115)", "is_prime(115)"),
    ("image path required", '"1000280931" in f]', '"1000280931" not in f]'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_grid14_m%d.py" % i)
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
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
