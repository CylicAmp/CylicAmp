# CLASS: AUDIT
"""
Null-control for github_work_inventory_audit_2026_12_16.py: one change per mutant; each copy must fail with an AssertionError; the
unchanged file passes. The working-tree mutants (a loss-list file at its old top-level path, 21 entries, the loss date, the tls source
file, the T423 line, the negative T423 check, a file count above the tree) run everywhere. The history mutants (2,816 commits, 559 in
October, 445 after main, the missing file version, 2,724 overwritten commits, no differing copy, a search pattern that matches) run only
where the full clone and the 15 fetched old tips are present -- the audit skips those checks in CI, so a mutant there would survive.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "github_work_inventory_audit_2026_12_16.py"
ROOT = SRC.parents[2]
RUN = SRC.read_text()
MUTANTS = [
    ("dashboard at old path", '"visuals/432_dashboard.html", "visuals/phi_dashboard.html",', '"visuals/432_dashboard.html", "phi_dashboard.html",'),
    ("21 entries", "assert len(LOSS_LIST) == 20", "assert len(LOSS_LIST) == 21"),
    ("loss date", '"August 2, 2026" in loss_doc', '"August 3, 2026" in loss_doc'),
    ("tls source", "tls_pipeline/src/cert_policy.rs", "tls_pipeline/src/cert_policy.py"),
    ("T423 line", 'claim 2 filtration L2, the other four L1" in t423', 'claim 2 filtration L2, the other four L2" in t423'),
    ("negative T423 check", 'assert "no claim above Level 1\\")" not in t423', 'assert "claim 2 filtration L2" not in t423'),
    ("file count", "assert len([f for f in tracked if f]) >= 2586", "assert len([f for f in tracked if f]) >= 3586"),
]
HISTORY = [
    ("2816 commits", '"--count", AT)) == 2815', '"--count", AT)) == 2816'),
    ("559 in October", '"2026-10": 558', '"2026-10": 559'),
    ("445 after main", '+ ".." + AT)) == 446', '+ ".." + AT)) == 445'),
    ("missing version", 'MISSING_BLOB = "bce3a4da1a88afe62d89cc6f707a394ab1c495fb"', 'MISSING_BLOB = "bce3a4da1a88afe62d89cc6f707a394ab1c495fc"'),
    ("2724 overwritten", "assert len(orphans) == 2723", "assert len(orphans) == 2724"),
    ("no differing copy", 'assert differ == ["9303dc05c82da68c6c8eff66e60e2d344a544177"], differ', "assert differ == [], differ"),
    ("pattern that matches", 'assert git("log", "--format=%h", "-G", pat,', 'assert git("log", "--format=%h", "-G", "def ",'),
]


def ok(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).returncode == 0


shallow = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
tips = [ln.split('"')[1] for ln in RUN.split("OLD_TIPS = [", 1)[1].split("]", 1)[0].split(",") if '"' in ln]
assert len(tips) == 15
local = shallow == "false" and ok("cat-file", "-e", "1e1c849787914d8d90ac4b9f924878258df44dc7^{commit}") and all(ok("cat-file", "-e", t + "^{commit}") for t in tips)
if local:
    MUTANTS += HISTORY


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_github_inventory_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=250)
    finally:
        f.unlink()
    return label, r.returncode != 0 and "AssertionError" in r.stderr


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=250)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail (%s); the unchanged file passes"
      % (len(MUTANTS), len(MUTANTS), "history included" if local else "working tree only"))
