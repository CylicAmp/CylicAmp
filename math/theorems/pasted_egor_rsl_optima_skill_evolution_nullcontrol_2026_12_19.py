# CLASS: AUDIT
"""
Null-control for pasted_egor_rsl_optima_skill_evolution_audit_2026_12_19.py: one change per mutant (parent hash, period off at 37, strata from k=0, 64^6 - 62^6 off by 1, shell 17, flood 3, compose cost per width, normalize keyed raw, generation +2, 3268 as 40*80, routing seed +20004, optima chain extra key, 95% rule as 0.95%, speedup 10.72, maze density .26, run evolve at another seed, use_skill reversed, primitive route compose, bad cache witness 4); each copy must fail with an AssertionError; the unchanged file passes.
"""
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent / "pasted_egor_rsl_optima_skill_evolution_audit_2026_12_19.py"
RUN = SRC.read_text(encoding="utf-8")
MUTANTS = [
    ('parent hash', 'PARENT = "706bb7f38e0e4019204a5099cdc8caab1071b16616d4bd78d4dfcf03b00e96dc"', 'PARENT = "706bb7f38e0e4019204a5099cdc8caab1071b16616d4bd78d4dfcf03b00e96dd"'),
    ('period off at 37', 'p = m // math.gcd(m, q)\n', 'p = m // math.gcd(m, q) + (m == 37)\n'),
    ('strata from k=0', 'for k in range(1, d + 1))\n        assert b == 2', 'for k in range(0, d + 1))\n        assert b == 2'),
    ('64^6 - 62^6 off by 1', '64 ** 6 - 62 ** 6 == 11919241152 and', '64 ** 6 - 62 ** 6 == 11919241153 and'),
    ('shell 17', '5904, 2800, 1040, 240, 16)', '5904, 2800, 1040, 240, 17)'),
    ('flood 3', '== (0, -1, 2)', '== (0, -1, 3)'),
    ('compose cost per width', 'return oracle(task, x), 2 * sum(w > 1 for w in widths)', 'return oracle(task, x), 2 * len(widths)'),
    ('normalize keyed raw', 'len({(q % m, m) for q, m in x})', 'len({(q, m) for q, m in x})'),
    ('generation +2', '"generation": active["generation"] + 1 if active else 1', '"generation": active["generation"] + 2 if active else 1'),
    ('3268 as 40*80', '7 * 4 + 40 * 81 == 3268', '7 * 4 + 40 * 80 == 3268'),
    ('routing seed +20004', 'routing["seed"] == 20261219 + 20003', 'routing["seed"] == 20261219 + 20004'),
    ('optima chain extra key', 'chain = digest({"previous": chain, "result": e})', 'chain = digest({"previous": chain, "result": e, "x": 1})'),
    ('95% rule as 0.95%', 'all(x <= 0.95 * y for y, x in zip(b, w)) is True', 'all(x <= 0.0095 * y for y, x in zip(b, w)) is True'),
    ('speedup 10.72', '[274.68, 2255.59, 10.73]', '[274.68, 2255.59, 10.72]'),
    ('maze density .26', '((.12, .25) if split == "train"', '((.12, .26) if split == "train"'),
    ('run evolve at another seed', '"--seed", "20261219")', '"--seed", "20261220")'),
    ('use_skill reversed', 'assert [x["result"] for x in out] == [111,', 'assert [x["result"] for x in out][::-1] == [111,'),
    ('primitive route compose', '{"shell_profile": "reuse", "period_batch": "normalize"}', '{"shell_profile": "reuse", "period_batch": "compose"}'),
    ('bad cache witness 4', 'rows[10]["training"]["expected"] == "(12, 3, 12)"', 'rows[10]["training"]["expected"] == "(12, 4, 12)"'),
]


def run_mutant(item):
    i, (label, old, new) = item
    f = SRC.parent / ("_nc_rslopt_m%d.py" % i)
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
assert r.returncode == 0 and "RSL OPTIMA + Skill Evolution:" in r.stdout
print("null-control: %d of %d mutants make the run fail; the unchanged file passes" % (len(MUTANTS), len(MUTANTS)))
