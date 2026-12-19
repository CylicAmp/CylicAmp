# CLASS: AUDIT
"""
Null-control for pasted_egor_skill_routing_audit_2026_12_19.py: one change per mutant (45 cases, a 30-run total off by 1, the normalize
median total off by 1, the last reuse ratio read as 0.7618, the 5% rule read as 25%, the outlier read as 8.87 x, normalize better in pair 5
only, reuse 19.6% slower, the hash with spaced separators, reuse 24.8% faster, the kernel's canonical form unsorted); each copy must fail
with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_egor_skill_routing_audit_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ("45 cases", "assert P[\"shell_profile\"][\"cases\"] == 44", "assert P[\"shell_profile\"][\"cases\"] == 45"),
    ("total off by 1", "[:3] == [5014017, 5160929, 5185235]", "[:3] == [5014018, 5160929, 5185235]"),
    ("normalize total", "[4] == 9229972", "[4] == 9229973"),
    ("ratio 0.7618", "0.0858, 0.7617]", "0.0858, 0.7618]"),
    ("25% rule", "all(x <= 0.95 * y for x, y", "all(x <= 0.75 * y for x, y"),
    ("outlier 8.87", "== 8.86", "== 8.87"),
    ("pair 5 only", "if v < 1] == [5, 6]", "if v < 1] == [5]"),
    ("19.6% slower", "== 0.195", "== 0.196"),
    ("spaced separators", "CANON = json.dumps(body, sort_keys=True, separators=(\",\", \":\"))",
     "CANON = json.dumps(body, sort_keys=True, separators=(\", \", \": \"))"),
    ("24.8% faster", "== 0.238", "== 0.248"),
    ("kernel unsorted", "'return json.dumps(obj, sort_keys=True", "'return json.dumps(obj, sort_keys=False"),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_egor_routing_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new), encoding="utf-8")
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
assert r.returncode == 0 and "faults that change a number: none" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
