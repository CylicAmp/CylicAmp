# CLASS: AUDIT
"""
Null-control for pasted_zeom_spectral_integration_audit_2026_12_20.py: one change per mutant (one zero eigenvalue, P A^k Omega =
l^(k+1) P Omega, rank 4 at b = 4, bank rank 11, Gram 1 + eps, small singular value eps * large, first cutoff 1e-11, 127 nodes,
radius 0.6, endpoint nodes, breakdown at 1e-3, V29 round-5 numeric rank 34, scaled count 2); each copy must fail with an
AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_zeom_spectral_integration_audit_2026_12_20.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ('one zero eigenvalue', 'DIAG = [0, 0] + list(range(1, 35))', 'DIAG = [0, 1] + list(range(1, 35))'),
    ('l^(k+1)', '[[Fr(lam) ** k * x for x in row] for row in PO]', '[[Fr(lam) ** (k + 1) * x for x in row] for row in PO]'),
    ('rank 4 at b = 4', 'RANKS == {1: (1, 1), 2: (2, 2), 4: (2, 2)}', 'RANKS == {1: (1, 1), 2: (2, 2), 4: (4, 4)}'),
    ('bank rank 11', 'bank(Fr(1, 10 ** 10))]) == 12', 'bank(Fr(1, 10 ** 10))]) == 11'),
    ('Gram 1 + eps', 'G = sp.Matrix([[1, 1], [1, 1 + e ** 2]])', 'G = sp.Matrix([[1, 1], [1, 1 + e]])'),
    ('small singular value eps * large', 'sp.simplify(sp.sqrt(lm) - e / big) == 0', 'sp.simplify(sp.sqrt(lm) - e * big) == 0'),
    ('first cutoff 1e-11', 'for t in (1e-8, 1e-12, 1e-15)', 'for t in (1e-11, 1e-12, 1e-15)'),
    ('127 nodes', 'r_, N = 0.5, 128', 'r_, N = 0.5, 127'),
    ('radius 0.6', 'r_, N = 0.5, 128', 'r_, N = 0.6, 128'),
    ('endpoint nodes', 'math.cos(2 * math.pi * (j + 0.5) / N), r_ * math.sin(2 * math.pi * (j + 0.5) / N)',
     'math.cos(2 * math.pi * j / N), r_ * math.sin(2 * math.pi * j / N)'),
    ('breakdown at 1e-3', 'def arnoldi1(v0, tol=1e-12):', 'def arnoldi1(v0, tol=1e-3):'),
    ('V29 round-5 numeric rank 34', '{"numeric_rank": 33, "precision_gate": "PRECISION_LIMIT", "symbolic_rank": 34}',
     '{"numeric_rank": 34, "precision_gate": "PRECISION_LIMIT", "symbolic_rank": 34}'),
    ('scaled count 2', 'contour([x / 34 for x in DIAG]) - 18.5002384', 'contour([x / 34 for x in DIAG]) - 2.0'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_zeom_m%d.py" % i)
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
assert r.returncode == 0 and "ZEOM spectral controls" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
