# CLASS: AUDIT
"""
Null-control for pasted_kaprekar_state_certificate_audit_2026_12_09.py (same date): each mutant changes ONE constant of that audit (a histogram entry, the state count, a rank-table row, the states or
numbers per rank, the mod-37 residues, the stray-p result, ...) in a scratch layout; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_kaprekar_state_certificate_audit_2026_12_09.py").read_text()
MUTANTS = [
    ("histogram 383 -> 384", "assert [hist[t] for t in range(8)] == [1, 383,", "assert [hist[t] for t in range(8)] == [1, 384,"),
    ("fixed points [0, 6174] -> [0, 6147]", "assert fixed == [0, 6174]", "assert fixed == [0, 6147]"),
    ("rank table row u = 6", "6: [5, 6, 0, 2, 3, 4, 3]", "6: [5, 6, 0, 2, 3, 4, 4]"),
    ("states per rank", "[(0, 1), (1, 3), (2, 12), (3, 10), (4, 10), (5, 10), (6, 8)]", "[(0, 1), (1, 3), (2, 12), (3, 10), (4, 10), (5, 11), (6, 7)]"),
    ("numbers per rank", "(2, 2400), (3, 1272), (4, 1518), (5, 1656), (6, 2184)]                      # numbers per rank", "(2, 2400), (3, 1272), (4, 1518), (5, 1656), (6, 2185)]                      # numbers per rank"),
    ("384 numbers in state (6, 2)", "assert st[(6, 2)] == 384", "assert st[(6, 2)] == 385"),
    ("mod 37 residues of v = 0..9", "{0, 16, 32, 11, 27, 6, 22, 1, 17, 33}", "{0, 16, 32, 11, 27, 6, 22, 1, 17, 34}"),
    ("6174 mod 37 = 32 -> 33", "6174 % 37 == 32 ==", "6174 % 37 == 33 =="),
    ("the stray p exits 1 -> 0", "assert code == 1 and err == \"NameError: name 'p' is not defined\"", "assert code == 0 and err == \"NameError: name 'p' is not defined\""),
    ("iterations(n) = rank + 1 -> rank", "assert t_of[n] == rank[state(n)] + 1", "assert t_of[n] == rank[state(n)]"),
    ("maximum 7 -> 6", "max(hist) == 7 and 8 not in hist", "max(hist) == 6 and 8 not in hist"),
    ("ledger rows 55 -> 54", "assert len(back) == 55", "assert len(back) == 54"),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)

    def layout(name, text):
        d = tmp / name
        (d / "math" / "theorems").mkdir(parents=True)
        (d / "records").mkdir()
        (d / "records" / "pasted_kaprekar_state_certificate_as_given_2026_12_09.py").write_text((ROOT / "records" / "pasted_kaprekar_state_certificate_as_given_2026_12_09.py").read_text())
        (d / "math" / "theorems" / "a.py").write_text(text)
        return subprocess.Popen([sys.executable, str(d / "math" / "theorems" / "a.py")], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        procs.append((label, layout("m%d" % i, AUDIT.replace(old, new))))
    survived = []
    for label, p in procs:
        _, err = p.communicate(timeout=280)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    p0 = layout("unchanged", AUDIT)
    out, err = p0.communicate(timeout=280)
    assert p0.returncode == 0 and "all assertions passed" in out, err[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
