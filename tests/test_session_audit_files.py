"""Run every audit file dated 2026-10-13 or later, so a green CI run means those files' assertions ran.

Until this test existed, the Tests workflow collected only tests/test_*.py: an audit file in math/theorems or math/lemmas was checked
on the machine that wrote it and nowhere else, and a green push said nothing about it (found 2026-10-19 when a pasted review credited
a CI pass for an audit file that CI never executed). Each file is run as a script in its own process; a non-zero exit fails the test.
Files are found by name: a date 2026_10_13 or later before the extension, in math/theorems and math/lemmas,
plus the check_*.py scripts next to the dashboards.
"""
import os
import pathlib
import re
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
# python -O (or PYTHONOPTIMIZE) removes every assert, and every audit file checks by assert: under it each file would pass without
# checking anything (shown 2026-12-14, pasted_egor_release_design_audit_2026_12_14.py). An explicit raise, not an assert, so it survives -O.
if sys.flags.optimize:
    raise RuntimeError("tests are running under python -O: every assert in the audit files would be skipped")
DATED = re.compile(r"_(2026_(10_(1[3-9]|2\d|3[01])|1[12]_\d\d)|20(2[7-9]|[3-9]\d)_\d\d_\d\d)")


def audit_files():
    out = []
    for folder in ("math/theorems", "math/lemmas"):
        out += [p for p in (ROOT / folder).glob("*.py") if DATED.search(p.stem)]
    out += list((ROOT / "dashboards").glob("*/check_*.py"))
    return sorted(out)


def run_file(path, timeout=300):
    env = {k: v for k, v in os.environ.items() if k != "PYTHONOPTIMIZE"}      # each file runs with its asserts on
    r = subprocess.run([sys.executable, str(path)], capture_output=True, text=True, timeout=timeout, cwd=ROOT, env=env)
    return r.returncode, (r.stderr.strip().splitlines() or [""])[-1]


FILES = audit_files()


def test_the_list_is_not_empty():
    assert len(FILES) >= 50, len(FILES)


def test_the_runner_can_fail(tmp_path):
    bad = tmp_path / "bad.py"
    bad.write_text("assert 1 + 1 == 3\n")
    rc, last = run_file(bad)
    assert rc != 0 and "AssertionError" in last


@pytest.mark.parametrize("path", FILES, ids=lambda p: str(p.relative_to(ROOT)))
def test_audit_file_runs_clean(path):
    rc, last = run_file(path)
    assert rc == 0, last
