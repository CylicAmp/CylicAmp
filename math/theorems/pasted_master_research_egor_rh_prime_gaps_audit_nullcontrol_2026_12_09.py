# CLASS: AUDIT
"""
Null-control for pasted_master_research_egor_rh_prime_gaps_audit_2026_12_09.py (same date). An assertion in that audit is evidence only if it can fail.
Here each mutant changes ONE constant of the audit to a wrong value (an offset, a residue, the stored fraction, a window count, the cover size, a
lift, a bridge, a digital root, a coefficient, an exponent, ...) in a scratch copy of the layout (tools/, records/, math/lemmas linked), and the copy must
exit with an AssertionError. A mutant that left the audit green would mean the assertion did not depend on that constant. The unchanged file must pass
in the same layout.
One mutant class is NOT here on purpose: a change in the stored fraction below the 16th digit (equivalent for every check that can be made without the generator).
"""
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT = (ROOT / "math" / "theorems" / "pasted_master_research_egor_rh_prime_gaps_audit_2026_12_09.py").read_text()

MUTANTS = [
    ("W37 diameter 168 -> 169", "152, 156, 158,\n       162, 168]", "152, 156, 158,\n       162, 169]"),
    ("W37 survivor 77 dropped", "S37 = [41, 59, 71, 77, 125,", "S37 = [41, 59, 71, 125,"),
    ("W39 survivor 665 -> 664", "515, 569, 659, 665]\nassert", "515, 569, 659, 664]\nassert"),
    ("progression 77 + 222 m: 7 + 6m -> 7 + 5m", "== 37 * (7 + 6 * m)", "== 37 * (7 + 5 * m)"),
    ("stored fraction leading digits", "NUM = 3640282477", "NUM = 3640282478"),
    ("stored fraction digit dropped", "168624800\nQ =", "16862480\nQ ="),
    ("window count 95645 -> 95646", "(201, 100000): (95645, 4155)", "(201, 100000): (95646, 4155)"),
    ("first-window minimum 1862 -> 1861", "(95645, 1647, 232, 215, 215, 1862)", "(95645, 1647, 232, 215, 215, 1861)"),
    ("bridge 19428 -> 19429", "assert a == (19428, 2603822)", "assert a == (19429, 2603822)"),
    ("lift 787 -> 788", "EV.lift(37, 2) == (787, 1332)", "EV.lift(37, 2) == (788, 1332)"),
    ("unclassified prime 1947 -> 1949", "assert 1947 in un and", "assert 1949 in un and"),
    ("adjacent sum 103 -> 104", "== [52, 72, 92, 112, 132, 152, 172, 103]", "== [52, 72, 92, 112, 132, 152, 172, 104]"),
    ("pair interaction coefficient 15 -> 14", "+ 15 * pw(2) * pw(4)", "+ 14 * pw(2) * pw(4)"),
    ("Mersenne exponent 5233 -> 521 (a Mersenne prime)", "for p in (1033, 1327, 1489, 2111, 5233):", "for p in (1033, 1327, 1489, 2111, 521):"),
    ("pasted phi^alpha 2.287 taken as right", "assert abs(phi_alpha - 1.9449324) < 1e-6 and abs(phi_alpha - 2.287) > 0.3",
     "assert abs(phi_alpha - 2.287) < 1e-6 and abs(phi_alpha - 2.287) > 0.3"),
    ("pasted OF 2.487 taken as right", "assert abs(OF - 2.8004755) < 1e-6 and abs(OF - 2.487) > 0.3", "assert abs(OF - 2.487) < 1e-6 and abs(OF - 2.487) > 0.3"),
    ("zero spacing: n = 167 -> 200", "== 167", "== 200"),
]

with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    procs = []

    def layout(name, text):
        d = tmp / name
        (d / "math" / "theorems").mkdir(parents=True)
        os.symlink(ROOT / "tools", d / "tools")
        os.symlink(ROOT / "math" / "lemmas", d / "math" / "lemmas")
        (d / "math" / "theorems" / "a.py").write_text(text)
        return subprocess.Popen([sys.executable, str(d / "math" / "theorems" / "a.py")], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    for i, (label, old, new) in enumerate(MUTANTS):
        assert AUDIT.count(old) == 1, (label, AUDIT.count(old))
        mutated = AUDIT.replace(old, new)
        assert mutated != AUDIT
        procs.append((label, layout("m%d" % i, mutated)))
    survived = []
    for label, p in procs:
        _, err = p.communicate(timeout=280)
        last = (err.strip().splitlines() or [""])[-1]
        if p.returncode == 0 or "AssertionError" not in last:
            survived.append((label, p.returncode, last[:120]))
    assert not survived, survived
    p0 = layout("unchanged", AUDIT)
    out, err = p0.communicate(timeout=280)
    assert p0.returncode == 0 and "all assertions passed" in out, err[-300:]
print("null-control: %d of %d single-constant mutants make the audit fail; the unchanged file passes in the same layout" % (len(MUTANTS), len(MUTANTS)))
