# CLASS: AUDIT
"""
Null-control for pasted_egor_release_design_audit_2026_12_14.py: one change per mutant (the WAL commit changes the main file, the
main-file copy has the row, the snapshot has the later commit, publication by os.replace in place of os.link, the gate run without -O,
the harness letting the failing file through); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent / "pasted_egor_release_design_audit_2026_12_14.py"
AUDIT = SRC.read_text()
MUTANTS = [
    ("WAL commit changes the main file", "    assert sha(live) == h0\n", "    assert sha(live) != h0\n"),
    ("copy has the row", 'assert rows(td / "copy.db") == 0', 'assert rows(td / "copy.db") == 1'),
    ("snapshot has the later commit", 'assert rows(td / "snap.db") == 1 and rows(live) == 2', 'assert rows(td / "snap.db") == 2 and rows(live) == 2'),
    ("publish by os.replace", 'won, data = race(n, trial, "link")', 'won, data = race(n, trial, "replace")'),
    ("gate without -O", '[sys.executable, "-O", "-c", gate]', '[sys.executable, "-c", gate]'),
    ("harness lets it through", 'assert rc != 0 and "AssertionError" in last', 'assert rc == 0'),
]
survived = []
for i, (label, old, new) in enumerate(MUTANTS):
    assert AUDIT.count(old) == 1, label
    f = SRC.parent / ("_nc_release_m%d.py" % i)
    try:
        f.write_text(AUDIT.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=300)
    finally:
        f.unlink()
    if r.returncode == 0 or "AssertionError" not in r.stderr:
        survived.append(label)
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=300)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the audit fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
