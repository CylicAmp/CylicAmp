# CLASS: AUDIT
"""
Null-control for pasted_ci_timeout_recovery_reading_audit_2026_12_16.py: one change per mutant (the wait script's default window,
its TIMEOUT exit code, a workflow named that is not there, a per-file limit of 560, a modular-ledger path that is not there, the tls
source moved, the wrong tip counted as the dangling one); each must fail with an AssertionError; the unchanged file passes. The
old-tip and run checks run only locally and get mutants only when their objects are present.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_ci_timeout_recovery_reading_audit_2026_12_16.py"
ROOT = SRC.parents[2]
RUN = SRC.read_text()
MUTANTS = [
    ("default window", "assert 'max=${2:-1200}' in wait", "assert 'max=${2:-560}' in wait"),
    ("exit code", 'tail[-1] == "exit 3"', 'tail[-1] == "exit 1"'),
    ("workflow set", 'assert set(wf) == {"ci.yml", "tests.yml"}', 'assert set(wf) == {"ci.yml", "tests.yml", "lean.yml"}'),
    ("560 per file", '"def run_file(path, timeout=300):" in runner', '"def run_file(path, timeout=560):" in runner'),
    ("modular-ledger", 'assert not Path("/workspace/modular-ledger").exists()', 'assert Path("/workspace/modular-ledger").exists()'),
    ("tls source", "tls_pipeline/src/cert_policy.rs", "tls_pipeline/cert_policy.rs"),
]
LOCAL = [
    ("copy tree", 'COPY = "03f0e4ca1bd8a0f31c3e9195e613421384bc43b0"', 'COPY = "1e1c849787914d8d90ac4b9f924878258df44dc7"'),
    ("run start", '"2026-12-16T12:57:43Z"', '"2026-12-16T12:57:44Z"'),
]


def ok(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).returncode == 0


if ok("cat-file", "-e", "537af68166042cf7bddd961a55b12102a9941bd8^{commit}"):
    r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=200)
    if "Tests #856: completed success" in r.stdout:
        MUTANTS += LOCAL
    else:
        MUTANTS += LOCAL[:1]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_ci_timeout_reading_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new))
        r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=200)
    finally:
        f.unlink()
    return label, r.returncode != 0 and ("AssertionError" in r.stderr or "CalledProcessError" in r.stderr)


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
r = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, timeout=200)
assert r.returncode == 0 and "all assertions passed" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
