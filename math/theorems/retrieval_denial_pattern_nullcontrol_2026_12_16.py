# CLASS: AUDIT
"""
Null-control for retrieval_denial_pattern_audit_2026_12_16.py: one change per mutant (the earlier record's pattern name, the support article
number, 34 CDT table rows, a forbidden term that IS a pattern name, 41 pages, a name that IS in the repository, 7 PDF pages, a term that IS
in the PDF, "was recoverable", the loss date, a README that is not there); each copy must fail with an AssertionError; the unchanged file
passes. The live transcript check runs only where the transcript is (not in CI), so no mutant targets it.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "retrieval_denial_pattern_audit_2026_12_16.py"
RUN = SRC.read_text()
MUTANTS = [
    ("pattern name", "**Pattern:** `CAPABILITY_DENIAL`", "**Pattern:** `CAPABILITY_DENIED`"),
    ("article number", '"support.claude.com/en/articles/11817273" in CAP', '"support.claude.com/en/articles/11817274" in CAP'),
    ("34 table rows", "assert len(rows) == 33 and", "assert len(rows) == 34 and"),
    ("forbidden term is a pattern", 'r"asymmetr|opaque|memory control"', 'r"asymmetr|opaque|memory control|Misrepresent"'),
    ("41 pages", '"(40 pages; text read 2026-12-16)" in REC', '"(41 pages; text read 2026-12-16)" in REC'),
    ("a name that is here", '"Memory-Denial Logs"]', '"Memory-Denial Logs", "LOSS_DOCUMENTATION"]'),
    ("7 PDF pages", "len(reader.pages) == 6", "len(reader.pages) == 7"),
    ("a term in the PDF", '("capabilit", "helpless"', '("mersenne", "helpless"'),
    ("was recoverable", "after the original was lost; the original wording was not recoverable from past chats\" in MTEXT", "after the original was lost; the original wording was recoverable from past chats\" in MTEXT"),
    ("loss date", "August 2, 2026\" in LOSS", "August 3, 2026\" in LOSS"),
    ("README not there", '(ORIG / "README.md").is_file()', '(ORIG / "README.txt").is_file()'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_retrieval_denial_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new))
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
