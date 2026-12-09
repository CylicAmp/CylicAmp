#!/usr/bin/env python3
"""ci_runs_report.py -- the GitHub Actions runs of given commits as a table: run number, workflow, result, start, end, duration, the annotations, and for a failed Tests run the failing tests
(read from the job log). GitHub's notification emails give a commit and a time but not the run number (#764); this maps one to the other.

    python3 tools/ci_runs_report.py 0be3f7e ff53aec 91f8643 69ffdbc            # commits (any prefix git accepts)
    python3 tools/ci_runs_report.py --out records/ci_runs_2026_12_09.md 0be3f7e ff53aec

Uses `gh api` (REST) like tools/ci_wait.sh. Nothing is written unless --out is given.
"""
import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO = "cylicamp/cylicamp"


def gh(path, *flags):
    r = subprocess.run(["gh", "api", path, *flags], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def when(s):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")


def report(shas):
    out = ["| commit | run | workflow | result | started (UTC) | finished (UTC) | duration | annotations / failing tests |", "|---|---|---|---|---|---|---|---|"]
    for s in shas:
        full = subprocess.run(["git", "rev-parse", s], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        runs = json.loads(gh("repos/%s/actions/runs?head_sha=%s&per_page=20" % (REPO, full)) or '{"workflow_runs": []}')["workflow_runs"]
        for run in sorted(runs, key=lambda r: r["run_number"]):
            jobs = json.loads(gh("repos/%s/actions/runs/%d/jobs" % (REPO, run["id"])) or '{"jobs": []}')["jobs"]
            notes = []
            for job in jobs:
                ann = json.loads(gh("repos/%s/check-runs/%d/annotations" % (REPO, job["id"])) or "[]")
                notes += ["%s: %s" % (a["annotation_level"], re.sub(r"\s+", " ", a["message"])[:70]) for a in ann]
                if run["conclusion"] == "failure":
                    log = gh("repos/%s/actions/jobs/%d/logs" % (REPO, job["id"]))
                    notes += sorted({m.group(1) for m in re.finditer(r"^\S+ FAILED (\S+)", log.replace("\r", ""), re.M)})[:3]
            start, end = when(run["run_started_at"]), when(run["updated_at"])
            out.append("| %s | #%d (%d) | %s | %s | %s | %s | %dm %02ds | %s |" % (s[:7], run["run_number"], run["id"], run["name"], run["conclusion"] or run["status"],
                       start.strftime("%H:%M:%S"), end.strftime("%H:%M:%S"), (end - start).seconds // 60, (end - start).seconds % 60, "; ".join(notes)))
    return "\n".join(out) + "\n"


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("shas", nargs="+")
    ap.add_argument("--out", default="")
    a = ap.parse_args(argv)
    text = report(a.shas)
    if a.out:
        (ROOT / a.out).write_text("# GitHub Actions runs by commit\n\n" + text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
