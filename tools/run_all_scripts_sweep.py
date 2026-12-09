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
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP = re.compile(r"(^|/)test_|conftest|/__init__\.py$|^setup\.py$|^\.claude/|^other_projects/|^security/|^lean/")


def candidates():
    files = subprocess.run(["git", "ls-files", "*.py"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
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
    t = time.time()
    env = dict(os.environ, MPLBACKEND="Agg", PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0")
    try:
        r = subprocess.run([sys.executable, rel], cwd=copy, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)
        status = classify(r.returncode, r.stderr, False)
        last = (r.stderr.strip().splitlines() or [""])[-1][:200]
        code = r.returncode
    except subprocess.TimeoutExpired:
        status, last, code = "timeout", "", None
    return {"file": rel, "status": status, "returncode": code, "seconds": round(time.time() - t, 1), "last_stderr": last}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=60)
    ap.add_argument("--out", default="records/script_sweep_2026_12_09.json")
    ap.add_argument("--only", default="", help="substring filter, for a partial run")
    a = ap.parse_args(argv)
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
