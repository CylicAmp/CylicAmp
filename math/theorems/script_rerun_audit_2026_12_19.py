# CLASS: AUDIT
"""
Checks records/script_rerun_2026_12_19.md: the 54 scripts the 2026-12-09 sweep left unrun for an install, a package path or git
history (29 + 9 + 14 + 2), each run on 2026-12-19 with what it needed -- 53 run to the end, 1 (experiments/verbalized_sampler.py)
stops at authentication for want of a Claude API key in this environment.

What is checked here, without the installs:
  - the record names exactly the 54 scripts of those four groups of records/script_sweep_2026_12_09.json, each once, 53 "ran", 1 "key";
  - fix 1: totient_product_formula equals sympy's totient for n = 1 .. 2000; the RSA demo numbers 3233, 3120, 65537, 2753, 2557 -> 42;
  - fix 2: the 07-13 pipeline runs, 419 -> prime and twin (419, 421), 108 -> trinity;
  - fix 3: the 04-14 G5 solver's run_g5 returns its nine report fields;
  - fix 4: every name experiments/run_experiments.py and cylicamp/dashboard.py import from cylicamp exists;
  - fix 5: the usage line of tools/chart_angles_nodes.py gives the coordinate pairs in the record's order;
  - fix 6: the Messages request of experiments/verbalized_sampler.py sends no temperature, top_p or top_k.
With the path of de440s.bsp as the argument (python3 script_rerun_audit_2026_12_19.py /path/de440s.bsp, skyfield installed) it also
re-runs tools/sun_longitude_range.py and tools/chart_angles_nodes.py and compares them with their committed records (run that way
2026-12-19: sun exact, 201 years; chart within 5.4e-9 degrees).

FALSIFICATION: any assertion failing.
"""
import ast
import json
import math
import pathlib
import re
import subprocess
import sys
import tempfile

import sympy

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
REC = (ROOT / "records" / "script_rerun_2026_12_19.md").read_text(encoding="utf-8")

# the record covers exactly the 54 scripts of the four groups
import run_all_scripts_sweep as sw  # noqa: E402

data = json.loads((ROOT / "records" / "script_sweep_2026_12_09.json").read_text(encoding="utf-8"))
left = [r for r in data["results"] if r["status"] != "ok"]
groups = {}
for name, test, _ in sw.GROUPS:
    groups[name] = [r["file"] for r in left if test(r)]
    left = [r for r in left if not test(r)]
WANT = ["environment", "optional package, not in requirements.txt", "run as a module or from another folder", "needs git history"]
assert [len(groups[g]) for g in WANT] == [29, 9, 14, 2]
lines = re.findall(r"^- (ran|key) \| (\S+) \|", REC, flags=re.M)
assert sorted(f for _, f in lines) == sorted(f for g in WANT for f in groups[g]) and len(lines) == 54
assert sum(s == "ran" for s, _ in lines) == 53 and [f for s, f in lines if s == "key"] == ["experiments/verbalized_sampler.py"]
assert "53 of 54 run to the end" in REC

# fix 1
from cylicamp.euler_totient import totient_product_formula  # noqa: E402

assert all(totient_product_formula(n) == sympy.totient(n) for n in range(1, 2001))
p, q = 61, 53
n, phi = p * q, (p - 1) * (q - 1)
assert (n, phi) == (3233, 3120) and math.gcd(65537, phi) == 1 and pow(65537, -1, phi) == 2753
assert pow(42, 65537, n) == 2557 and pow(2557, 2753, n) == 42

# fix 2
from cylicamp.pipeline_lattice_2026_07_13 import run_pipeline, scan_range, find_anchors, print_pipeline  # noqa: E402,F401

r419, r108 = run_pipeline(419), run_pipeline(108)
assert r419["is_prime"] and r419["twin_prime"] and sympy.isprime(421) and not r419["trinity"]
assert r108["trinity"] and not r108["is_prime"]

# fix 3
from cylicamp.g5_solver_v14_2026_04_14 import run_g5, print_report  # noqa: E402,F401

assert set(run_g5()) == {"insight_score", "stability_ratio", "thz_baseline_stability", "structural_status", "d7_temporal_requirement",
                         "temporal_stability_status", "halt_check", "dac_check_status", "harmony_check_status"}


# fix 4: every name imported from cylicamp by the two scripts exists
def cylicamp_imports(path):
    out = []
    for node in ast.walk(ast.parse((ROOT / path).read_text(encoding="utf-8"))):
        if isinstance(node, ast.ImportFrom) and node.module and node.module.startswith("cylicamp"):
            out += [(node.module, a.name) for a in node.names]
    return out


import importlib  # noqa: E402

for path in ("experiments/run_experiments.py", "cylicamp/dashboard.py"):
    names = cylicamp_imports(path)
    assert names and all(hasattr(importlib.import_module(m), a) for m, a in names), path
assert ("cylicamp.pipeline_lattice_2026_07_13", "run_pipeline") in cylicamp_imports("experiments/run_experiments.py")
assert ("cylicamp.g5_solver_v14_2026_04_14", "run_g5") in cylicamp_imports("cylicamp/dashboard.py")

# fix 5: usage line order = the record's labels
CHART = json.loads((ROOT / "records" / "chart_check_1987_09_27_nasa.json").read_text(encoding="utf-8"))["derived"]["angles"]
usage = re.search(r"1987 9 27 23 42\s+(\S+) (\S+)\s+(\S+) (\S+)", (ROOT / "tools" / "chart_angles_nodes.py").read_text(encoding="utf-8"))
first, second = (float(usage[1]), float(usage[2])), (float(usage[3]), float(usage[4]))
assert first == (CHART["printed_header_coordinates"]["lat"], CHART["printed_header_coordinates"]["lon"])
assert second == (CHART["springfield_exact_coordinates"]["lat"], CHART["springfield_exact_coordinates"]["lon"])

# fix 6: no sampling parameters in the Messages request
calls = [n for n in ast.walk(ast.parse((ROOT / "experiments" / "verbalized_sampler.py").read_text(encoding="utf-8")))
         if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "create"]
assert len(calls) == 1 and not {k.arg for k in calls[0].keywords} & {"temperature", "top_p", "top_k"}
assert {k.arg for k in calls[0].keywords} == {"model", "max_tokens", "messages"}


def flat(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flat(v, p + "/" + k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from flat(v, p + "/" + str(i))
    else:
        yield p, x


# local re-run of the two astronomy tools, with the kernel's path
if len(sys.argv) > 1:
    kernel = sys.argv[1]
    with tempfile.TemporaryDirectory() as tmp:
        sun_out = pathlib.Path(tmp) / "sun.json"
        subprocess.run([sys.executable, str(ROOT / "tools" / "sun_longitude_range.py"), kernel, "3", "3", "1900", "2100", str(sun_out)],
                       check=True, capture_output=True)
        a = json.loads((ROOT / "records" / "sun_longitude_march3_1900_2100.json").read_text())
        b = json.loads(sun_out.read_text())
        assert len(a["longitude"]) == len(b["longitude"]) == 201 and a["longitude"] == b["longitude"]
        chart_out = pathlib.Path(tmp) / "chart.json"
        chart_out.write_text((ROOT / "records" / "chart_check_1987_09_27_nasa.json").read_text())
        subprocess.run([sys.executable, str(ROOT / "tools" / "chart_angles_nodes.py"), kernel, str(chart_out), "1987", "9", "27", "23", "42",
                        usage[1], usage[2], usage[3], usage[4]], check=True, capture_output=True)
        fc = dict(flat(json.loads((ROOT / "records" / "chart_check_1987_09_27_nasa.json").read_text())))
        fe = dict(flat(json.loads(chart_out.read_text())))
        assert fc.keys() == fe.keys() and len(fc) == 171
        assert all(fc[k] == fe[k] or abs(fc[k] - fe[k]) < 1e-7 for k in fc)
    print("astronomy re-run: sun exact over 201 years; chart within 1e-7 degrees")

print("all assertions passed")
