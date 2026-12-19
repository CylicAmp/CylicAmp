# CLASS: AUDIT
"""
Null-control for egor_rsl_packages_through_egor_2026_12_19.py: one change per mutant (generator k = 0 0 0 2 -1 7, compose cost per width, normalize keyed raw, head off by one hex, 19 Skill Evolution files, bad_cache fails at case 3, cheapest period = compose, normalize faster in pair 5 only, 95% rule as 5%, input hash spaced join, maze density .26, 64^6 boundary off by 1, shell 17, 133 OPTIMA cases, manifest 122 files, reuse 5*77+3, odd L compose = L + 1, use_skill flood 3, inherited rows 45920); each copy must fail with an AssertionError; the unchanged file passes.
A first generator mutant, k = 0, 1, 1, 2, -1, 7, passed every check: it keeps five distinct pairs per base and every period (the
period of q + km is the period of q), so costs, outputs and the ledger do not change. Replaced by k = 0, 0, 0, 2, -1, 7 (four distinct).
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "egor_rsl_packages_through_egor_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ('generator k = 0 0 0 2 -1 7', 'for k in (0, 0, 1, 2, -1, 7))', 'for k in (0, 0, 0, 2, -1, 7))'),
    ('compose cost per width', 'return oracle(task, x), 2 * sum(w > 1 for w in widths)', 'return oracle(task, x), 2 * len(widths)'),
    ('normalize keyed raw', 'len({(q_ % m, m) for q_, m in x})', 'len({(q_, m) for q_, m in x})'),
    ('head off by one hex', 'HEAD = "10fa7b4e450adfdce5a25f670f1893dafea66be17a2cade80f2ec45317668788"', 'HEAD = "10fa7b4e450adfdce5a25f670f1893dafea66be17a2cade80f2ec45317668789"'),
    ('19 Skill Evolution files', '("skill_evolution", 18)]', '("skill_evolution", 19)]'),
    ('bad_cache fails at case 3', 'mode = \'bad_cache\' AND split = \'train\' AND ok = 0") == [(4,)]', 'mode = \'bad_cache\' AND split = \'train\' AND ok = 0") == [(3,)]'),
    ('cheapest period = compose', 'assert CHEAP == {"shell_profile": "reuse", "period_batch": "normalize"}', 'assert CHEAP == {"shell_profile": "reuse", "period_batch": "compose"}'),
    ('normalize faster in pair 5 only', 'if r < c] == [5, 6]', 'if r < c] == [5]'),
    ('95% rule as 5%', 'sum(cand_ns <= 0.95 * base_ns)', 'sum(cand_ns <= 0.05 * base_ns)'),
    ('input hash spaced join', '("[" + ",".join(i for i, _ in rows) + "]")', '("[" + ", ".join(i for i, _ in rows) + "]")'),
    ('maze density .26', '((.12, .25) if split == "train"', '((.12, .26) if split == "train"'),
    ('64^6 boundary off by 1', '[(11919241152, 68719476736)]', '[(11919241153, 68719476736)]'),
    ('shell 17', '1040, 240, 16]', '1040, 240, 17]'),
    ('133 OPTIMA cases', 'FROM optima_inputs") == [(134,)]', 'FROM optima_inputs") == [(133,)]'),
    ('manifest 122 files', 'FROM rsl_manifest") == [(123,)]', 'FROM rsl_manifest") == [(122,)]'),
    ('reuse 5*77+3', '(6 * 77 + 3, 5 * 77 + 2, 77 + 2)', '(6 * 77 + 3, 5 * 77 + 3, 77 + 2)'),
    ('odd L compose = L + 1', 'c == (Ls if Ls % 2 == 0 else Ls - 1)', 'c == (Ls if Ls % 2 == 0 else Ls + 1)'),
    ('use_skill flood 3', '[("[111,11919241152,[0,-1,2]]",)]', '[("[111,11919241152,[0,-1,3]]",)]'),
    ('inherited rows 45920', 'assert checked == (18, 4, 45921), checked', 'assert checked == (18, 4, 45920), checked'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_rslegor_m%d.py" % i)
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
assert r.returncode == 0 and "EGOR_RSL released" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
