# CLASS: AUDIT
"""
Null-control for egor_skills_through_egor_2026_12_15.py: one change per mutant (one more inherited row, name checks against a folder list
missing its first skill, a description floor no skill meets, a reference to a skill that does not exist, a ninth dispatch skill that
audit-chain does not name, no gitignored path allowed, 31 documented commands, dangling-cite read as exit 0, a FARM 128-D evidence file that
is not there, a skill that is not one); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "egor_skills_through_egor_2026_12_15.py"
RUN = SRC.read_text()
MUTANTS = [
    ("one more inherited row", "assert checked == (18, 4, 45921)", "assert checked == (18, 4, 45922)"),
    ("folder list short", "FOLDERS = sorted(p.parent.name for p in SKD.glob(\"*/SKILL.md\"))",
     "FOLDERS = sorted(p.parent.name for p in SKD.glob(\"*/SKILL.md\"))[1:]"),
    ("description floor 4000", "length(description) < 40\")", "length(description) < 4000\")"),
    ("phantom reference", "REFS.append((name, o))", "REFS.append((name, o + \"-x\"))"),
    ("ninth dispatch skill", "\"theorem-build\", \"claim-grade\"]", "\"theorem-build\", \"claim-grade\", \"sibling-sweep\"]"),
    ("no gitignored path allowed", "ALLOWED_ABSENT = {\"owner_work/messages/\"}", "ALLOWED_ABSENT = set()"),
    ("31 commands", "assert NRUN >= 30 and", "assert NRUN >= 31 and"),
    ("dangling read as 0", "assert drc == (1 if nd > 0 else 0)", "assert drc == 0"),
    ("missing evidence file", "\"records/gf37_audit_farm128d_2026_12_15.txt\")]", "\"records/gf37_audit_farm128d_2026_12_16.txt\")]"),
    ("not a skill", "(5, \"null-control\", \"14 of 14 mutants fail\"", "(5, \"null-controls\", \"14 of 14 mutants fail\""),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert RUN.count(old) == 1, label
    f = SRC.parent / ("_nc_egorskills_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=900)
    finally:
        f.unlink()
    if r.returncode == 0 or "AssertionError" not in r.stderr:
        survived.append(label)
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=900)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
