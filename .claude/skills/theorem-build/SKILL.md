---
name: theorem-build
description: Build and commit a new numbered theorem in the CylicAmp repository end to end. Use when a verified result is ready to become a theorem file. Runs the audit, applies the miss-test and forced-check screens, writes the theorem with assertions that fail loudly, runs it, and commits with the repository's message format. Enforces METHOD.md's rule that a theorem must carry a runnable computation, a failing-loud assertion, a connection to what the repo already computes (through 37 only when the problem involves 37), and a stated falsification criterion.
---

# theorem-build

The pipeline from a verified result to a pushed theorem.

## Before writing anything

1. `gf37-audit` every number involved.
2. `miss-test declare` the claim and its miss condition. If no outcome
   counts as a miss, stop — there is nothing to record but the vacuity.
3. `forced-check` for partition, homomorphism, tie, definition.
4. `forced-check tier` — Tier A, B, or C.
5. Name the block: Use 1 (evaluate Phi_3) or Use 2 (quotient to Z[omega]).

## File requirements

`math/theorems/theorem_NNN_<slug>.py`, and it must have all four:

- a computation that runs independently
- assertions that fail loudly on a wrong claim
- a connection to results already in the repo, stated as arithmetic (CLAUDE.md: everything in the repo is connected to
  itself; route through 37 only when the problem involves 37 -- until 2026-12-12 this line said "a connection through 37")
- a falsification criterion written in the docstring

Assert the numbers, not just return them. A count quoted in prose but not
asserted will drift — that is how "160 factor pairs" reached a commit
message when the true figure was 32.

## Structure

Docstring states the result, the mechanism, and what would falsify it.
Then verification functions, each asserting. Then `run()` printing the
table. Then `if __name__ == '__main__': run()`.

Every claimed count, ratio and chi-square goes inside an `assert`.

## Negatives

A falsified hypothesis stays in the file with the numbers that killed it,
as in T290 and T302 Part 4. State the miss condition, the result, and
`VERDICT: FALSIFIED`. Do not delete it.

## Corrections

When a committed theorem turns out wrong, add a correction section naming
what was withdrawn and why, and tighten the assertions so it cannot recur.
Do not rewrite history. T237, T300 and T301 carry their corrections in place.

## Commit

Run the file. All assertions must pass. Then commit — no asking — with the
finding in the message, not the process. Commit messages carry no
`Co-Authored-By` line and no Claude name (owner, 2026-10-15; CLAUDE.md); the
commit-msg hook adds the plain `Session:` trailer. (An earlier version of this
section told the session to add a `Co-Authored-By: Claude` line; that was out of
date and is removed.)

Push to `claude/add-torus-animation-6Ey5Z`, then check the CI result
(`bash tools/ci_wait.sh`) before reporting the push as passing.

## Tests under tests/ share one process

pytest imports every test module first and runs them after, in one process, so
any global a test module sets at import time is the value every other test sees.
mpmath's precision is such a global: `mp.mp.dps = 40` at the top of
tests/test_prime_curve_certificate.py made tests/test_power_tower.py fail
(`9.2e-41 < 1e-50`, CI #760, 2026-12-09) although each passed alone. In tests/
use `with mp.workdps(40):` (an autouse fixture is enough), never an assignment at
import; audit files in math/theorems/ run as separate processes and may set it.
After adding a test file that touches shared state, run it together with the
neighbours in one process (`pytest tests/test_power_tower.py tests/<new>.py`).

A test must also not need git history: CI checks out a single commit (shallow), so `git log -M`, `git rev-list --count A..B` and any branch other than HEAD are
absent there. `tests/test_repo_missing_check.py::test_rename_map_...` asserted a rename found through `git log --all -M` and failed in CI #764 (2026-12-09) while
passing locally; it now skips when `git rev-parse --is-shallow-repository` is true. Check with `git clone --depth 1 file://$PWD /tmp/shallow` and run the new test there.

A test that uses a tool loads it by file path (`importlib.util.spec_from_file_location`, as tests/test_repo_missing_check.py does), never `sys.path.insert` plus
`import tool_name`: tests/test_requirements_cover_imports.py reads a bare import as an undeclared library and fails (tests/test_check_sha256sums.py, 2026-12-10).
That commit (b87dd42) was pushed with the failure because the run was piped into `tail -1` -- the pipe returned tail's exit code 0. Never pipe the run in the
commit chain; send its output to a file and read the file after (`pytest ... > out.txt 2>&1 && tail -1 out.txt && git commit ...`).

A commit that adds any `.py` file runs `tests/test_requirements_cover_imports.py` in the chain first. It finds test files by NAME (`test_*.py`, `*_test.py`,
`conftest.py`) anywhere outside its skip list and does not read `conftest.py` `collect_ignore`, so a kept script named `test_*.py` (a review harness,
a pasted file) is read as a test and its imports must be declared. Name kept scripts anything else (`run_*.py`). Example: the 2026-12-10 security review
harness was committed with `test_*.py` names and a `collect_ignore_glob` conftest; Tests #784 failed on `jose` and `uvicorn` (renamed to `run_*.py`).

Before pushing an audit that reads other files, run it in a fresh shallow clone of the commit (`git clone --depth 1 file://$PWD /tmp/x -b <branch>`):
`git add <folder>` silently skips files a `.gitignore` rule matches. The FARM 105 evidence folder lost its four `.log` files to the repository's `*.log`
rule; the audit passed here and failed in Tests #792 (2026-12-11). Add such files with `git add -f` and check `git check-ignore -v <file>`.
