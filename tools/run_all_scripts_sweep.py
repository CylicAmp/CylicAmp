#!/usr/bin/env python3
"""run_all_scripts_sweep.py -- run every tracked Python script of the repository once, in a throw-away copy, and record how each one ends.

CI runs the pytest suite and the audit files dated 2026-10-13 or later; the older scripts (most of math/theorems) are run by nothing. This sweep finds the ones that no longer
run: a moved file, a missing data file, a library that is not installed, an assertion that now fails.

    python3 tools/run_all_scripts_sweep.py [--workers 4] [--timeout 60] [--out records/script_sweep_2026_12_09.json]

The copy is made with `git archive HEAD` into a temporary folder, so scripts that write files (csv, png, json) cannot change the working tree. Scripts run with
stdin closed, MPLBACKEND=Agg, no network expected (a script that waits for the network ends as a timeout). Skipped: tests (pytest runs them), conftest, __init__, setup.py,
.claude/, other_projects/, security/, lean/ (their own test suites or servers).
"""
import argparse
import json
import os
import pathlib
import re
import signal
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP = re.compile(r"(^|/)test_|conftest|/__init__\.py$|^setup\.py$|^\.claude/|^other_projects/|^security/|^lean/")


def candidates():
    files = subprocess.run(["git", "ls-files", "-z", "*.py"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\0")   # -z: no quoting of non-ASCII names
    return sorted(f for f in files if f and not SKIP.search(f))


def classify(returncode, stderr, timed_out):
    if timed_out:
        return "timeout"
    if returncode == 0:
        return "ok"
    last = (stderr.strip().splitlines() or [""])[-1]
    for key in ("ModuleNotFoundError", "ImportError", "FileNotFoundError", "AssertionError", "SyntaxError", "NameError", "KeyError", "TypeError", "ValueError", "IndexError",
                "AttributeError", "ZeroDivisionError", "OverflowError", "RecursionError", "MemoryError", "PermissionError", "OSError", "RuntimeError", "SystemExit"):
        if last.startswith(key) or key + ":" in last:
            return key
    return "error"


def run_one(copy, rel, timeout):
    """Run one script in its own process group. On timeout the whole group is killed: a script that starts worker processes (multiprocessing, subprocess) leaves them holding the
    output pipe, and `subprocess.run(timeout=...)` then waits for them forever (found 2026-12-09: tools/mutation_audit.py and tools/owner_walk_parallel.py stalled the first sweep)."""
    t = time.time()
    env = dict(os.environ, MPLBACKEND="Agg", PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0")
    proc = subprocess.Popen([sys.executable, rel], cwd=copy, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
    try:
        _, stderr = proc.communicate(timeout=timeout)
        status, last, code = classify(proc.returncode, stderr, False), (stderr.strip().splitlines() or [""])[-1][:200], proc.returncode
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        try:
            proc.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            pass
        status, last, code = "timeout", "", None
    return {"file": rel, "status": status, "returncode": code, "seconds": round(time.time() - t, 1), "last_stderr": last}


GROUPS = [
    ("timeout", lambda r: r["status"] == "timeout", "ran longer than the timeout (not a failure)"),
    ("environment", lambda r: "_imaging" in r["last_stderr"] or "PanicException" in r["last_stderr"] or "No module named 'pandas'" in r["last_stderr"],
     "this sandbox's PIL / cryptography build or a missing pandas (requirements.txt lists pandas and pillow; CI has them)"),
    ("needs arguments or input", lambda r: any(k in r["last_stderr"] for k in ("arguments are required", "give a FILE", "no commands supplied", "EOF when reading"))
     or r["status"] in ("IndexError",) or (r["status"] == "ValueError" and "unpack" in r["last_stderr"]), "reads sys.argv or input()"),
    ("run as a module or from another folder", lambda r: any(k in r["last_stderr"] for k in ("No module named 'cylicamp'", "No module named 'vault'", "No module named 'michael_prime_crt'", "relative import")),
     "package-relative imports; run with `python -m` or from the repository root with PYTHONPATH"),
    ("needs git history", lambda r: "CalledProcessError" in r["last_stderr"], "the throw-away copy has no .git"),
    ("optional package, not in requirements.txt", lambda r: r["status"] == "ModuleNotFoundError", "gmpy2, torch, skyfield, playwright, anthropic, uvicorn (see requirements-optional.txt); prime_engine lives in math/primes"),
    ("assertion or call error", lambda r: r["status"] in ("AssertionError", "TypeError"), "a script whose own check or call no longer matches the code or the repository"),
    ("non-zero exit by design", lambda r: r["status"] == "error", "an audit that exits 1 when it finds faults, or a script that needs a key or pasted input"),
]


def summarize(data):
    """Markdown summary of a sweep JSON: counts, and every non-ok script under the first rule of GROUPS that matches it."""
    rows = [r for r in data["results"] if r["status"] != "ok"]
    out = ["# Script sweep: %d scripts, timeout %d s, %d s elapsed\n" % (data["scripts"], data["timeout_seconds"], data["elapsed_seconds"]),
           "ran clean: %d; did not: %d\n" % (data["counts"].get("ok", 0), len(rows))]
    left = list(rows)
    for name, test, why in GROUPS:
        hit = [r for r in left if test(r)]
        left = [r for r in left if not test(r)]
        out.append("## %s: %d (%s)\n" % (name, len(hit), why))
        for r in hit:
            out.append("- `%s`%s" % (r["file"], (" -- " + r["last_stderr"][:100]) if r["last_stderr"] and name not in ("environment",) else ""))
        out.append("")
    part = partition(data)
    out.append("## The same %d scripts in six classes (each non-clean script in exactly one)\n" % len(rows))
    for k, v in part.items():
        out.append("- %s: %d" % (k, len(v)))
    out.append("")
    if left:
        out.append("## not classified: %d\n" % len(left))
        out += ["- `%s` -- %s %s" % (r["file"], r["status"], r["last_stderr"][:100]) for r in left]
    return "\n".join(out) + "\n"


STALE_EXPECTATION = {"forensic/mdh/supplied/audit_paper_2026_10_02.py", "math/theorems/open_flags_ledger_2026_10_05.py"}
CODE_DEFECT = {"main.py", "experiments/predictive_agi.py", "experiments/prime_server.py"}      # a wrong call; the 12-07 reorganization broke the prime_engine path of the other two
BY_DESIGN = {"math/theorems/joy_framework_v25_2_audit.py"}                                     # an audit of a pasted framework that exits 1 because it finds faults
NEEDS_INPUT_EXTRA = {"plug.py", "tools/cross_check.py", "records/p_files/p36/run.py"}                                        # pasted text on stdin; an API key; the owner's p36/run.py reads p34/results.json, not uploaded


def partition(data):
    """The non-clean scripts in five classes that add up to all of them: environment / timeout / invocation (not defects), needs arguments or input or a key, exits 1 by design,
    sweep artifact (fixed in this tool), stale expectation (fixed), code defect. Returns {class: [files]}."""
    out = {"environment, timeout or invocation": [], "needs arguments, input or a key": [], "exits 1 by design": [], "sweep artifact (fixed)": [], "stale expectation (fixed)": [], "code defect": []}
    for r in data["results"]:
        if r["status"] == "ok":
            continue
        f = r["file"]
        if f in STALE_EXPECTATION:
            out["stale expectation (fixed)"].append(f)
        elif f in CODE_DEFECT:
            out["code defect"].append(f)
        elif f in BY_DESIGN:
            out["exits 1 by design"].append(f)
        elif f.startswith('"'):
            out["sweep artifact (fixed)"].append(f)
        elif f in NEEDS_INPUT_EXTRA or any(k in r["last_stderr"] for k in ("arguments are required", "give a FILE", "no commands supplied", "EOF when reading")) \
                or r["status"] == "IndexError" or (r["status"] == "ValueError" and "unpack" in r["last_stderr"]):
            out["needs arguments, input or a key"].append(f)
        else:
            out["environment, timeout or invocation"].append(f)
    assert sum(len(v) for v in out.values()) == sum(1 for r in data["results"] if r["status"] != "ok")
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=60)
    ap.add_argument("--out", default="records/script_sweep_2026_12_09.json")
    ap.add_argument("--only", default="", help="substring filter, for a partial run")
    ap.add_argument("--summarize", default="", metavar="SWEEP_JSON", help="write the markdown summary of an existing sweep JSON to --out and stop")
    a = ap.parse_args(argv)
    if a.summarize:
        (ROOT / a.out).write_text(summarize(json.loads((ROOT / a.summarize).read_text())))
        return 0
    files = [f for f in candidates() if a.only in f]
    with tempfile.TemporaryDirectory() as tmp:
        tar = subprocess.run(["git", "archive", "HEAD"], cwd=ROOT, capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", tmp], input=tar, check=True)
        t0 = time.time()
        with ThreadPoolExecutor(max_workers=a.workers) as pool:
            results = list(pool.map(lambda f: run_one(tmp, f, a.timeout), files))
        elapsed = round(time.time() - t0)
    counts = {}
    for r in results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    out = {"scripts": len(files), "timeout_seconds": a.timeout, "elapsed_seconds": elapsed, "counts": counts, "results": results}
    (ROOT / a.out).write_text(json.dumps(out, indent=1) + "\n")
    print(len(files), "scripts in", elapsed, "s:", counts)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
