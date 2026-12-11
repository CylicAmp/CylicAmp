# CLASS: AUDIT
"""
Null-control for pasted_harvest056_gl2_z9_kernel_audit_2026_12_11.py (same date): each mutant changes ONE constant (det T, T^-1, the mod-9 reduction of the product, the involution counts of C and 2O,
the orbit table, the complement count, |B_60|, the Psi coefficient, |G_45 meet K|, the image of G_45 mod 3, the matrix M) in a scratch copy; the copy must exit with an AssertionError.
The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_harvest056_gl2_z9_kernel_audit_2026_12_11.py").read_text()
MUTANTS = [
    ("det T = 8 (the paste's value)", "assert det(M) == 1 and det(T) == 1 and", "assert det(M) == 1 and det(T) == 8 and"),
    ("T^-1 = the paste's [[1, 7], [6, 7]]", "assert Tinv == ((8, 2), (3, 2))", "assert Tinv == ((1, 7), (6, 7))"),
    ("product reduces to [[1, 3], [0, 1]]", "red(raw, 9) == ((8, 6), (0, 8))", "red(raw, 9) == ((1, 3), (0, 1))"),
    ("C has 12 involutions", "assert len(invol) == 13", "assert len(invol) == 12"),
    ("2O has no involution", "== [(r2(-1), Z, Z, Z)]", "== []"),
    ("split orbit Q = 2", "12: (1, 4), 6: (2, 8)}", "12: (2, 4), 6: (2, 8)}"),
    ("one complement", "assert len(complements) == 27 == len(conjugates)", "assert len(complements) == 1 == len(conjugates)"),
    ("|B_60| = 30", "assert len(B60) == 27 and", "assert len(B60) == 30 and"),
    ("Psi coefficient 36 -> 46", "(40 * a + 45 * b + 36 * c) % 60", "(40 * a + 45 * b + 46 * c) % 60"),
    ("|G_45 meet K| = 1", "and len(meet) == 3", "and len(meet) == 1"),
    ("G_45 mod 3 has order 48", "assert len({red(X, 3) for X in G45}) == 16", "assert len({red(X, 3) for X in G45}) == 48"),
    ("M = [[2, 4], [6, 7]]", "M, T = ((2, 4), (6, 8)), ((2, 7), (6, 8))", "M, T = ((2, 4), (6, 7)), ((2, 7), (6, 8))"),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        f = tmp / ("m%d.py" % i)
        f.write_text(AUDIT.replace(old, new))
        procs.append((label, subprocess.Popen([sys.executable, str(f)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)))
    survived = []
    for label, p in procs:
        _, err = p.communicate(timeout=600)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    f = tmp / "unchanged.py"
    f.write_text(AUDIT)
    r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=600)
    assert r.returncode == 0 and "all assertions passed" in r.stdout, r.stderr[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
