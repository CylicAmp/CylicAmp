# CLASS: AUDIT
"""
Null-control for pasted_axis_orbits_64_states_audit_2026_12_10.py (same date): each mutant changes ONE choice of the construction (cell order, bit order, the state offset, complement, transpose,
the row lengths, the rectangle, the group, the Polya term, the fixed states) in a scratch copy; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_axis_orbits_64_states_audit_2026_12_10.py").read_text()
GIVEN_NAME = "pasted_axis_orbits_64_states_as_given_2026_12_10.json"
GIVEN_TEXT = (ROOT / "records" / GIVEN_NAME).read_text()
MUTANTS = [
    ("cell order: rows read right to left", "CELLS = [(i, j, 2 - i - j) for i in range(3) for j in range(3 - i)]", "CELLS = [(i, j, 2 - i - j) for i in range(3) for j in reversed(range(3 - i))]"),
    ("bits least significant first", 'bits = lambda x: format(x, "06b")', 'bits = lambda x: format(x, "06b")[::-1]'),
    ("state n = bits of n (no offset)", 'for n in (12, 19, 21, 44)}', 'for n in (13, 20, 22, 45)}'),
    ("complement = identity", "comp = lambda x: 63 - x", "comp = lambda x: x"),
    ("transpose = swap(i, k)", "transpose = lambda x: act((1, 0, 2), x)", "transpose = lambda x: act((2, 1, 0), x)"),
    ("rows 2, 2, 2", 'bits(x)[0:3].count("1"), bits(x)[3:5].count("1"), bits(x)[5:6].count("1")', 'bits(x)[0:2].count("1"), bits(x)[2:4].count("1"), bits(x)[4:6].count("1")'),
    ("rectangle 3 x 5", '"rectangular_3x6_fixed_zeros": 3 * 6 - 6', '"rectangular_3x6_fixed_zeros": 3 * 5 - 6'),
    ("axis group = rotations only", "PERMS = list(itertools.permutations(range(3)))", "PERMS = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]"),
    ("Polya middle term 3 -> 2", "+ 3 * (1 + t) ** 2 * (1 + t ** 2) ** 2 +", "+ 2 * (1 + t) ** 2 * (1 + t ** 2) ** 2 +"),
    ("fixed states", '== ["000000", "010110", "101001", "111111"]', '== ["000000", "010101", "101001", "111111"]'),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        d = tmp / ("m%d" % i)
        (d / "math" / "theorems").mkdir(parents=True)
        (d / "records").mkdir()
        (d / "records" / GIVEN_NAME).write_text(GIVEN_TEXT)
        (d / "math" / "theorems" / "a.py").write_text(AUDIT.replace(old, new))
        procs.append((label, subprocess.Popen([sys.executable, str(d / "math" / "theorems" / "a.py")], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)))
    survived = []
    for label, p in procs:
        _, err = p.communicate(timeout=120)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    d = tmp / "unchanged"
    (d / "math" / "theorems").mkdir(parents=True)
    (d / "records").mkdir()
    (d / "records" / GIVEN_NAME).write_text(GIVEN_TEXT)
    (d / "math" / "theorems" / "a.py").write_text(AUDIT)
    r = subprocess.run([sys.executable, str(d / "math" / "theorems" / "a.py")], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
