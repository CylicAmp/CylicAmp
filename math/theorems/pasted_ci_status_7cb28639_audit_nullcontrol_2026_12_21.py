# CLASS: AUDIT
"""
Null-control for pasted_ci_status_7cb28639_audit_2026_12_21.py: one change per mutant (a Lean file among the commit's files, an RH search
that matches "theorem", WALK_PLACE_THREE missing from the theorem list, an extra #print axioms line expected, two sorry in proofs, the walk
rule at place 1, one pair fewer, A007508 at 10^6 = 8170, the toolchain v4.15.0); each copy must fail with an AssertionError (the commit-files
mutant only where the history is present); the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_ci_status_7cb28639_audit_2026_12_21.py"
RUN = SRC.read_text(encoding="utf-8")
ROOT = SRC.parents[2]
MUTANTS = [
    ('RH search matches theorem', 'r"riemann|zeta"', 'r"riemann|zeta|theorem"'),
    ('WALK_PLACE_THREE missing', '"TWIN_CENTER_DIV6", "WALK_PLACE_THREE"],\n', '"TWIN_CENTER_DIV6"],\n'),
    ('extra #print axioms expected', '["EGOR." + x for x in', '["EGOR.gi"] + ["EGOR." + x for x in'),
    ('two sorry', '== sum(t.count("`sorry`") for t in ORIG3_TEXT.values()) == 1', '== sum(t.count("`sorry`") for t in ORIG3_TEXT.values()) == 2'),
    ('walk at place 1', 'assert all(n % 3 == 0 for n in PAIRS)', 'assert all(n % 3 == 1 for n in PAIRS)'),
    ('one pair fewer', 'assert len(PAIRS) == 14870', 'assert len(PAIRS) == 14869'),
    ('A007508 8170', '+ 1 == 8169', '+ 1 == 8170'),
    ('toolchain v4.15.0', '"leanprover/lean4:v4.14.0"', '"leanprover/lean4:v4.15.0"'),
]
r = subprocess.run(["git", "cat-file", "-e", "7cb28639c5e46145a9270501c665d8858664481b"], capture_output=True, cwd=ROOT)
if r.returncode == 0:                                                           # history present: the commit-files check runs
    MUTANTS.append(('a Lean file in the commit', 'COMMIT_FILES = ["records/HANDOFF', 'COMMIT_FILES = ["lean/CylicAmp.lean", "records/HANDOFF'))


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_cistatus_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new), encoding="utf-8")
        p = subprocess.run([sys.executable, "-B", str(f)], capture_output=True, text=True, timeout=600)
    finally:
        f.unlink()
    return label, p.returncode != 0 and "AssertionError" in p.stderr


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
p = subprocess.run([sys.executable, "-B", str(SRC)], capture_output=True, text=True, timeout=600)
assert p.returncode == 0 and "pasted CI status" in p.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
