# CLASS: AUDIT
"""
Null-control for pasted_arxiv_2611_05051_page29_audit_2026_12_17.py: one change per mutant (the image's s taken as collapsing,
the flat part one delta wider, s(t + 1) = s(t) + 2, a decreasing step, the pull-back without the factor s'(t), a scaled field counted as
a reparametrization, a normal component left near the face, the face value taken from the wrong side); each must fail with an
AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_arxiv_2611_05051_page29_audit_2026_12_17.py"
RUN = SRC.read_text()
MUTANTS = [
    ("image s collapses", "assert abs(s_image(DELTA / 2) - 0) > 0.04", "assert abs(s_image(DELTA / 2) - 0) < 0.04"),
    ("wider flat part", "for t in np.linspace(n - DELTA + 1e-9, n + DELTA - 1e-9, 41):", "for t in np.linspace(n - 2 * DELTA, n + 2 * DELTA, 41):"),
    ("s(t+1) = s(t)+2", "assert abs(s_paper(t + 1) - (s_paper(t) + 1)) < 1e-12", "assert abs(s_paper(t + 1) - (s_paper(t) + 2)) < 1e-12"),
    ("decreasing step", "    return n + h((t - n - d) / (1 - 2 * d))", "    return n + h((t - n - d) / (1 - 2 * d)) - 0.3 * math.sin(math.pi * (t - n)) ** 2"),
    ("pull-back without s'", "    return A_link(s_paper(t)) * ds_paper(t)", "    return A_link(s_paper(t))"),
    ("scaled counted as reparam", "assert float(np.abs(U_bad - U0).max()) > 0.1", "assert float(np.abs(U_bad - U0).max()) < 0.1"),
    ("normal component left", "    return a1 * ds_paper(x1), a2 * ds_paper(x2)", "    return a1 * (ds_paper(x1) + 0.01), a2 * ds_paper(x2)"),
    ("face from wrong side", "face = A2d(0.0, s_paper(x2))[1] * ds_paper(x2)", "face = A2d(0.2, s_paper(x2))[1] * ds_paper(x2)"),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_arxiv_page29_m%d.py" % i)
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
