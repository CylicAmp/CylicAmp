# CLASS: AUDIT
"""
Audit of a pasted reading (another AI, 2026-12-16) of the line "TIMEOUT after 560s ... Tests #856 in_progress null" and of
the force-push recovery output. Claims and verdicts: records/pasted_ci_timeout_and_recovery_reading_claims_2026_12_16.md.

Right: the Lean CI #124 pass; 600,000 ms = 600 s; deleted content stays in git history.
Wrong: 560 s is the wait window of tools/ci_wait.sh, not a job limit -- the job was not killed; exit 3 is that script's
TIMEOUT code; Tests #856 completed success (12:57:43Z -> 13:37:35Z, 1246 passed, 1 skipped, 2349.35 s); there is no
t380 test file or modular-ledger path here; neither workflow sets timeout-minutes or concurrency; fetching by hash
creates no ref; 537af681 has the same tree as 03f0e4ca1b on origin/claude/remake-this-ykuhr; the 937 tls_pipeline
files are build output (tls_pipeline/target), the source is in other_projects/tls_pipeline/src.

Repository checks run everywhere; the old-tip checks need the fetched objects and the run check needs gh (local only).
"""
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)


# ---- 1. where "TIMEOUT after 560s" and exit code 3 come from ------------------------------------
wait = (ROOT / "tools/ci_wait.sh").read_text()
assert 'max=${2:-1200}' in wait
assert 'echo "TIMEOUT after ${max}s for $sha; last state: $last"' in wait
tail = wait.rstrip().splitlines()
assert tail[-2].startswith('echo "TIMEOUT after') and tail[-1] == "exit 3"
assert 'echo "FAILED: $sha"; exit 1' in wait and 'echo "PASSED: $sha"; exit 0' in wait

# ---- 2. no job limit or concurrency group in the workflows; 300 s per audit file -------------------
wf = {p.name: p.read_text() for p in (ROOT / ".github/workflows").glob("*.yml")}
assert set(wf) == {"ci.yml", "tests.yml"}, sorted(wf)
for name, text in wf.items():
    assert "timeout-minutes" not in text and "concurrency" not in text, name
runner = (ROOT / "tests/test_session_audit_files.py").read_text()
assert "def run_file(path, timeout=300):" in runner

# ---- 3. no t380 test file / modular-ledger path -------------------------------------------------
tracked = git("ls-files").stdout.split("\n")
assert not any(re.search(r"test_t380\.py|modular-ledger", f) for f in tracked)
assert not Path("/workspace/modular-ledger").exists()

# ---- 4. tls_pipeline: build output deleted, source kept ------------------------------------------
assert (ROOT / "other_projects/tls_pipeline/src/cert_policy.rs").is_file()
assert not (ROOT / "tls_pipeline").exists()

# ---- 5. the old tips (local only) --------------------------------------------------------------
DANGLING = "537af68166042cf7bddd961a55b12102a9941bd8"
COPY = "03f0e4ca1bd8a0f31c3e9195e613421384bc43b0"
inv = (ROOT / "math/theorems/github_work_inventory_audit_2026_12_16.py").read_text()
tips = re.findall(r'"([0-9a-f]{40})"', inv.split("OLD_TIPS = [", 1)[1].split("]", 1)[0])
assert len(tips) == 15 and DANGLING in tips
have = all(git("cat-file", "-e", t + "^{commit}").returncode == 0 for t in tips + [COPY])
if have:
    assert git("rev-parse", DANGLING + "^{tree}").stdout == git("rev-parse", COPY + "^{tree}").stdout
    assert "origin/claude/remake-this-ykuhr" in git("branch", "-r", "--contains", COPY).stdout
    for t in tips:
        assert git("for-each-ref", "--points-at", t).stdout.strip() == "", t

# ---- 6. Tests #856 (local only: gh with a token) ------------------------------------------------
r856 = None
if not os.environ.get("GITHUB_ACTIONS"):
    try:
        r = subprocess.run(["gh", "api", "repos/CylicAmp/CylicAmp/actions/runs?head_sha=1e1c849787914d8d90ac4b9f924878258df44dc7"],
                           capture_output=True, text=True, timeout=60)
        if r.returncode == 0:
            r856 = [w for w in json.loads(r.stdout)["workflow_runs"] if w["name"] == "Tests"]
    except (OSError, subprocess.TimeoutExpired, ValueError):
        r856 = None
if r856:
    w = r856[0]
    assert w["run_number"] == 856 and w["status"] == "completed" and w["conclusion"] == "success"
    assert w["run_started_at"] == "2026-12-16T12:57:43Z"

print("560 s = the ci_wait.sh wait window; exit 3 = its TIMEOUT code; no timeout-minutes or concurrency in the workflows")
print("old tips:", "537af681 tree = 03f0e4ca1b; no ref points at any of the 15" if have else "not fetched, skipped")
print("Tests #856:", "completed success" if r856 else "not queried here")
print("all assertions passed")
