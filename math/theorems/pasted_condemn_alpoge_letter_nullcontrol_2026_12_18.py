# CLASS: AUDIT
"""
Null-control for pasted_condemn_alpoge_letter_audit_2026_12_18.py: one change per mutant (one proof file left with its name, a comment in
project-zeros, a 97% floor on renamed declarations, a 99% floor on renamed namespaces, the line count truncated to 14.6M, the owner's
verdict reworded, the owner's 12-13 line reworded, the letter's TL;DR reworded, Alpöge's stated reason reworded); each must fail with an
AssertionError; the unchanged file passes. The re-scan of the source runs only with the source's path and has no mutant here.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_condemn_alpoge_letter_audit_2026_12_18.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ("a file keeps its name", "(13129, 12557, 12557,", "(13129, 12557, 12556,"),
    ("a comment in project-zeros", "0, 927579", "1, 927579"),
    ("97% floor on declarations", 'assert 0.95 < r["decl_ob"] / r["decl"] < 0.98, k', 'assert 0.97 < r["decl_ob"] / r["decl"] < 0.98, k'),
    ("99% floor on namespaces", 'assert r["ns_ob"] / r["ns"] > 0.97, k', 'assert r["ns_ob"] / r["ns"] > 0.99, k'),
    ("14.6M truncated", 'int(TOT["lines"] / 1e5) / 10 == 14.5', 'int(TOT["lines"] / 1e5) / 10 == 14.6'),
    ("verdict reworded", '"Neither intellectual theft nor independent intellectual origin has been established." in prev',
     '"Neither intellectual theft nor independent intellectual origin was established." in prev'),
    ("12-13 line reworded", "\"I actually got to the proof and can show how he can't\" in r13",
     "\"I actually got to the proof and can show how he did\" in r13"),
    ("TL;DR reworded", '"The Lean community should not cooperate and process Lean code that has been maliciously obfuscated.")',
     '"The Lean community should not cooperate and process Lean code that has been deliberately obfuscated.")'),
    ("reason reworded", '"programmatic replacement ensures externalizability asap" in rec', '"programmatic replacement ensures secrecy" in rec'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_alpoge_letter_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new), encoding="utf-8")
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
