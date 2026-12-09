# CLASS: AUDIT
"""
Null-control for pasted_harvest046_digit_sum_ten_field_audit_2026_12_09.py (same date): each mutant changes ONE constant of that audit (an entry, a mirror sum or difference, a palindrome row, 1110, the sum 495,
the label string, the unequal mirror pair, the orbit of the centre, ...) in a scratch layout; the copy must exit with an AssertionError. The unchanged file must pass.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_harvest046_digit_sum_ten_field_audit_2026_12_09.py").read_text()
MUTANTS = [
    ("an entry 64 -> 65", "SEEDS = [19, 28, 37, 46, 55, 64, 73, 82, 91]", "SEEDS = [19, 28, 37, 46, 55, 65, 73, 82, 91]"),
    ("a label 31 -> 30", "LABELS = [1, 2, 31, 2, 31, 2, 31, 2, 31]", "LABELS = [1, 2, 31, 2, 31, 2, 30, 2, 31]"),
    ("mirror differences 72 -> 78", "[(110, 72), (110, 54), (110, 36), (110, 18), (110, 0)]", "[(110, 78), (110, 54), (110, 36), (110, 18), (110, 0)]"),
    ("palindrome row 464 -> 454", "(46, 464, 646)", "(46, 454, 646)"),
    ("1110 = 30 x 37 -> 31 x 37", "1110 == 30 * 37 == 111 * 10", "1110 == 31 * 37 == 111 * 10"),
    ("sum 495 -> 485", "sum(SEEDS) == 495 == 9 * 55", "sum(SEEDS) == 485 == 9 * 55"),
    ("the unequal mirror pair (19, 91) -> (28, 82)", "assert unequal == [(19, 91)]", "assert unequal == [(28, 82)]"),
    ("aba - bab at 19: -728 -> -738", "[-728, -546, -364, -182, 0] and [91", "[-738, -546, -364, -182, 0] and [91"),
    ("the centre's orbit SEED -> C9", 'assert orbit[55] == "SEED"', 'assert orbit[55] == "C9"'),
    ("the 3-digit Kaprekar fixed points", "== [0, 495]", "== [0, 459]"),
    ("both-prime seed 19 -> 37", "assert both_prime == [19]", "assert both_prime == [37]"),
]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)

    def layout(name, text):
        d = tmp / name
        (d / "math" / "theorems").mkdir(parents=True)
        (d / "records").mkdir()
        (d / "records" / "gf37_audit_harvest046_2026_12_09.txt").write_text((ROOT / "records" / "gf37_audit_harvest046_2026_12_09.txt").read_text())
        (d / "math" / "theorems" / "a.py").write_text(text)
        return subprocess.Popen([sys.executable, str(d / "math" / "theorems" / "a.py")], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    procs = []
    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        procs.append((label, layout("m%d" % i, text=AUDIT.replace(old, new))))
    survived = []
    for label, p in procs:
        _, err = p.communicate(timeout=120)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:100]))
    assert not survived, survived
    p0 = layout("unchanged", text=AUDIT)
    out, err = p0.communicate(timeout=120)
    assert p0.returncode == 0 and "all assertions passed" in out, err[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
