# CLASS: AUDIT
"""
Null-control for pasted_p_vs_np_gf37_working_paper_audit_2026_12_20.py: one change per mutant (11 orbits, ord 26 = 2, separation
ending 11, precision 6.8e-3, 2^n mod 36 ending 2, T178's docstring set taken as right, pigeonhole from n = 7, level-k numbers 13,
T177's line taken as 12, T175 taken as a theorem, a wrong orbit multiplier, every separation period one longer, a cited file failing,
and -- where the git history is present -- a wrong commit date); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_p_vs_np_gf37_working_paper_audit_2026_12_20.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ('11 orbits', 'assert len(TABLE) == 12', 'assert len(TABLE) == 11'),
    ('ord 26 = 2', 'pow(26, 3, P) == 1', 'pow(26, 2, P) == 1'),
    ('separation ends 11', '[1, 26, 10, 1, 26, 10]', '[1, 26, 10, 1, 26, 11]'),
    ('precision 6.8e-3', '(10, "6.7 × 10⁻³")', '(10, "6.8 × 10⁻³")'),
    ('2^n mod 36 ends 2', 'seq[2:8] == [4, 8, 16, 32, 28, 20]', 'seq[2:8] == [4, 8, 16, 32, 28, 2]'),
    ("T178 docstring set right", '{2, 4, 8, 16, 32, 28} != set(seq[2:8])', '{4, 8, 16, 32, 28, 20} != set(seq[2:8])'),
    ('pigeonhole from n = 7', 'if 2 ** n > 36) == 6', 'if 2 ** n > 36) == 7'),
    ('level-k numbers 13', '(0 if k % 3 == 0 else 12)', '(0 if k % 3 == 0 else 13)'),
    ("T177 line is 12", '1111222233334444 % P == 13', '1111222233334444 % P == 12'),
    ('T175 a theorem', 'T[175].startswith("# CLASS: COMPUTATION")', 'T[175].startswith("# CLASS: THEOREM")'),
    ('wrong orbit multiplier', 'o = {s, 26 * s % P, 26 * 26 * s % P}', 'o = {s, 26 * s % P, 26 * 27 * s % P}'),
    ('separation period one longer', 'pow(a, k + o, P) == pow(a, k, P)', 'pow(a, k + o + 1, P) == pow(a, k, P)'),
    ('a cited file fails', 'assert r.returncode == 0, (k, r.stderr[-300:])', 'assert r.returncode == 1, (k, r.stderr[-300:])'),
]
if subprocess.run(["git", "cat-file", "-e", "a75ce890^{commit}"], cwd=SRC.parent, capture_output=True).returncode == 0:
    MUTANTS.append(('commit date', '"2026-08-12 08:32:43 +0000"', '"2026-08-13 08:32:43 +0000"'))


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_pvsnp_m%d.py" % i)
    try:
        f.write_text(RUN.replace(old, new), encoding="utf-8")
        r = subprocess.run([sys.executable, "-B", str(f)], capture_output=True, text=True, timeout=600)
    finally:
        f.unlink()
    return label, r.returncode != 0 and "AssertionError" in r.stderr


for label, old, new in MUTANTS:
    assert RUN.count(old) == 1, label
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run_mutant, enumerate(MUTANTS)))
survived = [label for label, killed in results if not killed]
assert not survived, survived
r = subprocess.run([sys.executable, "-B", str(SRC)], capture_output=True, text=True, timeout=600)
assert r.returncode == 0 and "P vs NP working paper" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
